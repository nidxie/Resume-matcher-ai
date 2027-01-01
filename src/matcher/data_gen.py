import json
import random
from pathlib import Path

random.seed(42)

OUTPUT_DIR = Path("data/synthetic")

SKILL_VARIANTS = [
    ["Python", "python ", "PYTHON"],
    ["Node.js", "NodeJS", "node.js"],
    ["React", "react", "ReactJS"],
    ["SQL", "sql", "Sql"],
    ["Machine Learning", "ML", "machine learning"],
    ["JavaScript", "JS", "javascript"],
    ["Docker", "docker", "DOCKER"],
    ["Excel", "excel", "MS Excel"],
]

FIRST_NAMES = ["Ali", "Sara", "Ahmed", "Fatima", "Usman", "Ayesha", "Bilal", "Hira", "Hassan", "Zainab"]
LAST_NAMES = ["Khan", "Ahmed", "Ali", "Malik", "Raza", "Shah", "Iqbal", "Aslam", "Tariq", "Noor"]
LOCATIONS = ["Lahore", "Karachi", "Islamabad", "Faisalabad", "Rawalpindi", "Remote"]
EDUCATION = ["BS Computer Science", "BS Software Engineering", "BBA", "MS Data Science", "BS Information Technology"]
JOB_TITLES = ["Python Developer", "Data Analyst", "Frontend Developer", "ML Engineer", "Backend Developer", "Full Stack Developer"]

def messy_skills():
    chosen = random.sample(SKILL_VARIANTS, random.randint(2, 5))
    return [random.choice(variants) for variants in chosen]

def generate_candidates():
    candidates = []
    for i in range(1, 301):
        name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        years = random.randint(0, 8)
        candidates.append({
            "id": i,
            "name": name,
            "skills": messy_skills(),
            "years_exp": years,
            "location": random.choice(LOCATIONS),
            "education": random.choice(EDUCATION),
            "summary": f"{name} has {years} years of experience.",
        })
    return candidates

def generate_jobs():
    jobs = []
    for i in range(1, 61):
        jobs.append({
            "job_id": i,
            "title": random.choice(JOB_TITLES),
            "required_skills": messy_skills(),
            "min_years": random.randint(0, 5),
            "location": random.choice(LOCATIONS),
        })
    return jobs

def generate_applications():
    applications = []
    for _ in range(1200):
        applications.append({
            "candidate_id": random.randint(1, 300),
            "job_id": random.randint(1, 60),
            "label": random.choice([0, 1]),
        })
    return applications

def save_jsonl(filename, rows):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_DIR / filename, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")

def main():
    candidates = generate_candidates()
    jobs = generate_jobs()
    applications = generate_applications()

    save_jsonl("candidates.jsonl", candidates)
    save_jsonl("jobs.jsonl", jobs)
    save_jsonl("applications.jsonl", applications)

    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Applications: {len(applications)}")

if __name__ == "__main__":
    main()
