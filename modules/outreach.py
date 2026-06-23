def generate_outreach(company, role, category="tech"):
    return {
        "company": company,
        "role": role,
        "category": category,
        "formal_email": _formal_email(company, role, category),
        "linkedin_pitch": _linkedin_pitch(company, role, category),
    }


def _formal_email(company, role, category):
    if category in ("ngo", "education", "healthcare"):
        return _ngo_email(company, role)
    elif category in ("tech", "web-dev", "mechatronics", "electronics"):
        return _tech_email(company, role)
    else:
        return _general_email(company, role)


def _tech_email(company, role):
    return f"""Subject: Application for {role} - Python / React / IoT Engineer

Dear Hiring Manager,

I am writing to apply for the {role} position at {company}.

With hands-on experience in Python, React, C++, and embedded systems (Arduino), I bring a full-stack and hardware-literate skillset that is rare in the current Zimbabwe market. I can:

- Build responsive web dashboards (React + Python backend)
- Prototype and deploy IoT sensor nodes (Arduino, C++, soldering)
- Maintain and troubleshoot electronics and field hardware

I hold 8 O-Levels and have built functional IoT projects including smart metering and sensor monitoring systems.

I am available for an immediate interview and can start at short notice.

Kind regards,
[Your Name]
[Your Phone]
[Your Email]"""


def _ngo_email(company, role):
    return f"""Subject: Application for {role} - Technical & Data Support

Dear Programs Manager / HR Lead,

I am writing to express my interest in the {role} position at {company}.

I bring practical skills in data management, basic web development, and hardware maintenance that align well with NGO field operations in Zimbabwe. I am comfortable:

- Managing and visualizing field data using Python and web dashboards
- Maintaining IT equipment, sensors, and office hardware
- Supporting M&E teams with data collection tools and reporting

I hold 8 O-Levels and have experience building practical technical solutions for community-level challenges.

I look forward to contributing to {company}'s mission.

Kind regards,
[Your Name]
[Your Phone]
[Your Email]"""


def _general_email(company, role):
    return f"""Subject: Application for {role} - Multi-Skilled & Ready to Contribute

Dear Hiring Manager,

I am applying for the {role} position at {company}.

I am a versatile and hardworking professional with a strong foundation in technology and problem-solving. My background includes:

- Web development (Python, React)
- Hardware troubleshooting and soldering
- Customer service and team collaboration
- Fast learner with 8 O-Levels

I am eager to bring my energy and technical adaptability to {company}.

I am available for interview at your earliest convenience.

Kind regards,
[Your Name]
[Your Phone]
[Your Email]"""


def _linkedin_pitch(company, role, category):
    if category in ("ngo", "education", "healthcare"):
        return _ngo_linkedin(company, role)
    elif category in ("tech", "web-dev", "mechatronics", "electronics"):
        return _tech_linkedin(company, role)
    else:
        return _general_linkedin(company, role)


def _tech_linkedin(company, role):
    return (
        f"Hi - I've been following {company}'s work and noticed you may be looking "
        f"for a {role}. I bring Python, React, and hardware skills (Arduino, soldering) "
        f"- happy to send my CV or chat briefly about how I can add value. "
        f"Thanks for your time."
    )


def _ngo_linkedin(company, role):
    return (
        f"Hi - I admire the work {company} is doing. I'm a versatile technical "
        f"professional with skills in data management, web tools, and field hardware "
        f"- interested in the {role} role. Would be glad to connect and share my CV."
    )


def _general_linkedin(company, role):
    return (
        f"Hi - I'm reaching out regarding the {role} role at {company}. "
        f"I'm hardworking, adaptable, and bring both technical and customer-facing "
        f"experience. Would love to connect and discuss further."
    )


def print_outreach(outreach):
    print(f"  {'=' * 55}")
    print(f"  OUTREACH: {outreach['company']} - {outreach['role']}")
    print(f"  Category: {outreach['category']}")
    print(f"  {'=' * 55}\n")
    print(f"  --- Variation A: Formal Email ---")
    for line in outreach["formal_email"].split("\n"):
        print(f"  |  {line}")
    print(f"\n  --- Variation B: LinkedIn / InMail ---")
    print(f"  |  {outreach['linkedin_pitch']}")
    print(f"\n")
