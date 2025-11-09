# lov: 빠른 시작 가이드

**5분 안에 lov 도시계획 프레임워크 시작하기**

---

## 사전 요구사항

- macOS, Linux 또는 Windows
- Python 3.11 이상
- Jupyter 노트북에 대한 기본 친숙도 (도움이 되지만 필수는 아님)

---

## 설치

### 단계 1: uv 설치 (아직 설치되지 않은 경우)

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 단계 2: 프로젝트 설정

```bash
# 프로젝트 디렉토리로 이동
cd /path/to/lov

# 가상환경 생성
uv venv --python 3.11

# 환경 활성화
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

# 의존성 설치 (개발 도구 포함)
uv sync --all-extras
```

### 단계 3: 지리공간 의존성 설치 (OS별)

**macOS (Homebrew):**
```bash
brew install gdal proj geos
```

**Ubuntu/Debian:**
```bash
sudo apt-get install gdal-bin libgdal-dev libproj-dev libgeos-dev
```

**Windows:**
- [OSGeo4W](https://trac.osgeo.org/osgeo4w/) 다운로드 및 설치
- 또는 더 쉬운 설정을 위해 conda/mamba 사용

---

## 검증

```bash
# 상태 체크 실행
uv run python scripts/doctor.py

# 테스트 실행
uv run pytest
```

**예상 출력:**
```
✅ 모든 검사 통과! 환경 준비 완료.
====== 6 passed in X.XXs ======
```

---

## 첫 번째 워크플로우

### 1. Jupyter Lab 실행

```bash
uv run jupyter lab
```

브라우저가 `http://localhost:8888`로 열립니다

### 2. 설정 노트북 실행

`notebooks/00_setup.ipynb`로 이동하여 모든 셀을 실행합니다.

이것은 환경이 올바르게 구성되었는지 확인합니다.

### 3. 예제 시도

**옵션 A: 제공된 예제 사용** (샘플 데이터가 있는 경우)

1. 지리공간 데이터 (GeoJSON, Shapefile 등)를 `data/raw/`에 배치
2. `notebooks/10_load_example.ipynb` 열기
3. `INPUT_PATH`를 파일을 가리키도록 업데이트
4. 모든 셀 실행

**옵션 B: 처음부터 시작**

```bash
# 새 노트북 생성
uv run python scripts/new_notebook.py 01_my_first_analysis.ipynb
```

그런 다음 Jupyter Lab에서 `notebooks/01_my_first_analysis.ipynb`를 엽니다.

---

## 기본 워크플로우 패턴

모든 노트북은 이 구조를 따릅니다:

```python
# 1. 설정
import sys
from pathlib import Path
project_root = Path.cwd().parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
load_dotenv(project_root / ".env")

# 2. 임포트 (lov 모듈에서 함수 가져오기)
import pandas as pd
import geopandas as gpd
from lov import io, geo, viz, features

# 3. 데이터 로드
gdf = io.read_vector("data/raw/your_file.geojson")

# 4. 처리 (lov 모듈의 함수 사용!)
gdf = geo.to_crs(gdf, "EPSG:4326")
gdf = features.calculate_density(gdf, 'population')  # lov/features.py

# 5. 시각화
m = viz.plot_map(gdf)
m  # 노트북에 표시

# 6. 결과 저장
io.save_vector(gdf, "data/processed/output.geojson")
viz.save_html(m, "data/outputs/map.html")
```

### ⚠️ 중요: 코드는 어디에 작성하나요?

**노트북 (notebooks/)**: 실험, 시각화, 워크플로우만
- ❌ 함수 정의 X
- ✅ `lov` 모듈 함수 사용 O

**lov 모듈 (lov/)**: 재사용 가능한 함수
- ✅ 함수 정의 O
- ✅ 여러 노트북에서 재사용 O

**황금률**: 같은 코드를 두 번 쓰게 되면 → `lov/`로 옮기세요!

자세한 예제는 `notebooks/30_model_example.ipynb`를 참고하세요.

---

## 자주 사용하는 명령어

**코드 품질:**
```bash
# 코드 스타일 검사
uv run ruff check .

# 자동 수정
uv run ruff check --fix .

# 코드 포맷
uv run ruff format .
```

**테스팅:**
```bash
# 모든 테스트 실행
uv run pytest

# 상세 출력
uv run pytest -v
```

**노트북 생성:**
```bash
# 템플릿에서 생성
uv run python scripts/new_notebook.py 25_clean_poi_data.ipynb
```

**상태 체크:**
```bash
uv run python scripts/doctor.py
```

---

## 다음 단계

1. **전체 README.md 읽기** - 자세한 문서
2. **예제 노트북 탐색** - `notebooks/`에서
3. **데이터 추가** - `data/raw/`에
4. **분석용 커스텀 노트북 생성**
5. **도메인별 함수로 `lov/` 모듈 확장**

---

## 도움 받기

**문서:**
- 메인 README: `README.md`
- 인라인 docstring: `help(lov.geo.to_crs)`

**일반적인 문제:**
- `README.md`의 "문제 해결" 섹션 참조
- 지리공간 질문은 [GIS Stack Exchange](https://gis.stackexchange.com/)

**프로젝트 구조:**
```
lov/
├── notebooks/     # 분석 노트북
├── lov/           # 재사용 가능한 함수
├── data/          # 데이터 파이프라인 (raw → processed → outputs)
├── scripts/       # 헬퍼 스크립트
└── tests/         # 스모크 테스트
```

---

## 빠른 레퍼런스

**주요 모듈:**
- `lov.io` — 지리공간 파일 읽기/쓰기
- `lov.geo` — CRS 연산 및 변환
- `lov.viz` — 인터랙티브 지도 (Folium) 및 차트 (Plotly)
- `lov.preprocess` — 데이터 정제 유틸리티
- `lov.features` — 피처 엔지니어링 (필요에 따라 확장)
- `lov.model` — 분석/모델링 (필요에 따라 확장)

**데이터 흐름:**
```
data/raw/          → 원본 불변 데이터
data/interim/      → 중간 처리
data/processed/    → 분석 준비 데이터
data/outputs/      → 지도, 차트, 리포트
```

---

**시작할 준비 완료!** Jupyter Lab을 열고 예제를 탐색하세요.

```bash
uv run jupyter lab
```
