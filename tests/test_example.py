import re
from pathlib import Path

def test_example_project_readme_exists():
    # Basic sanity check: README.md should exist at project root
    readme = Path(__file__).resolve().parents[1] / "README.md"
    assert readme.exists(), "README.md not found"

def test_example_regex():
    text = "Smart Test Case Prioritization"
    assert re.search(r"Smart\s+Test", text)