# Project 3: AI Recommendation Logic
# DecodeLabs Industrial Training | Batch 2026

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Dataset: Job Roles as Items
JOB_DATASET = [
    {"title": "Data Scientist",      "skills": "python sql machine learning data analysis statistics pandas numpy"},
    {"title": "DevOps Engineer",     "skills": "aws docker kubernetes linux ci cd automation shell scripting"},
    {"title": "Backend Developer",   "skills": "java python sql apis rest django flask databases"},
    {"title": "Frontend Developer",  "skills": "javascript html css react vue ui ux design web"},
    {"title": "ML Engineer",         "skills": "python tensorflow keras pytorch deep learning neural networks"},
    {"title": "Cloud Architect",     "skills": "aws azure cloud automation infrastructure terraform docker"},
    {"title": "Data Analyst",        "skills": "sql excel power bi tableau data visualization python statistics"},
    {"title": "Cybersecurity Analyst","skills": "network security linux firewall python ethical hacking encryption"},
    {"title": "Full Stack Developer", "skills": "javascript react node python django sql html css apis"},
    {"title": "AI Research Scientist","skills": "python research deep learning nlp computer vision mathematics"},
]

def get_recommendations(user_skills, top_n=3):
    """4-Step Ranking Pipeline: Ingestion → Scoring → Sorting → Filtering"""

    # Step 1: INGESTION - Build corpus
    corpus = [job["skills"] for job in JOB_DATASET]
    user_profile = " ".join(user_skills).lower()

    # Step 2: SCORING - TF-IDF + Cosine Similarity
    vectorizer = TfidfVectorizer()
    all_vectors = vectorizer.fit_transform(corpus)
    user_vector = vectorizer.transform([user_profile])

    scores = cosine_similarity(user_vector, all_vectors)[0]

    # Step 3: SORTING - Rank by score descending
    ranked = sorted(
        zip(JOB_DATASET, scores),
        key=lambda x: x[1],
        reverse=True
    )

    # Step 4: FILTERING - Return Top-N
    return ranked[:top_n]

def main():
    print("=" * 45)
    print("  DecodeLabs - Tech Stack Recommender")
    print("=" * 45)
    print("Enter your skills to get job role recommendations.")
    print("(Minimum 3 skills for accurate results)\n")

    # Cold Start Bypass: Onboarding Survey
    skills = []
    print("Enter skills one by one. Type 'done' when finished.\n")
    while True:
        skill = input(f"  Skill {len(skills)+1}: ").strip()
        if skill.lower() == "done":
            if len(skills) < 3:
                print("  Please enter at least 3 skills.\n")
            else:
                break
        elif skill:
            skills.append(skill)

    print(f"\nYour Profile: {skills}")
    print("\nRunning similarity engine...\n")

    results = get_recommendations(skills, top_n=3)

    print("=" * 45)
    print("      TOP 3 RECOMMENDED CAREER PATHS")
    print("=" * 45)
    for rank, (job, score) in enumerate(results, 1):
        print(f"\n  #{rank}  {job['title']}")
        print(f"       Match Score : {score:.2%}")
        print(f"       Key Skills  : {job['skills'][:50]}...")

    print("\n" + "=" * 45)
    print("  Recommendation complete. Keep building!")

if __name__ == "__main__":
    main()