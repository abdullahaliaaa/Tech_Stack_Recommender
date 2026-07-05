# Tech Stack Recommender

Ek simple **Python-based recommendation engine** jo user ki **3 skills** ko input lekar **top 3 job roles** recommend karta hai. Ye **TF-IDF Vectorization** aur **Cosine Similarity** ka use karta hai skills aur job roles ke beech match find karne ke liye.

## Features

- Content-based filtering using TF-IDF + Cosine Similarity
- 10 predefined job roles (Data Scientist, Web Developer, DevOps Engineer, etc.)
- Bilingual Hinglish interface
- Percentage-based match score for each recommendation
- Lightweight — single file, no external data dependencies

## Requirements

- Python 3.x
- pandas
- scikit-learn

Install dependencies:

```bash
pip install pandas scikit-learn
```

## Usage

```bash
python project3.py
```

1. Program 10 job roles unki required skills ke saath display karega.
2. Aapko **3 skills** enter karni hain (e.g. `python`, `machine learning`, `sql`).
3. Program aapke profile ke hisaab se **top 3 recommended job roles** percentage match ke saath dikhayega.
4. Saare job roles descending order of match percentage bhi print honge.

## Example

```
===== Tech Stack Recommender =====
Apni 3 skills enter karein (e.g. python, sql, machine learning):
Skill 1: python
Skill 2: machine learning
Skill 3: sql

Aapka profile: python machine learning sql

===== Top 3 Recommended Job Roles =====
#1 Data Scientist -- Match: 47.56%
#2 Data Analyst -- Match: 32.49%
#3 Backend Developer -- Match: 13.26%
```

## Project Structure

```
Tech_Stack_Recommender/
├── project3.py          # Main application (77 lines)
└── README.md            # Ye file
```

## How It Works

1. **Dataset** — 10 job roles with associated skills hardcoded as a dictionary.
2. **DataFrame** — Data pandas DataFrame mein convert kiya jata hai.
3. **User Input** — 3 skills input lekar ek profile string banai jati hai.
4. **TF-IDF Vectorization** — Skills aur user profile ko numerical vectors mein convert kiya jata hai.
5. **Cosine Similarity** — Har job role ke skills aur user profile ke beech similarity score calculate hota hai.
6. **Top 3 Recommendations** — Sabse zyada matches wale 3 roles display hote hain.

## Job Roles Included

| # | Job Role |
|---|----------|
| 1 | Data Scientist |
| 2 | Web Developer |
| 3 | DevOps Engineer |
| 4 | Mobile App Developer |
| 5 | Cybersecurity Analyst |
| 6 | AI Engineer |
| 7 | Backend Developer |
| 8 | Cloud Architect |
| 9 | Data Analyst |
| 10 | Game Developer |

## License

MIT License
