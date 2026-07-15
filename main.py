from src.cv_reader import extract_text_from_pdf
from src.model import match_jobs


# 1. Read CV
cv_text = extract_text_from_pdf("E:\\SYNTECXHUB\\JobFit AI\\data\\Mazen_Mohamed_Fayez_CV.pdf")

print("CV Loaded Successfully!\n")

# 2. Get Recommendations
results = match_jobs(cv_text)

# 3. Show Top 10
print("\n🔥 Top Job Matches:\n")
print(results.head(10))