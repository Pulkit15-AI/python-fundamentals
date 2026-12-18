"""Day 9 extra practice: find the top student in each subject.

If students tie for the highest score in a subject, every tied student is kept.
The program reads Projects/scores.csv and writes Projects/toppers.csv.
"""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SCORES_FILE = ROOT / "Projects" / "scores.csv"
TOPPERS_FILE = ROOT / "Projects" / "toppers.csv"


def find_toppers(filename):
    """Return the best result(s) for every subject."""
    best_by_subject = {}

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            subject = row["subject"]
            student = row["student"]
            score = int(row["score"])

            if subject not in best_by_subject or score > best_by_subject[subject]["score"]:
                best_by_subject[subject] = {"score": score, "students": [student]}
            elif score == best_by_subject[subject]["score"]:
                best_by_subject[subject]["students"].append(student)

    return best_by_subject


def write_toppers(filename, best_by_subject):
    """Write one row per subject and top-scoring student."""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["subject", "student", "score"])
        writer.writeheader()

        for subject, result in best_by_subject.items():
            for student in result["students"]:
                writer.writerow(
                    {"subject": subject, "student": student, "score": result["score"]}
                )


def main():
    best_by_subject = find_toppers(SCORES_FILE)
    write_toppers(TOPPERS_FILE, best_by_subject)

    print("Top scorer(s) by subject")
    for subject, result in best_by_subject.items():
        for student in result["students"]:
            print(f"{subject}: {student} ({result['score']})")
    print(f"\nSaved to {TOPPERS_FILE.name}")


if __name__ == "__main__":
    main()
