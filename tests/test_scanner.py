from pathlib import Path

import pytest

from scanner.scorer import FitScorer
from scanner.skills import SkillExtractor

SKILLS = Path(__file__).parent.parent / "data" / "skills.json"


@pytest.fixture
def extractor():
    return SkillExtractor(SKILLS)


@pytest.fixture
def scorer(extractor):
    return FitScorer(extractor)


def test_finds_basic_skills(extractor):
    assert extractor.extract("I know Python and SQL") == {"Python", "SQL"}


def test_matching_ignores_case(extractor):
    assert "Python" in extractor.extract("PYTHON developer")


def test_does_not_match_inside_other_words(extractor):
    assert "Java" not in extractor.extract("I know JavaScript only")


def test_alias_maps_to_one_skill(extractor):
    assert "Excel" in extractor.extract("Used XLOOKUP and pivot tables")


def test_empty_text_gives_no_skills(extractor):
    assert extractor.extract("") == set()


def test_score_full_match(scorer):
    result = scorer.score("Python SQL Excel", "Needs Python and SQL")
    assert result["percent"] == 100
    assert result["missing"] == []


def test_score_partial_match(scorer):
    result = scorer.score("Python", "Needs Python and SQL")
    assert result["percent"] == 50
    assert result["missing"] == ["SQL"]
    assert result["matched"] == ["Python"]


def test_score_when_job_has_no_known_skills(scorer):
    assert scorer.score("Python", "Be a nice person")["percent"] == 0


def test_label_thresholds(scorer):
    assert scorer.label(80).startswith("Strong")
    assert scorer.label(50).startswith("Possible")
    assert scorer.label(10).startswith("Weak")