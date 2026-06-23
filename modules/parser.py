import re
import json
from datetime import datetime


def parse_job_text(raw_text, categories):
    entries = []
    blocks = re.split(r'\n\s*\n', raw_text.strip())

    for block in blocks:
        block = block.strip()
        if not block:
            continue

        entry = {
            "company": extract_field(block, ["Company:", "Organisation:", "Organization:", "Company Name:"]),
            "role": extract_field(block, ["Role:", "Position:", "Job Title:", "Title:", "Vacancy:"]),
            "location": extract_field(block, ["Location:", "Loc:"]),
            "compensation": extract_field(block, ["Salary:", "Compensation:", "Stipend:", "Currency:"]),
            "skills": extract_list(block, ["Requirements:", "Qualifications:", "Skills:", "Prerequisites:"]),
            "raw_snippet": block[:200],
            "parsed_at": datetime.now().isoformat(),
        }

        entry["category"] = classify_role(entry["role"], categories)
        entry["priority"] = score_priority(entry, categories)

        entries.append(entry)

    return entries


def extract_field(text, labels):
    for label in labels:
        pattern = re.compile(rf'{re.escape(label)}\s*(.*?)(?:\n|$)', re.IGNORECASE)
        match = pattern.search(text)
        if match:
            return match.group(1).strip()
    return "Not specified"


def extract_list(text, labels):
    for label in labels:
        pattern = re.compile(rf'{re.escape(label)}\s*(.*?)(?:\n\n|$)', re.IGNORECASE | re.DOTALL)
        match = pattern.search(text)
        if match:
            items = re.findall(r'[•\-*]\s*(.*?)(?:\n|$)', match.group(1))
            if items:
                return [i.strip() for i in items if i.strip()]
            return [line.strip() for line in match.group(1).split('\n') if line.strip()]
    return []


def classify_role(role, categories):
    role_lower = role.lower()
    for cat_key, cat_val in categories.items():
        if not cat_val.get("active", True):
            continue
        for r in cat_val.get("roles", []):
            if r.lower() in role_lower or role_lower in r.lower():
                return cat_key
        for keyword in _category_keywords().get(cat_key, []):
            if keyword in role_lower:
                return cat_key
    return "other"


def _category_keywords():
    return {
        "healthcare": ["nurse", "caregiver", "care giver", "nursing", "hca", "healthcare"],
        "web-dev": ["developer", "programmer", "software", "frontend", "backend", "fullstack", "web"],
        "mechatronics": ["mechatronics", "automation", "robotics", "plc", "control systems"],
        "retail": ["shop", "retail", "cashier", "stocker"],
        "electronics": ["electronics", "iot", "hardware", "technician", "arduino", "soldering"],
        "admin": ["admin", "receptionist", "data entry", "secretary", "office assistant", "clerk"],
        "call-centre": ["call centre", "call center", "telemarketer", "customer service", "helpdesk", "help desk"],
        "hospitality": ["hotel", "front desk", "housekeeping", "waitstaff", "event", "hospitality"],
        "education": ["teacher", "teaching", "tutor", "assistant teacher", "ecd", "educator"],
        "sales": ["sales", "merchandiser", "field agent"],
    }


def score_priority(entry, categories):
    score = 1
    user_skills = ["python", "react", "c++", "arduino", "soldering"]
    skills_text = " ".join(entry.get("skills", [])).lower()
    role_text = entry.get("role", "").lower()

    skill_matches = sum(1 for s in user_skills if s in skills_text or s in role_text)
    score += skill_matches

    if entry.get("compensation", "").upper() in ["USD", "US$"]:
        score += 1

    if entry.get("category") in ["web-dev", "mechatronics", "electronics"]:
        score += 1

    return min(score, 5)


def save_entries(entries, filepath="data/jobs.json"):
    try:
        with open(filepath, "r") as f:
            existing = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        existing = []

    existing.extend(entries)
    with open(filepath, "w") as f:
        json.dump(existing, f, indent=2)

    return len(entries)


def print_jobs(jobs):
    if not jobs:
        print("  No jobs parsed yet.\n")
        return
    for i, j in enumerate(jobs, 1):
        print(f"  {'-' * 55}")
        print(f"  [{i}] {j.get('company', '?')} - {j.get('role', '?')}")
        print(f"      Category:   {j.get('category', '?')}")
        print(f"      Location:   {j.get('location', '?')}")
        print(f"      Pay:        {j.get('compensation', '?')}")
        p = j.get('priority', 1)
        print(f"      Priority:   {p}/5")
        if j.get("skills"):
            print(f"      Skills:     {', '.join(j['skills'][:5])}")
        print(f"      Next Step:  {j.get('next_step', 'Review and apply')}")
    print(f"  {'-' * 55}\n")
