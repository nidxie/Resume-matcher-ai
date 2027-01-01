# Resume Matcher AI

A system that matches candidate resumes with job postings.

## Week 1: Repo Bootstrap and Synthetic Data

- Project structure under src/matcher
- Synthetic data generated with random.seed(42)
- 300 candidates in data/synthetic/candidates.jsonl
- 60 job postings in data/synthetic/jobs.jsonl
- 1,200 application outcomes in data/synthetic/applications.jsonl
- Messy skill variants included, for example Python, python, Node.js, NodeJS
- Application label: 1 means interview, 0 means reject

## How to Run

python src/matcher/data_gen.py
pytest
