from flask import Flask, render_template, request
import os

from utils import read_resume
from model import calculate_score

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Make sure the upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():

    score = None
    error = None

    if request.method == "POST":

        resume = request.files.get("resume")

        if not resume or resume.filename == "":
            error = "Please choose a resume file before uploading."
            return render_template("index.html", score=score, error=error)

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            resume.filename
        )

        resume.save(filepath)

        resume_text = read_resume(filepath)

        if not resume_text or not resume_text.strip():
            error = "Could not extract any text from the uploaded resume."
            return render_template("index.html", score=score, error=error)

        with open("job_description.txt", "r", encoding="utf8") as f:
            jd = f.read().strip()

        if not jd:
            error = "job_description.txt is empty. Please add a job description first."
            return render_template("index.html", score=score, error=error)

        score = calculate_score(resume_text, jd)

    return render_template("index.html", score=score, error=error)


if __name__ == "__main__":
    app.run(debug=True)