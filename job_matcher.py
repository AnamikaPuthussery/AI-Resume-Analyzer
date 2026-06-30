from skills import skills

def analyze_resume(resume_text, job_description):

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    matched = []

    missing = []

    for skill in skills:

        if skill.lower() in resume_text and skill.lower() in job_description:
            matched.append(skill)

        elif skill.lower() in job_description:
            missing.append(skill)

    total = len(matched) + len(missing)

    if total == 0:
        score = 0
    else:
        score = int((len(matched) / total) * 100)

    return score, matched, missing
