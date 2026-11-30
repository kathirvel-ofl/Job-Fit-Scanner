class FitScorer:
    """Compares the skills in a resume with the skills a job asks for."""

    def __init__(self, extractor):
        self.extractor = extractor

    def score(self, resume_text, job_text):
        resume_skills = self.extractor.extract(resume_text)
        job_skills = self.extractor.extract(job_text)

        matched= resume_skills & job_skills
        missing = job_skills - resume_skills
        extra = resume_skills - job_skills

        if job_skills:
            percent = round(len(matched) / len(job_skills) * 100)
        else:
            percent = 0

        return {
            "percent": percent,
            "label": self.label(percent),
            "matched": sorted(matched),
            "missing": sorted(missing),
            "extra": sorted(extra),
            "job_skill_count": len(job_skills),
        }

    @staticmethod
    def label(percent):
        if percent >= 70:
            return "Strong fit - apply"
        if percent >= 40:
            return "Possible fit - improve first"
        return "Weak fit - skip or learn first"