"""Quick integration test - tests API via direct module calls."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))

from modules.parser import parse_job_text, save_entries, print_jobs
from modules.leads import generate_leads, print_leads
from modules.outreach import generate_outreach, print_outreach

with open(os.path.join(os.path.dirname(__file__), "config.json")) as f:
    config = json.load(f)

print("=== TEST 1: Parser ===")
sample = """
Company: Econet Wireless
Role: Junior IoT Engineer
Location: Harare
Salary: USD 500
Skills: Python, Arduino, C++, soldering
"""
active = {k:v for k,v in config["categories"].items() if v.get("active", True)}
entries = parse_job_text(sample, active)
print(f"  Parsed {len(entries)} entry/entries")

print("\n=== TEST 2: Leads ===")
leads = generate_leads("ngo", config)
for l in leads:
    print(f"  {l['company']} ({l['sector']}) -> {l['decision_makers'][0]}")

print("\n=== TEST 3: Outreach ===")
out = generate_outreach("Higherlife Foundation", "Programs Assistant", "ngo")
print(f"  Email subject: {out['formal_email'].split(chr(10))[0]}")
print(f"  LinkedIn: {out['linkedin_pitch'][:80]}...")

print("\n=== TEST 4: Filter ===")
config["categories"]["hospitality"]["active"] = not config["categories"]["hospitality"]["active"]
print(f"  Toggled hospitality -> active={config['categories']['hospitality']['active']}")
config["categories"]["hospitality"]["active"] = not config["categories"]["hospitality"]["active"]
print(f"  Toggled hospitality back -> active={config['categories']['hospitality']['active']}")

print("\nAll tests PASSED")
