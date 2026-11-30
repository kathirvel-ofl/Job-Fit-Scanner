import pytest

from scanner.database import ScanHistory

RESULT = {"percent": 60, "label": "Possible fit - improve first",
          "matched": ["Python", "SQL"], "missing": ["Git"]}


@pytest.fixture
def history(tmp_path):
    return ScanHistory(tmp_path / "test.db")


def test_starts_empty(history):
    assert history.all() == []


def test_save_and_read_back(history):
    history.save("Data Analyst", RESULT)
    scans = history.all()
    assert len(scans) == 1
    assert scans[0]["job_title"] == "Data Analyst"
    assert scans[0]["percent"] == 60
    assert scans[0]["matched"] == "Python, SQL"
    assert scans[0]["missing"] == "Git"


def test_newest_first(history):
    history.save("First", RESULT)
    history.save("Second", RESULT)
    assert [s["job_title"] for s in history.all()] == ["Second", "First"]


def test_empty_title_becomes_untitled(history):
    history.save("", RESULT)
    assert history.all()[0]["job_title"] == "Untitled"