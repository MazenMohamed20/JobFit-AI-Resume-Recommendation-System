import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from src.skills import extract_skills


def match_jobs(cv_text, dataset_path="E:\\SYNTECXHUB\\JobFit AI\\data\\jobs_clean.csv"):

    df = pd.read_csv(dataset_path)

    documents = df["Skills"].tolist()
    documents.append(cv_text)

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    cv_vector = tfidf_matrix[-1]
    job_vectors = tfidf_matrix[:-1]

    tfidf_scores = cosine_similarity(cv_vector, job_vectors)[0]

    cv_skills = extract_skills(cv_text)

    final_scores = []

    for i in range(len(df)):

        job_skills = extract_skills(df.iloc[i]["Skills"])

        overlap = len(cv_skills.intersection(job_skills)) / (len(job_skills) + 1e-5)

        score = 0.5 * tfidf_scores[i] + 0.5 * overlap

        final_scores.append(score)

    df["Match Score"] = final_scores

    return df.sort_values(by="Match Score", ascending=False)