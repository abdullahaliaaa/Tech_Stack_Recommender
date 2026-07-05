# =======================================================
# Project 3: AI Recommendation Logic
# DecodeLabs - Industrial Training Kit
# Tech Stack Recommender using TF-IDF + Cosine Similarity
# =======================================================

# ---------- Step 1: Import Libraries ----------
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------- Step 2: Dataset (Job Roles + Their Skills) ----------
data = {
    'job_role': [
        'Data Scientist',
        'Web Developer',
        'DevOps Engineer',
        'Mobile App Developer',
        'Cybersecurity Analyst',
        'AI Engineer',
        'Backend Developer',
        'Cloud Architect',
        'Data Analyst',
        'Game Developer'
    ],
    'skills': [
        'python sql machine learning data analysis statistics numpy pandas',
        'html css javascript react nodejs web design frontend',
        'docker kubernetes aws linux ci cd automation git',
        'flutter dart java android ios mobile react native',
        'networking security firewall ethical hacking linux encryption',
        'python tensorflow deep learning neural networks nlp computer vision',
        'python java sql api rest nodejs database backend',
        'aws azure cloud networking infrastructure docker security',
        'sql excel python data visualization tableau power bi reporting',
        'unity c++ game design 3d animation graphics opengl'
    ]
}

df = pd.DataFrame(data)

print("===== Job Roles Dataset =====")
print(df[['job_role']])

# ---------- Step 3: User Input (3 Skills) ----------
print("\n===== Tech Stack Recommender =====")
print("Apni 3 skills enter karein (e.g. python, sql, machine learning):")

skill1 = input("Skill 1: ").strip().lower()
skill2 = input("Skill 2: ").strip().lower()
skill3 = input("Skill 3: ").strip().lower()

user_profile = skill1 + " " + skill2 + " " + skill3
print("\nAapka profile:", user_profile)

# ---------- Step 4: TF-IDF Vectorization ----------
vectorizer = TfidfVectorizer()
job_vectors = vectorizer.fit_transform(df['skills'])
user_vector = vectorizer.transform([user_profile])

# ---------- Step 5: Cosine Similarity ----------
similarity_scores = cosine_similarity(user_vector, job_vectors)
df['similarity_score'] = similarity_scores[0]

# ---------- Step 6: Top 3 Recommendations ----------
top3 = df.sort_values('similarity_score', ascending=False).head(3)

print("\n===== Top 3 Recommended Job Roles =====")
for i, row in enumerate(top3.itertuples(), 1):
    score = round(row.similarity_score * 100, 2)
    print(f"#{i} {row.job_role} -- Match: {score}%")

print("\n===== All Roles Scored =====")
all_scored = df.sort_values('similarity_score', ascending=False)
for row in all_scored.itertuples():
    score = round(row.similarity_score * 100, 2)
    print(f"{row.job_role:<25} -> {score}%")