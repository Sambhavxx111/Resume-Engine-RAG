from app.parser.jd_parser import parse_job_description
from app.parser.section_splitter import split_sections
from app.skills.skill_normalizer import normalize_skill


def test_section_splitter_extracts_expected_sections():
    sections = split_sections("Jane Doe\nSKILLS\nPython, FastAPI\nEXPERIENCE\n- Built APIs")
    assert "skills" in sections
    assert "experience" in sections


def test_jd_parser_extracts_skills_and_keywords():
    parsed = parse_job_description("Job Title: Backend Engineer\nRequirements\nPython FastAPI Docker PostgreSQL REST API")
    assert parsed["title"] == "Backend Engineer"
    assert "Python" in parsed["required_skills"]


def test_skill_normalizer_aliases():
    assert normalize_skill("React.js") == "React"
    assert normalize_skill("NodeJS") == "Node.js"
    assert normalize_skill("Tensor Flow") == "TensorFlow"
