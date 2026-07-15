import random
from pathlib import Path
import pandas as pd

# =========================
# 1. Synthetic Data Generator
# =========================

job_roles = [
    "Data Analyst", "Data Scientist", "ML Engineer",
    "AI Engineer", "Backend Developer", "Frontend Developer",
    "DevOps Engineer", "BI Analyst", "Software Engineer",
    "Data Engineer", "Cloud Engineer", "Cyber Security Analyst"
]

skills_pool = [
    "python", "java", "c++", "sql", "excel", "power bi",
    "tableau", "machine learning", "deep learning",
    "tensorflow", "pytorch", "django", "flask",
    "aws", "azure", "gcp", "docker", "kubernetes",
    "linux", "statistics", "data visualization",
    "nlp", "spark", "hadoop", "git", "rest api",
    "react", "javascript", "html", "css"
]


def generate_synthetic(n=3000):
    data = []

    for _ in range(n):
        job = random.choice(job_roles)

        num_skills = random.randint(4, 9)
        skills = random.sample(skills_pool, num_skills)

        data.append([
            job,
            " ".join(skills)
        ])

    return pd.DataFrame(data, columns=["Job Title", "Skills"])


# =========================
# 2. Kaggle Data Loader
# =========================

def load_kaggle(path):
    df = pd.read_csv(path)

    # clean data
    df = df.dropna()

    # rename columns to match synthetic data
    df = df.rename(columns={
        df.columns[0]: "Job Title",
        df.columns[1]: "Skills"
    })

    # keep only the essential columns
    df = df[["Job Title", "Skills"]]

    return df


# =========================
# 3. Build Hybrid Dataset
# =========================

def build_hybrid(
    kaggle_path=None,
    output_path=None,
):
    base_dir = Path(__file__).resolve().parent.parent
    if kaggle_path is None:
        kaggle_path = base_dir / "data" / "Jobs.csv"
    else:
        kaggle_path = Path(kaggle_path)

    if output_path is None:
        output_path = base_dir / "data" / "jobs_hybrid.csv"
    else:
        output_path = Path(output_path)

    print("Generating synthetic data...")
    synthetic = generate_synthetic(3000)

    print(f"Loading Kaggle data from {kaggle_path}...")
    kaggle = load_kaggle(kaggle_path)

    print("Merging datasets...")
    combined = pd.concat([synthetic, kaggle], ignore_index=True)

    # shuffle dataset
    combined = combined.sample(frac=1).reset_index(drop=True)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    combined.to_csv(output_path, index=False)

    print("Done!")
    print(f"Total records: {len(combined)}")
    print(f"Saved to: {output_path}")


# =========================
# 4. Run
# =========================

if __name__ == "__main__":
    build_hybrid()