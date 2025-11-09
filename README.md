# lov: 도시계획 연구를 위한 템플릿

**작성자:** Alan Synn · [alan@alansynn.com](mailto:alan@alansynn.com)



## 목차

1. [개요](#개요)
2. [목표와 원칙](#목표와-원칙)
3. [프로젝트 구조](#프로젝트-구조)
4. [기술 스택](#기술-스택)
5. [설치 및 설정](#설치-및-설정)
6. [빠른 시작 튜토리얼](#빠른-시작-튜토리얼)
7. [핵심 유틸리티 레퍼런스](#핵심-유틸리티-레퍼런스)
8. [노트북 워크플로우](#노트북-워크플로우)
9. [개발 도구](#개발-도구)
10. [테스트 전략](#테스트-전략)
11. [고급 주제 (선택사항)](#고급-주제-선택사항)
12. [문제 해결](#문제-해결)



## 개요

**lov**는 도시계획 분석 및 시각화를 위한 단일 저장소, 노트북 우선 프레임워크입니다. 다음을 강조합니다:

- **단순성**: 하나의 저장소 = 하나의 프로젝트
- **노트북 인터페이스**: 탐색을 위한 Jupyter 노트북, `lov/` 패키지의 얇은 재사용 가능 함수
- **현대적 도구**: 빠른 의존성 관리를 위한 `uv`, 코드 품질을 위한 `ruff`
- **데이터 파이프라인**: raw → interim → processed → outputs의 명확한 분리
- **인터랙티브 시각화**: Folium과 Plotly에 대한 기본 지원

이 프레임워크는 전문적인 엔지니어링 표준을 유지하면서 비기술 사용자도 접근 가능하도록 설계되었습니다.



## 목표와 원칙

### 핵심 목표

1. **프로젝트당 단일 저장소**: 모든 코드, 데이터 참조, 노트북을 한 곳에
2. **노트북 중심 워크플로우**: 노트북은 얇게 유지, 재사용 가능한 로직은 `lov/` 모듈로 추출
3. **표준화된 환경**: 패키지 관리를 위한 `uv`, 린팅/포매팅을 위한 `ruff`
4. **데이터 레이어 분리**:
   - `data/raw/` — 불변 원본 데이터
   - `data/interim/` — 중간 처리 단계
   - `data/processed/` — 최종 분석 준비 데이터셋
   - `data/outputs/` — 지도, 차트, 리포트
5. **인터랙티브 시각화**: 지도를 위한 Folium, 차트를 위한 Plotly, 모두 HTML로 내보내기 가능

### 설계 원칙

- **모듈성**: 전용 모듈의 단일 책임 함수
- **테스트 가능성**: 임포트가 작동하는지 확인하는 최소한의 스모크 테스트
- **관찰 가능성**: 폴더 구조를 통한 명확한 데이터 계보
- **교체 가능성**: 데이터 소스 또는 알고리즘을 쉽게 교체
- **문서화**: 모든 노트북과 모듈은 목적을 문서화

### ⚠️ 중요: 코드 작성 위치

**노트북에서 할 일** (notebooks/):
- 데이터 로드 및 탐색
- 시각화 및 결과 확인
- 실험 및 프로토타이핑
- 분석 워크플로우 실행

**모듈에서 할 일** (lov/):
- 재사용 가능한 함수
- 데이터 처리 로직
- 알고리즘 구현
- 비즈니스 로직

**황금률**: 같은 코드를 두 번 이상 쓰게 되면 → `lov/`로 옮기세요!

**나쁜 예** ❌:
```python
# notebooks/10_analysis.ipynb
def calculate_density(gdf, population_col):
    gdf['area'] = gdf.geometry.area
    gdf['density'] = gdf[population_col] / gdf['area']
    return gdf

# 노트북에서 직접 함수 정의하고 사용
result = calculate_density(gdf, 'population')
```

**좋은 예** ✅:
```python
# lov/features.py
def calculate_density(gdf, population_col, area_col='area'):
    """Calculate population density from GeoDataFrame."""
    if area_col not in gdf.columns:
        gdf[area_col] = gdf.geometry.area
    gdf['density'] = gdf[population_col] / gdf[area_col]
    return gdf

# notebooks/10_analysis.ipynb
from lov.features import calculate_density
result = calculate_density(gdf, 'population')  # 간결하고 재사용 가능!
```



## 프로젝트 구조

```
project-root/
  ├─ notebooks/                    # Jupyter 노트북 (워크플로우 단계별로 번호 매김)
  │   ├─ 00_setup.ipynb           # 환경 검증
  │   ├─ 10_load_example.ipynb    # 데이터 로딩 예제
  │   ├─ 20_preprocess_example.ipynb
  │   ├─ 30_model_example.ipynb
  │   └─ 40_viz_example.ipynb     # 시각화 예제
  │
  ├─ lov/                          # 핵심 재사용 가능 패키지
  │   ├─ __init__.py              # 패키지 초기화
  │   ├─ io.py                    # 파일 I/O 유틸리티
  │   ├─ preprocess.py            # 데이터 정제/준비
  │   ├─ features.py              # 피처 엔지니어링
  │   ├─ model.py                 # 분석/모델링 함수
  │   ├─ geo.py                   # 지리공간 유틸리티 (CRS, 변환)
  │   └─ viz.py                   # 시각화 헬퍼
  │
  ├─ scripts/                      # 자동화 스크립트
  │   ├─ new_notebook.py          # 템플릿에서 새 노트북 생성
  │   └─ doctor.py                # 환경 상태 체크
  │
  ├─ tests/                        # 최소 테스트 스위트
  │   └─ test_smoke.py            # 임포트용 스모크 테스트
  │
  ├─ data/                         # 데이터 디렉토리 (.gitignore에 추가)
  │   ├─ raw/                     # 원본, 불변 데이터
  │   ├─ interim/                 # 중간 처리
  │   ├─ processed/               # 최종 분석 준비 데이터
  │   └─ outputs/                 # 생성된 지도, 차트, 리포트
  │
  ├─ .env.example                  # 환경 변수 템플릿
  ├─ .gitignore                    # Git 제외
  ├─ README.md                     # 이 문서
  └─ pyproject.toml               # 프로젝트 구성 (uv, ruff, pytest)
```



## 기술 스택

### 핵심 요구사항

- **Python**: 3.13 이상
- **uv**: 빠른 Python 패키지 설치 및 해석기 ([astral.sh/uv](https://astral.sh/uv))
- **ruff**: 매우 빠른 Python 린터 및 포매터

### 주요 의존성

**데이터 처리:**
- `pandas` (≥2.2) — 테이블 데이터
- `geopandas` (≥1.0) — 지리공간 데이터
- `shapely` (≥2.0) — 기하학적 연산
- `pyproj` (≥3.6) — 좌표 참조 시스템

**시각화:**
- `plotly` (≥5.22) — 인터랙티브 차트
- `folium` (≥0.16) — 인터랙티브 지도

**환경:**
- `jupyter` (≥1.0) — 노트북 인터페이스
- `python-dotenv` (≥1.0) — 환경 변수 관리

**개발 (선택사항):**
- `pytest` (≥8.0) — 테스팅 프레임워크
- `ruff` (≥0.6) — 린팅 및 포매팅
- `ipykernel` (≥6.0) — Jupyter 커널



## 설치 및 설정

### 사전 요구사항

**옵션 A: uv 설치 (권장)**

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**옵션 B: 기존 Python + pip 사용**

uv를 사용하지 않으려면 표준 `pip`를 사용할 수 있습니다:

```bash
python3.11 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

### 프로젝트 설정 (uv 워크플로우)

```bash
# 1. 프로젝트 디렉토리로 이동
cd /path/to/lov

# 2. 가상환경 생성
uv venv --python 3.13

# 3. 환경 활성화
source .venv/bin/activate       # macOS/Linux
# .venv\Scripts\activate        # Windows

# 4. 모든 의존성 설치
uv sync

# 5. 설치 확인
uv run python -c "import lov; print('✓ lov 패키지 준비 완료')"

# 6. Jupyter Lab 실행
uv run jupyter lab
```

### 지리공간 의존성 (OS별)

**macOS (Homebrew):**
```bash
brew install gdal proj geos
```

**Ubuntu/Debian:**
```bash
sudo apt-get install gdal-bin libgdal-dev libproj-dev libgeos-dev
```

**Windows:**
- [OSGeo4W](https://trac.osgeo.org/osgeo4w/)를 통해 설치하거나
- 더 쉬운 설정을 위해 conda/mamba 사용

### 환경 구성

1. `.env.example`을 `.env`로 복사:
   ```bash
   cp .env.example .env
   ```

2. 설정으로 `.env` 편집:
   ```env
   CITY=seoul
   DEFAULT_CRS=EPSG:4326
   DATA_DIR=data
   ```



## 빠른 시작 튜토리얼

**목표**: 샘플 지리공간 데이터를 로드하고, 처리하고, 15-30분 안에 인터랙티브 지도를 생성합니다.

### 단계 1: 설정 확인

1. Jupyter Lab 열기:
   ```bash
   uv run jupyter lab
   ```

2. `notebooks/00_setup.ipynb`를 열고 모든 셀 실행하여 확인:
   - 모든 임포트 작동
   - 데이터 디렉토리 존재
   - 환경 변수가 올바르게 로드됨

**팁**: `notebooks/99_jupyter_magic_reference.ipynb`에서 유용한 Jupyter 매직 명령어들을 확인하세요!

### 단계 2: 샘플 데이터 준비

`data/raw/`에 샘플 파일 배치:
- 행정 경계 (GeoJSON, Shapefile 등)
- 도로 네트워크
- 관심 지점 (POI)

**예제 소스** (서울):
- [서울 열린데이터광장](https://data.seoul.go.kr/)
- [VWorld 오픈 API](https://www.vworld.kr/)

### 단계 3: 데이터 로드

1. `notebooks/10_load_example.ipynb` 열기
2. 샘플 파일 로드:
   ```python
   from lov.io import read_vector

   gdf = read_vector("data/raw/seoul_districts.geojson")
   print(f"로드됨: {len(gdf)}개 피처")
   gdf.head()
   ```

### 단계 4: 전처리

1. `notebooks/20_preprocess_example.ipynb` 열기
2. CRS 표준화:
   ```python
   from lov.geo import to_crs

   gdf_4326 = to_crs(gdf, "EPSG:4326")  # 웹 지도용 WGS84
   ```

### 단계 5: 시각화

1. `notebooks/40_viz_example.ipynb` 열기
2. 인터랙티브 지도 생성:
   ```python
   from lov.viz import plot_map, save_html

   m = plot_map(gdf_4326)
   save_html(m, "data/outputs/map.html")
   ```
3. 브라우저에서 `data/outputs/map.html` 열기

**성공**: 전체 데이터 파이프라인을 완료했습니다!



## 핵심 유틸리티 레퍼런스

### `lov.geo` — 지리공간 연산

```python
from lov.geo import ensure_crs, to_crs

# GeoDataFrame에 CRS가 있는지 확인
gdf = ensure_crs(gdf, "EPSG:4326")

# 다른 CRS로 변환
gdf_utm = to_crs(gdf, "EPSG:32652")  # 서울용 UTM Zone 52N
```

**함수:**
- `ensure_crs(gdf, crs)` — CRS가 없으면 설정
- `to_crs(gdf, crs)` — 대상 CRS로 변환 (누락된 CRS 처리)

### `lov.io` — 파일 I/O

```python
from lov.io import read_vector, save_vector

# 모든 벡터 형식 읽기 (GeoJSON, Shapefile, GPKG 등)
gdf = read_vector("data/raw/boundaries.geojson")

# 디스크에 저장
save_vector(gdf, "data/processed/boundaries_clean.geojson")
```

**함수:**
- `read_vector(path)` — 벡터 파일을 GeoDataFrame으로 로드
- `save_vector(gdf, path)` — GeoDataFrame 저장 (상위 디렉토리 자동 생성)

### `lov.viz` — 시각화

```python
from lov.viz import plot_map, save_html
import plotly.express as px

# 인터랙티브 Folium 지도
m = plot_map(gdf, tiles="CartoDB positron")
save_html(m, "data/outputs/map.html")

# Plotly 차트
fig = px.bar(df, x="district", y="population")
save_html(fig, "data/outputs/chart.html")
```

**함수:**
- `plot_map(gdf, *, tiles)` — GeoJSON 오버레이가 있는 Folium 지도 생성
- `save_html(obj, path)` — Folium/Plotly 객체를 HTML로 저장



## 노트북 워크플로우

### 노트북 템플릿 구조

모든 노트북은 다음 패턴을 따라야 합니다:

```python
# === Auto-reload Extension ===
# lov 패키지를 수정할 때마다 자동으로 리로드
%load_ext autoreload
%autoreload 2

# === 헤더: 환경 설정 ===
import sys
from pathlib import Path

# 프로젝트 루트가 경로에 있는지 확인
if str(Path.cwd().parent) not in sys.path:
    sys.path.insert(0, str(Path.cwd().parent))

# 환경 로드
from dotenv import load_dotenv
load_dotenv()

# 공통 임포트
import pandas as pd
import geopandas as gpd
from lov import io, geo, viz

# === 섹션 1: 목표 ===
# 이 노트북이 수행하는 작업을 설명하는 마크다운 셀

# === 섹션 2: 입력/출력 ===
INPUT_PATH = "data/raw/example.geojson"
OUTPUT_PATH = "data/processed/example_clean.geojson"

# === 섹션 3: 실행 ===
# 데이터 로드
gdf = io.read_vector(INPUT_PATH)

# 데이터 처리
gdf = geo.to_crs(gdf, "EPSG:4326")

# === 섹션 4: 미리보기/시각화 ===
# 처음 몇 행 표시
gdf.head()

# 지도에 표시
m = viz.plot_map(gdf)
m

# === 섹션 5: 결과 저장 ===
io.save_vector(gdf, OUTPUT_PATH)
viz.save_html(m, "data/outputs/map.html")
```

### 노트북 명명 규칙

- **00-09**: 설정, 환경 검증
- **10-19**: 데이터 로딩, 탐색
- **20-29**: 전처리, 정제
- **30-39**: 모델링, 분석
- **40-49**: 시각화, 보고
- **50-59**: 통합, 최종 출력
- **90-99**: 스크래치/실험용 노트북

### 새 노트북 생성

```bash
# 헬퍼 스크립트 사용
uv run python scripts/new_notebook.py 25_clean_poi_data.ipynb

# 수동으로 템플릿 복사
cp templates/notebook_template.ipynb notebooks/25_clean_poi_data.ipynb
```

### Auto-reload 기능

모든 노트북 템플릿에는 IPython의 `autoreload` 확장이 포함되어 있습니다:

```python
%load_ext autoreload
%autoreload 2
```

**이점**:
- `lov/` 패키지의 코드를 수정하면 **자동으로 리로드**됩니다
- 노트북 커널을 재시작할 필요가 없습니다
- 개발 속도가 크게 향상됩니다

**사용 예시**:
1. 노트북에서 `from lov import geo` 임포트
2. `lov/geo.py`의 함수 수정
3. 노트북에서 해당 함수 다시 실행 → 변경사항이 즉시 반영됨!

**주의사항**:
- 모듈 구조(새 파일 추가)를 변경하면 여전히 커널 재시작 필요
- 글로벌 변수나 클래스 정의 변경은 재시작이 필요할 수 있음

---

## 개발 도구

### 코드 품질 (ruff)

**린트 및 문제 수정:**
```bash
uv run ruff check --fix .
```

**코드 포맷:**
```bash
uv run ruff format .
```

**수정하지 않고 확인:**
```bash
uv run ruff check .
```

### 구성

`pyproject.toml`의 Ruff 설정:
- 줄 길이: 100자
- 대상: Python 3.11
- 규칙: Error/Warning/Import/Bugbear 검사
- 자동 수정 활성화
- 긴 문자열이 있는 노트북 셀에 대해 E501 (줄이 너무 김) 무시

### 프로젝트 상태 체크

```bash
uv run python scripts/doctor.py
```

확인 사항:
- Python 버전
- 필수 패키지 설치됨
- 데이터 디렉토리 존재
- 환경 변수 로드됨
- 임포트 스모크 테스트 통과

## 테스트 전략

### 철학

- **최소 테스팅**: 임포트 및 기본 구조를 확인하는 스모크 테스트만
- **노트북 실행**: 노트북에서 수동 검증
- **미래**: 필요시 중요 함수에 대한 속성 기반 테스트 추가

### 테스트 실행

```bash
# 모든 테스트 실행
uv run pytest

# 상세 출력
uv run pytest -v

# 특정 테스트 파일 실행
uv run pytest tests/test_smoke.py
```

### 스모크 테스트 예제

```python
# tests/test_smoke.py
def test_smoke_imports():
    """모든 lov 하위 모듈이 올바르게 임포트되는지 확인."""
    import lov.io
    import lov.geo
    import lov.viz
    import lov.preprocess
    import lov.features
    import lov.model
    assert True

def test_data_directories_exist():
    """데이터 디렉토리 구조가 존재하는지 확인."""
    from pathlib import Path

    data_dir = Path("data")
    assert data_dir.exists()
    assert (data_dir / "raw").exists()
    assert (data_dir / "interim").exists()
    assert (data_dir / "processed").exists()
    assert (data_dir / "outputs").exists()
```

## 고급 주제 (선택사항)

### Pre-commit 훅

커밋 전에 ruff를 자동 실행하도록 `pre-commit` 설치:

```bash
uv add pre-commit
```

`.pre-commit-config.yaml` 생성:
```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.6.0
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

훅 설치:
```bash
uv run pre-commit install
```

### Jupytext (노트북 버전 관리)

더 나은 git diff를 위해 노트북을 `.py` 파일과 동기화:

```bash
uv add jupytext
jupytext --set-formats ipynb,py:percent notebooks/*.ipynb
```

### 데이터 버전 관리 (DVC)

대용량 데이터셋용:

```bash
uv add dvc
dvc init
dvc add data/raw/large_dataset.gpkg
git add data/raw/large_dataset.gpkg.dvc .dvc/
```

### CLI 인터페이스 (Typer)

명령줄 인터페이스 생성:

```bash
uv add typer
```

예제 `lov/cli.py`:
```python
import typer

app = typer.Typer()

@app.command()
def run(notebook: str):
    """노트북 실행."""
    import subprocess
    subprocess.run(["jupyter", "nbconvert", "--execute", notebook])

if __name__ == "__main__":
    app()
```

실행:
```bash
uv run python -m lov.cli run notebooks/10_load_example.ipynb
```

## 문제 해결

### 이슈: `GDAL not found`

**증상**: geopandas 임포트 시 ImportError

**해결책**:
1. 시스템 GDAL 라이브러리 설치 ([설치](#지리공간-의존성-os별) 참조)
2. 또는 더 쉬운 지리공간 설정을 위해 conda/mamba 사용:
   ```bash
   mamba create -n lov python=3.11 gdal geopandas
   ```

### 이슈: `ModuleNotFoundError: No module named 'lov'`

**증상**: 노트북에서 lov를 임포트할 수 없음

**해결책**:
1. 가상환경이 활성화되어 있는지 확인
2. 노트북 헤더에 다음이 포함되어 있는지 확인:
   ```python
   import sys
   from pathlib import Path
   sys.path.insert(0, str(Path.cwd().parent))
   ```
3. 또는 편집 가능 모드로 패키지 설치:
   ```bash
   uv pip install -e .
   ```

### 이슈: 노트북이 `.env` 파일을 찾지 못함

**증상**: 환경 변수가 로드되지 않음

**해결책**:
1. 프로젝트 루트에 `.env`가 있는지 확인
2. 노트북 헤더에 추가:
   ```python
   from dotenv import load_dotenv
   load_dotenv(Path.cwd().parent / ".env")
   ```

### 이슈: `uv sync` 실패

**증상**: 의존성 해결 오류

**해결책**:
1. uv 업데이트:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```
2. 캐시 지우기:
   ```bash
   rm -rf .venv
   uv venv --python 3.11
   uv sync
   ```

### 도움 받기

- **문서**: 이 README 및 인라인 docstring
- **이슈**: 오류 세부정보가 포함된 GitHub 이슈 생성
- **커뮤니티**: 지리공간 질문은 [GIS Stack Exchange](https://gis.stackexchange.com/)

## 프로젝트 구성 레퍼런스

### pyproject.toml

다음을 포함한 전체 구성은 `pyproject.toml` 참조:
- 프로젝트 메타데이터 (이름, 버전, 의존성)
- `uv` 설정 (인덱스 전략)
- `ruff` 린팅 규칙 및 포매팅
- `pytest` 테스트 검색

### .gitignore

주요 제외 항목:
```
# 가상환경
.venv/
venv/

# 데이터 (git에는 너무 큼)
data/raw/*
data/interim/*
data/processed/*
data/outputs/*

# 디렉토리 구조 유지
!data/raw/.gitkeep
!data/interim/.gitkeep
!data/processed/.gitkeep
!data/outputs/.gitkeep

# Jupyter
.ipynb_checkpoints/
*.ipynb_checkpoints

# 환경
.env
.env.local

# Python
__pycache__/
*.pyc
*.pyo
.pytest_cache/

# IDE
.vscode/
.idea/
```

## 부록: 설계 체크리스트

새로운 기능을 구현하기 전에 다음을 확인하세요:

- [ ] **계획 생성**: 목표, API, 테스트, 메트릭이 포함된 설계 문서
- [ ] **승인**: 검토자/이해관계자로부터 명시적 ACK
- [ ] **모듈 크기**: 500 LOC를 초과하는 파일 없음, 필요시 분할
- [ ] **단일 책임**: 각 모듈에는 하나의 명확한 목적
- [ ] **의존성**: 안정적인 방향 (순환 임포트 없음)
- [ ] **테스트**: 스모크 테스트 통과, 중요한 경우 통합 테스트 추가
- [ ] **관찰 가능성**: 주요 작업에 대한 로깅/메트릭
- [ ] **문서화**: README/docstring 업데이트
- [ ] **롤백 계획**: 변경 사항을 안전하게 되돌릴 수 있음

## 라이선스

MIT

## 연락처

**관리자**: Alan Synn · [alan@alansynn.com](mailto:alan@alansynn.com)