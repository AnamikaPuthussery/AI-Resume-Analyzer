from job_matcher import analyze_resume
from resume_parser import extract_text
from skills import skills

from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:
        return "No file selected"

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    text = extract_text(filepath)

    found_skills = []

    for skill in skills:
        if skill.lower() in text:
            found_skills.append(skill)

    missing_skills = []

    for skill in skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    ats_score = int((len(found_skills) / len(skills)) * 100)

    if ats_score >= 80:
        suggestion = "Excellent resume! Your ATS score is very good."
    elif ats_score >= 60:
        suggestion = "Good resume. Add more relevant technical skills to improve."
    elif ats_score >= 40:
        suggestion = "Average resume. Include more projects, skills, and certifications."
    else:
        suggestion = "Your resume needs significant improvement. Add skills, projects, and achievements."
    
    job_description = request.form["job_description"]

    score, matched, missing = analyze_resume(
    text,
    job_description
    )



    return render_template(
    "result.html",
    filename=file.filename,
    ats_score=score,
    skills=matched,
    missing_skills=missing,
    suggestion=suggestion
)




if __name__ == "__main__":
    app.run(debug=True)

