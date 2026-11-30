import json
import re

class SkillExtractor:
    """Finds known skills inside a piece of text."""

    def __init__(self, skills_path):
        with open(skills_path, encoding="utf-8") as f:
            self.skills = json.load(f)   #{"Python": ["python"], ...}


    def extract(self, text):
        text = text.lower()
        found = set()
        for skills, variants in self.skills.items():
            for variant in variants:
                # the word must not be glued to other letters or digits
                pattern = r"(?<![a-z0-9])" + re.escape(variant) + r"(?![a-z0-9])"
                if re.search(pattern, text):
                    found.add(skills)
                    break
        return found
