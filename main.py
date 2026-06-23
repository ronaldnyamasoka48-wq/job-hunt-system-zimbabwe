#!/usr/bin/env python3
"""
Automated Job Hunt & Business Lead Generation System
Optimized for the Zimbabwean market.
"""

import sys
import os
import json
import re

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.parser import parse_job_text, save_entries, print_jobs
from modules.leads import generate_leads, print_leads
from modules.outreach import generate_outreach, print_outreach

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")
JOBS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json")


def load_config():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)


def save_config(config):
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=2)


def load_jobs():
    try:
        with open(JOBS_PATH, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def get_active_categories(config):
    return {k: v for k, v in config["categories"].items() if v.get("active", True)}


def cmd_parse(text, config):
    active = get_active_categories(config)
    entries = parse_job_text(text, active)
    if not entries:
        print("  [!] No entries could be parsed. Check the format of your paste.\n")
        return
    n = save_entries(entries, JOBS_PATH)
    print(f"  [OK] Parsed and saved {n} job(s).\n")
    jobs = load_jobs()
    print_jobs(jobs[-len(entries):])


def cmd_leads(industry, config):
    results = generate_leads(industry, config)
    print_leads(results)


def cmd_outreach(company, role, config):
    active = get_active_categories(config)
    category = "tech"

    # Check company name against known NGO entities
    ngo_keywords = ["foundation", "world vision", "plan international", "oxfam", "snv", "practical action", "care", "unicef", "undp", "ngo"]
    company_lower = company.lower()
    for kw in ngo_keywords:
        if kw in company_lower:
            category = "ngo"
            break

    # Then try role-based classification
    for cat_key, cat_val in active.items():
        if category == "ngo" and cat_key != "healthcare":
            continue
        for r in cat_val.get("roles", []):
            if r.lower() in role.lower() or role.lower() in r.lower():
                category = cat_key
                break

    outreach = generate_outreach(company, role, category)
    print_outreach(outreach)


def cmd_filter(action, category_name, config):
    cat = config["categories"].get(category_name)
    if not cat:
        print(f"  [X] Category '{category_name}' not found.\n")
        print(f"    Available: {', '.join(config['categories'].keys())}\n")
        return
    if action == "off":
        cat["active"] = False
        save_config(config)
        print(f"  [OFF] {cat['label']}\n")
    elif action == "on":
        cat["active"] = True
        save_config(config)
        print(f"  [ON] {cat['label']}\n")
    else:
        print(f"  [X] Usage: /filter on <category> or /filter off <category>\n")


def cmd_status(config):
    print(f"  {'=' * 50}")
    print(f"  SYSTEM STATUS - Automated Job Hunt System")
    print(f"  {'=' * 50}\n")
    print(f"  Skills on record:")
    for s in config["user"]["skills"]:
        print(f"    - {s}")
    print(f"\n  Target markets: {', '.join(config['user']['target_markets'])}\n")
    print(f"  Active categories:")
    active_count = 0
    for cat_key, cat_val in config["categories"].items():
        status = "[ON]" if cat_val["active"] else "[OFF]"
        if cat_val["active"]:
            active_count += 1
        print(f"    {status}  {cat_val['label']}")
    jobs = load_jobs()
    print(f"\n  Jobs in database: {len(jobs)}")
    print(f"  Active categories: {active_count}/{len(config['categories'])}")
    print()


def print_help():
    print(f"  {'=' * 50}")
    print(f"  Job Hunt System - Commands")
    print(f"  {'=' * 50}\n")
    print(f"  /parse [paste text]       Parse job listings")
    print(f"  /leads [industry]         Generate business leads")
    print(f"  /outreach [company+role]  Generate outreach copy")
    print(f"  /filter on|off [cat]      Toggle a category on/off")
    print(f"  /status                   Show system status")
    print(f"  /help                     Show this help")
    print(f"  /exit                     Exit the system\n")


def shell(config):
    print(f"\n{'=' * 50}")
    print(f"  Job Hunt System - Zimbabwe Market")
    print(f"  Type /help for commands, /exit to quit")
    print(f"{'=' * 50}\n")
    while True:
        try:
            raw = input("  > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n  Goodbye.")
            break
        if not raw:
            continue
        if raw == "/exit":
            print("  Goodbye.\n")
            break
        elif raw == "/help":
            print_help()
        elif raw == "/status":
            cmd_status(config)
        elif raw.startswith("/parse "):
            text = raw[len("/parse "):].strip()
            if text:
                cmd_parse(text, config)
            else:
                print("  [!] Paste job text after /parse\n")
        elif raw.startswith("/leads "):
            industry = raw[len("/leads "):].strip()
            cmd_leads(industry, config)
        elif raw.startswith("/outreach "):
            args = raw[len("/outreach "):].strip()
            match = re.match(r'\[(.+?)\s*\+\s*(.+?)\]', args)
            if match:
                company = match.group(1).strip()
                role = match.group(2).strip()
                cmd_outreach(company, role, config)
            else:
                parts = [p.strip() for p in args.split("+", 1)]
                if len(parts) == 2:
                    cmd_outreach(parts[0], parts[1], config)
                else:
                    print("  [!] Usage: /outreach [Company + Role] or /outreach Company + Role\n")
        elif raw.startswith("/filter "):
            rest = raw[len("/filter "):].strip()
            parts = rest.split(None, 1)
            if len(parts) == 2 and parts[0] in ("on", "off"):
                cmd_filter(parts[0], parts[1], config)
            else:
                print("  [!] Usage: /filter on <category> or /filter off <category>\n")
        else:
            print(f"  [X] Unknown command: {raw}\n  Type /help\n")


def main():
    config = load_config()
    if len(sys.argv) > 1:
        cmd = " ".join(sys.argv[1:])
        if cmd.startswith("/parse "):
            cmd_parse(cmd[len("/parse "):].strip(), config)
        elif cmd.startswith("/leads "):
            cmd_leads(cmd[len("/leads "):].strip(), config)
        elif cmd.startswith("/outreach "):
            args = cmd[len("/outreach "):].strip()
            match = re.match(r'\[(.+?)\s*\+\s*(.+?)\]', args)
            if match:
                cmd_outreach(match.group(1).strip(), match.group(2).strip(), config)
            else:
                parts = [p.strip() for p in args.split("+", 1)]
                if len(parts) == 2:
                    cmd_outreach(parts[0], parts[1], config)
                else:
                    print("Usage: /outreach [Company + Role]")
        elif cmd.startswith("/filter "):
            rest = cmd[len("/filter "):].strip()
            parts = rest.split(None, 1)
            if len(parts) == 2 and parts[0] in ("on", "off"):
                cmd_filter(parts[0], parts[1], config)
            else:
                print("Usage: /filter on <category> or /filter off <category>")
        elif cmd == "/status":
            cmd_status(config)
        else:
            print_help()
    else:
        shell(config)


if __name__ == "__main__":
    main()
