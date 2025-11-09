#!/usr/bin/env python3
"""
Create a new notebook from template.

Usage:
    uv run python scripts/new_notebook.py [notebook_name.ipynb]

Example:
    uv run python scripts/new_notebook.py 25_clean_poi_data.ipynb
"""

import shutil
import sys
from pathlib import Path


def main():
    # Get notebook name from command line or use default
    if len(sys.argv) > 1:
        name = sys.argv[1]
    else:
        name = "99_scratch.ipynb"

    # Ensure .ipynb extension
    if not name.endswith(".ipynb"):
        name += ".ipynb"

    # Paths
    project_root = Path(__file__).parent.parent
    template = project_root / "templates" / "notebook_template.ipynb"
    output = project_root / "notebooks" / name

    # Check if template exists
    if not template.exists():
        print(f"Error: Template not found: {template}")
        sys.exit(1)

    # Check if output already exists
    if output.exists():
        response = input(f"⚠️  {output.name} already exists. Overwrite? [y/N]: ")
        if response.lower() != "y":
            print("Cancelled.")
            sys.exit(0)

    # Create output directory if needed
    output.parent.mkdir(parents=True, exist_ok=True)

    # Copy template
    shutil.copy(template, output)
    print(f"✓ Created: {output}")
    print("\nNext steps:")
    print("  1. Open in Jupyter: uv run jupyter lab")
    print(f"  2. Navigate to: notebooks/{output.name}")
    print("  3. Update title and content")


if __name__ == "__main__":
    main()
