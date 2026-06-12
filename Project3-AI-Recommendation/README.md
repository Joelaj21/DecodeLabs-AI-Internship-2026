# Project 3: AI Recommendation Logic 🎯

## Description
A content-based Tech Stack Recommender that maps user skills
to job roles using TF-IDF vectorization and Cosine Similarity.
Implements a 4-step pipeline: Ingestion → Scoring → Sorting → Filtering.

## How to Run
```bash
pip install scikit-learn
python recommender.py
```

## Key Concepts
- Content-Based Filtering vs Collaborative Filtering
- TF-IDF Weighting (rewards specific, penalizes generic terms)
- Cosine Similarity (magnitude-invariant, range 0 to 1)
- Cold Start Problem & bypass strategies
- Top-N Filtering to prevent choice overload

## Technologies Used
- Python
- scikit-learn

## Sample Output
```
===============================================
  DecodeLabs - Tech Stack Recommender
===============================================
Enter skills one by one. Type 'done' when finished.

  Skill 1: python
  Skill 2: machine learning
  Skill 3: sql
  done

===============================================
      TOP 3 RECOMMENDED CAREER PATHS
===============================================

  #1  Data Scientist
       Match Score : 85.00%
       Key Skills  : python sql machine learning data analysis...

  #2  ML Engineer
       Match Score : 72.00%
       Key Skills  : python tensorflow keras pytorch deep learning...

  #3  Data Analyst
       Match Score : 60.00%
       Key Skills  : sql excel power bi tableau data visualization...
```