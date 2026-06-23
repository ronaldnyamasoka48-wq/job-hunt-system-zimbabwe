import json
import random


def generate_leads(industry, config, company_db=None):
    if company_db is None:
        company_db = config.get("zim_companies_db", {})

    all_companies = []
    for sector, companies in company_db.items():
        all_companies.extend(companies)

    if industry:
        industry_lower = industry.lower()
        matches = [c for c in all_companies if industry_lower in c["industry"].lower()]
        if not matches:
            matches = [c for c in all_companies if industry_lower in c["name"].lower()]
        if not matches:
            matches = all_companies
    else:
        matches = all_companies

    selected = random.sample(matches, min(2, len(matches)))
    if len(selected) < 2 and len(matches) >= 2:
        extra = [c for c in matches if c["name"] not in [s["name"] for s in selected]]
        selected.append(random.choice(extra))

    results = []
    for company in selected[:2]:
        profile = build_company_profile(company, industry, config)
        results.append(profile)

    return results


def build_company_profile(company, industry, config):
    name = company["name"]
    sector = company.get("industry", "General")

    decision_makers = get_decision_makers(sector)
    value_hook = get_value_hook(name, sector, industry, config)

    return {
        "company": name,
        "sector": sector,
        "base": company.get("base", "Harare"),
        "decision_makers": decision_makers,
        "value_hook": value_hook,
    }


def get_decision_makers(sector):
    sector_map = {
        "fintech": ["Head of Engineering", "CTO", "Digital Transformation Lead"],
        "banking": ["IT Director", "Head of Digital Channels", "Operations Manager"],
        "telecom": ["Chief Technology Officer", "IoT Product Manager", "Network Operations Lead"],
        "ngo": ["Programs Director", "ICT Coordinator", "Country Director"],
        "manufacturing": ["Plant Manager", "Engineering Manager", "Operations Director"],
        "retail": ["IT Manager", "Operations Manager", "Supply Chain Lead"],
        "isp": ["Technical Director", "Head of Customer Operations", "Network Engineer Lead"],
        "education": ["ICT Director", "Programs Manager", "Head of Operations"],
        "health": ["Health Informatics Lead", "Programs Director", "Operations Manager"],
        "hospitality": ["General Manager", "Front Office Manager", "Operations Manager"],
        "financial": ["Head of IT", "Digital Lead", "Innovation Manager"],
    }
    for key, roles in sector_map.items():
        if key in sector.lower():
            return roles
    return ["IT Director", "Operations Manager", "Department Head"]


def get_value_hook(company, sector, industry, config):
    hooks = {
        "fintech": (
            f"{company} likely needs to reduce mobile-money system downtime and "
            "improve USSD/app reliability. An engineer with Python and React skills "
            "can build lightweight dashboards for transaction monitoring and automate "
            "incident response."
        ),
        "telecom": (
            f"{company} is probably investing in IoT for smart metering or fleet tracking. "
            "An engineer with Arduino and C++ can prototype sensor nodes and build "
            "the data pipeline, cutting reliance on expensive external consultants."
        ),
        "ngo": (
            f"{company} manages field data collection across multiple districts. "
            "A technical officer who can build simple data dashboards (Python + React) "
            "and maintain IoT field sensors would reduce reporting delays from weeks to days."
        ),
        "banking": (
            f"{company} is expanding digital channels. They need a developer who can "
            "build internal tools, automate report generation, and support their agency "
            "banking infrastructure with full-stack Python and React skills."
        ),
        "manufacturing": (
            f"{company} operates production lines that need basic automation and "
            "condition monitoring. An engineer with C++, Arduino, and soldering skills "
            "can build low-cost sensor rigs and PLC interfaces in-house."
        ),
        "isp": (
            f"{company} manages customer premises equipment and network infrastructure. "
            "A technician who can solder, debug hardware, and build simple monitoring "
            "dashboards would improve field service turnaround time."
        ),
    }
    for key, hook in hooks.items():
        if key in sector.lower() or (industry and key in industry.lower()):
            return hook
    return (
        f"{company} could benefit from a multi-skilled technical hire who can "
        "bridge software and hardware - building internal tools, maintaining equipment, "
        "and reducing vendor dependency - at a fraction of the cost of separate specialists."
    )


def print_leads(leads):
    if not leads:
        print("  No leads generated.\n")
        return
    for lead in leads:
        print(f"  {'=' * 55}")
        print(f"  Company:       {lead['company']}")
        print(f"  Sector:        {lead['sector']}")
        print(f"  Base:          {lead['base']}")
        print(f"\n  TARGET Decision-Makers to target:")
        for dm in lead["decision_makers"]:
            print(f"     - {dm}")
        print(f"\n  VALUE HOOK:")
        print(f"     {lead['value_hook']}")
        print(f"  {'=' * 55}\n")
