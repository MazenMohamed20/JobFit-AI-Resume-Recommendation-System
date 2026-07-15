import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from src.model import match_jobs
# =========================
# Normalize text
# =========================
def normalize(text):
    return text.lower().strip()


# =========================
# Evaluation Function
# =========================
def evaluate_model(cv_samples, true_jobs, k=3):

    total = len(cv_samples)

    top1_correct = 0
    topk_correct = 0
    mrr_score = 0

    for cv_text, true_job in zip(cv_samples, true_jobs):

        results = match_jobs(cv_text)

        # normalize
        results["Job Title"] = results["Job Title"].apply(normalize)
        true_job = normalize(true_job)

        top_jobs = results["Job Title"].values

        # =====================
        # Top-1
        # =====================
        if top_jobs[0] == true_job:
            top1_correct += 1

        # =====================
        # Top-K
        # =====================
        if true_job in top_jobs[:k]:
            topk_correct += 1

        # =====================
        # MRR (Mean Reciprocal Rank)
        # =====================
        rank = 0
        for i, job in enumerate(top_jobs):
            if job == true_job:
                rank = i + 1
                break

        if rank > 0:
            mrr_score += 1 / rank

    return {
        "Total Samples": total,
        "Top-1 Accuracy": top1_correct / total,
        f"Top-{k} Accuracy": topk_correct / total,
        "MRR Score": mrr_score / total
    }


# =========================
# Test Run
# =========================
if __name__ == "__main__":

    cv_samples = [
        "python sql excel power bi data analysis statistics",
        "python machine learning deep learning tensorflow",
        "aws docker kubernetes devops linux",
        "html css javascript react frontend ui ux",
        "python sql spark data engineering big data"
    ]

    true_jobs = [
        "Data Analyst",
        "ML Engineer",
        "DevOps Engineer",
        "Frontend Developer",
        "Data Engineer"
    ]

    results = evaluate_model(cv_samples, true_jobs, k=3)

    print("\n🔥 Evaluation Results:\n")

    for k, v in results.items():
        print(f"{k}: {v}")