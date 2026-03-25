def generate_summary(skills, experience):
    return f"A candidate skilled in {skills} with experience in {experience}"

def extract_skills(text):
    skills = []
    text = text.lower()
    if "python" in text:
        skills.append("Python")
    if "django" in text:
        skills.append("Django")
    if "html" in text:
        skills.append("HTML")
    return ", ".join(skills)