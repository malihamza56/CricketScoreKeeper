"""Matplotlib chart helpers for cricket reports."""
from matplotlib.figure import Figure
from src.analytics.analysis import cumulative_runs_by_over


def cumulative_runs_figure(innings, title="Cumulative Runs by Over"):
    points = cumulative_runs_by_over(innings)
    figure = Figure(figsize=(7.2, 3.6), dpi=100, tight_layout=True)
    axis = figure.add_subplot(111)
    axis.set_title(title)
    axis.set_xlabel("Over")
    axis.set_ylabel("Cumulative Runs")
    axis.grid(True, alpha=0.25)
    if points:
        overs, runs = zip(*points)
        axis.plot(overs, runs, marker="o", linewidth=2)
        axis.set_xticks(list(overs))
    else:
        axis.text(0.5, 0.5, "No delivery data available", ha="center", va="center", transform=axis.transAxes)
    return figure
