from pathlib import Path

from flask import Flask, render_template, request

from scanner.database import ScanHistory
from scanner.scorer import FitScorer
from scanner.skills import SkillExtractor

BASE = Path(__file__).parent
app = Flask(__name__)

extractor = SkillExtractor(BASE / "data" / "skills.json")
scorer = FitScorer(extractor)
history = ScanHistory(BASE / "scans.db")


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    resume_text = ""
    job_text = ""
    title = ""
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        resume_text = request.form.get("resume", "")
        job_text = request.form.get("job", "")
        if resume_text.strip() and job_text.strip():
            result = scorer.score(resume_text, job_text)
            history.save(title, result)
    return render_template("index.html", result=result, resume=resume_text, job=job_text, title=title)


@app.route("/history")
def show_history():
    return render_template("history.html", scans=history.all())


if __name__ == "__main__":
    app.run(debug=True)