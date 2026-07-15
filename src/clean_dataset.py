import pandas as pd

def build_clean_dataset():

    data = [
        ["Data Analyst", "python sql excel power bi data analysis data visualization"],
        ["Data Scientist", "python machine learning deep learning tensorflow statistics"],
        ["ML Engineer", "python machine learning tensorflow pytorch docker"],
        ["Backend Developer", "python django flask sql rest api"],
        ["Frontend Developer", "html css javascript react ui ux"],
        ["DevOps Engineer", "docker kubernetes aws linux ci cd"],
        ["Data Engineer", "python sql spark hadoop etl data warehousing"]
    ]

    df = pd.DataFrame(data, columns=["Job Title", "Skills"])

    df.to_csv("E:\\SYNTECXHUB\\JobFit AI\\data\\jobs_clean.csv", index=False)

    print("Clean dataset created ✔")


if __name__ == "__main__":
    build_clean_dataset()