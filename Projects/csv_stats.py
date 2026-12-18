"""Read scores.csv and write per-subject statistics to summary.csv.

Run from anywhere:
    python Projects/csv_stats.py
"""

import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent
SCORES_FILE = PROJECT_DIR / "scores.csv"
SUMMARY_FILE = PROJECT_DIR / "summary.csv"


def load_scores(filename):
    """Return {subject: [score, ...]} from a student,subject,score CSV."""
    scores_by_subject = {}

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            subject = row["subject"]
            score = int(row["score"])

            if subject not in scores_by_subject:
                scores_by_subject[subject] = []
            scores_by_subject[subject].append(score)

    return scores_by_subject


def make_summary(scores_by_subject):
    """Return one summary dictionary per subject."""
    summary = []

    for subject, scores in scores_by_subject.items():
        average = sum(scores) / len(scores)
        summary.append(
            {
                "subject": subject,
                "average": f"{average:.2f}",
                "min": min(scores),
                "max": max(scores),
            }
        )

    return summary


def write_summary(filename, summary):
    """Write the summary rows to a CSV file."""
    fieldnames = ["subject", "average", "min", "max"]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary)


def main():
    scores_by_subject = load_scores(SCORES_FILE)
    summary = make_summary(scores_by_subject)
    write_summary(SUMMARY_FILE, summary)

    print("Subject summary")
    for row in summary:
        print(
            f"{row['subject']}: average {row['average']}, "
            f"min {row['min']}, max {row['max']}"
        )
    print(f"\nSaved {len(summary)} subjects to {SUMMARY_FILE.name}")


if __name__ == "__main__":
    main()
