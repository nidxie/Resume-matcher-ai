import json
from pathlib import Path

DATA_DIR = Path("data/synthetic")

def read_jsonl(filename):
    with open(DATA_DIR / filename, encoding="utf-8") as f:
        return [json.loads(line) for line in f]

def test_candidate_count():
    assert len(read_jsonl("candidates.jsonl")) == 300

def test_job_count():
    assert len(read_jsonl("jobs.jsonl")) == 60

def test_application_count():
    assert len(read_jsonl("applications.jsonl")) == 1200

def test_candidate_fields():
    candidate = read_jsonl("candidates.jsonl")[0]
    for field in ["id", "name", "skills", "years_exp", "location", "education", "summary"]:
        assert field in candidate

def test_job_fields():
    job = read_jsonl("jobs.jsonl")[0]
    for field in ["job_id", "title", "required_skills", "min_years", "location"]:
        assert field in job

def test_application_labels():
    for app in read_jsonl("applications.jsonl"):
        assert app["label"] in [0, 1]
        assert 1 <= app["candidate_id"] <= 300
        assert 1 <= app["job_id"] <= 60
