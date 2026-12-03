from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent
COURSES = (
    ("math", "Math", "#1f77b4"),
    ("python", "Python", "#2ca02c"),
    ("db", "DB (Database)", "#ff7f0e"),
)


def main() -> None:
    df = pd.read_csv(DATA_DIR / "scores.csv")

    if "database" in df.columns and "db" not in df.columns:
        df["db"] = df["database"]

    plt.figure(figsize=(12, 6))
    for column, label, color in COURSES:
        plt.scatter(
            df["student_id"],
            df[column],
            color=color,
            label=label,
            s=60,
            alpha=0.8,
            edgecolors="black",
            linewidth=0.5,
        )

    plt.title(
        "Student Scores in Math, Python, and DB",
        fontsize=14,
        fontweight="bold",
        pad=15,
    )
    plt.xlabel("Student ID", fontsize=12)
    plt.ylabel("Score", fontsize=12)
    plt.xticks(rotation=45, ha="right", fontsize=9)
    plt.yticks(fontsize=10)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend(title="Courses", fontsize=11, title_fontsize=11)
    plt.tight_layout()
    plt.savefig(DATA_DIR / "scattered.png", dpi=300)
    plt.close()
    print("Saved scattered.png")

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    for ax, (column, title, color) in zip(axes, COURSES):
        ax.hist(
            df[column].dropna(),
            bins=8,
            color=color,
            edgecolor="black",
            alpha=0.7,
        )
        ax.set_title(
            f"{title} Mark Distribution",
            fontsize=12,
            fontweight="bold",
        )
        ax.set_xlabel("Marks", fontsize=10)
        ax.set_ylabel("Number of Students", fontsize=10)
        ax.grid(True, linestyle="--", alpha=0.6)

    fig.suptitle(
        "Histogram of Courses' Marks",
        fontsize=15,
        fontweight="bold",
    )
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(DATA_DIR / "histo.png", dpi=300)
    plt.close()
    print("Saved histo.png")

    plt.figure(figsize=(8, 6))
    data_to_plot = [df[column].dropna() for column, _, _ in COURSES]
    labels = ["Math", "Python", "DB"]
    boxplot = plt.boxplot(
        data_to_plot,
        tick_labels=labels,
        patch_artist=True,
        medianprops={"color": "black", "linewidth": 2},
        flierprops={
            "marker": "o",
            "markersize": 6,
            "markerfacecolor": "red",
            "alpha": 0.7,
        },
    )

    colors = [color for _, _, color in COURSES]
    for patch, color in zip(boxplot["boxes"], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.6)

    plt.title(
        "Box Plot of Course Scores (Math, Python, DB)",
        fontsize=14,
        fontweight="bold",
        pad=15,
    )
    plt.xlabel("Course", fontsize=12)
    plt.ylabel("Score", fontsize=12)
    plt.grid(True, linestyle="--", alpha=0.6, axis="y")
    plt.tight_layout()
    plt.savefig(DATA_DIR / "box.png", dpi=300)
    plt.close()
    print("Saved box.png")


if __name__ == "__main__":
    main()
