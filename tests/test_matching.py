"""Tests for ``src/skills.py`` and the matcher in ``src/model.py``.

Run from the repo root:

    python -m unittest discover -s tests -v

``match_jobs`` is called with an explicit dataset path and plain CV text, so
these tests need no Windows paths, no PDF and no Streamlit. The job list is a
small CSV written into a temporary directory.
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.model import match_jobs
from src.skills import extract_skills


class ExtractSkillsTests(unittest.TestCase):

    def test_finds_a_skill_by_name(self):
        self.assertEqual(extract_skills("Built models in Python"), {"python"})

    def test_is_case_insensitive(self):
        self.assertEqual(extract_skills("PYTHON and SQL"), {"python", "sql"})

    def test_finds_multi_word_skills(self):
        self.assertEqual(extract_skills("Power BI dashboards"), {"power bi"})

    def test_returns_every_skill_it_finds(self):
        self.assertEqual(
            extract_skills("Python, SQL, Docker and AWS"),
            {"python", "sql", "docker", "aws"},
        )

    def test_returns_an_empty_set_when_nothing_matches(self):
        self.assertEqual(extract_skills("communication and teamwork"), set())

    def test_matching_is_substring_based(self):
        # Known limitation rather than a goal: the pool entry "java" also
        # matches inside "javascript".
        self.assertEqual(extract_skills("javascript"), {"java"})


JOBS = """Job Title,Skills
Data Scientist,python sql machine learning
Backend Developer,java django docker
Data Analyst,sql excel power bi
"""


class MatchJobsTests(unittest.TestCase):

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.dataset = os.path.join(self.directory.name, "jobs.csv")
        with open(self.dataset, "w", encoding="utf-8") as handle:
            handle.write(JOBS)

    def test_returns_one_row_per_job(self):
        result = match_jobs("python sql", dataset_path=self.dataset)
        self.assertEqual(len(result), 3)

    def test_ranks_the_closest_job_first(self):
        result = match_jobs(
            "python sql machine learning",
            dataset_path=self.dataset,
        )
        self.assertEqual(result.iloc[0]["Job Title"], "Data Scientist")

    def test_adds_a_match_score_between_zero_and_one(self):
        result = match_jobs("python", dataset_path=self.dataset)
        self.assertIn("Match Score", result.columns)
        self.assertTrue(result["Match Score"].between(0, 1).all())

    def test_scores_come_back_best_first(self):
        result = match_jobs("sql excel", dataset_path=self.dataset)
        scores = result["Match Score"].tolist()
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_a_job_with_no_overlap_still_gets_a_score(self):
        result = match_jobs("photography", dataset_path=self.dataset)
        self.assertEqual(len(result), 3)
        self.assertTrue((result["Match Score"] >= 0).all())


if __name__ == "__main__":
    unittest.main()
