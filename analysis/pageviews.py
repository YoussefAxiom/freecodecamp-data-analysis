#!/usr/bin/env python3
"""A complete small analysis on real data: clean, describe, plot, and say what it means.

Data: daily page views on the freeCodeCamp forum, May 2016 to December 2019.

    python3 analysis/pageviews.py        # prints the description, writes two plots, two conclusions
"""

import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data" / "pageviews.csv"


def load(path=DATA):
    frame = pd.read_csv(path, index_col="date", parse_dates=True)
    frame.columns = ["views"]
    return frame


def clean(frame):
    """Drop the top and bottom 2.5% of days: spikes and outages are real but not the trend."""
    low, high = frame["views"].quantile(0.025), frame["views"].quantile(0.975)
    return frame[(frame["views"] >= low) & (frame["views"] <= high)].copy()


def describe(frame):
    series = frame["views"]
    return {
        "days": int(series.count()),
        "mean": round(float(series.mean()), 2),
        "median": round(float(series.median()), 2),
        "std": round(float(series.std()), 2),
        "min": int(series.min()),
        "max": int(series.max()),
        "first_day": str(frame.index.min().date()),
        "last_day": str(frame.index.max().date()),
    }


def monthly_mean(frame):
    return frame["views"].resample("MS").mean()


def plot_trend(frame, path):
    fig, ax = plt.subplots(figsize=(12, 4.5))
    monthly_mean(frame).plot(ax=ax, color="tab:blue")
    ax.set_title("Average daily page views per month, freeCodeCamp forum")
    ax.set_xlabel("Month")
    ax.set_ylabel("Average page views")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


def plot_distribution(frame, path):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    frame["views"].plot(kind="hist", bins=40, ax=ax, color="tab:green")
    ax.set_title("Distribution of daily page views after cleaning")
    ax.set_xlabel("Page views in a day")
    ax.set_ylabel("Number of days")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


def conclusions(frame):
    stats = describe(frame)
    monthly = monthly_mean(frame)
    first_year = monthly.iloc[:12].mean()
    last_year = monthly.iloc[-12:].mean()
    growth = (last_year - first_year) / first_year * 100
    skew = "right-skewed" if stats["mean"] > stats["median"] else "left-skewed or symmetric"
    return [
        f"The series is {skew}: mean {stats['mean']:.0f} against median {stats['median']:.0f}, "
        f"so a typical day is below the average and a handful of big days pull it up.",
        f"Growth is real but uneven: the last twelve months average {last_year:.0f} views a day "
        f"against {first_year:.0f} in the first twelve, {growth:+.0f}%.",
    ]


def main():
    frame = load()
    clean_frame = clean(frame)
    print(f"read {len(frame)} days, {len(clean_frame)} survive the percentile filter")
    stats = describe(clean_frame)
    for key, value in stats.items():
        print(f"  {key:<10} {value}")

    trend = plot_trend(clean_frame, HERE / "trend.png")
    distribution = plot_distribution(clean_frame, HERE / "distribution.png")
    print(f"wrote {trend.name} and {distribution.name}")

    print("\nconclusions:")
    for line in conclusions(clean_frame):
        print("  -", line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
