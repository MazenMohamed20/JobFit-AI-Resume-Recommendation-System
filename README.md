<p align="center">
  <img src="https://raw.githubusercontent.com/MazenMohamed20/MazenMohamed20/main/assets/30-repo-jobfit-ai.png" alt="jobfit-ai" width="100%">
</p>

# JobFit AI

Upload a CV as a PDF and get a ranked list of matching job roles, scored by TF-IDF similarity blended with skill overlap.

This is a small, rule-based matching prototype. It is not a trained model and it is only as good as its job list, which is currently tiny (see Limitations).

## How the matching works

1. `src/cv_reader.py` extracts text from the PDF with `pdfplumber`.
2. `src/skills.py` finds known skills in the text from a fixed list of 22 (Python, SQL, TensorFlow, Docker, AWS and so on).
3. `src/model.py` compares the CV to each job's skill text:
   - TF-IDF vectors and cosine similarity between the CV and the job;
   - skill overlap: the share of the job's skills that the CV contains.
4. The final score is `0.5 * cosine similarity + 0.5 * skill overlap`, and jobs are returned best first.

`app/app.py` wraps this in a Streamlit page with a PDF uploader. `main.py` runs the same thing from the command line on a CV file.

## Evaluation

`src/evaluation.py` measures Top-1 accuracy, Top-3 accuracy and mean reciprocal rank. The previous README quoted 80% / 100% / 0.90. Those come from running it on **five short hand-written skill strings** (one per role), so they show the code works, not that the system generalises to real CVs. No evaluation on real resumes is included.

## Data

| File | What it is |
| --- | --- |
| `data/jobs_clean.csv` | the file the matcher actually uses: 7 hand-written roles and skill lists |
| `data/jobs_hybrid.csv` | 3,000 randomly generated synthetic postings merged with `Jobs.csv`, produced by `src/generate_hybrid.py`; not used by the matcher |
| `data/Jobs.csv` | a Kaggle job dataset used as input to the hybrid file |

## Stack

Python, pandas, scikit-learn (TF-IDF, cosine similarity), pdfplumber, Streamlit.

## Repository layout

```
app/app.py            Streamlit interface
main.py               command-line run on a CV
src/                  cv_reader, skills, model, evaluation, clean_dataset, generate_hybrid
tests/                unit tests for the skill extraction and the matcher
data/                 job lists and a sample CV
```

## Run it locally

```bash
git clone https://github.com/MazenMohamed20/JobFit-AI-Resume-Recommendation-System.git
cd JobFit-AI-Resume-Recommendation-System
pip install -r requirements.txt
```

`src/model.py`, `main.py` and a few helper scripts use absolute Windows paths from the author's machine (`E:\SYNTECXHUB\JobFit AI\...`); change them to `data/jobs_clean.csv` and a CV path of your choice first.

```bash
python main.py                 # prints the top 10 matches for one PDF
streamlit run app/app.py       # the web interface
```

## Tests

```bash
python -m unittest discover -s tests -v
```

`tests/test_matching.py` covers skill extraction from a CV string and the matcher itself: one row per job, the closest job ranked first, a `Match Score` between 0 and 1 in descending order, and a job with no overlap still getting a score. The matcher is called with an explicit CSV path and plain CV text, so the tests need no PDF, no Windows paths and no Streamlit. `.github/workflows/tests.yml` runs them on every push to `main` and on every pull request.

## Known issues

- The Streamlit page draws a bar chart from a `Match %` column that the matcher does not produce, so the chart step will fail until that column is added.
- Only 7 job roles are matched against, so every CV gets a ranking over 7 options.
- Skill detection is plain substring matching on 22 keywords.

## Ideas for next steps

Use the larger job dataset, add a real skills taxonomy, and evaluate on labelled CVs.

## Author

Mazen Mohamed Fayez, [@MazenMohamed20](https://github.com/MazenMohamed20)



