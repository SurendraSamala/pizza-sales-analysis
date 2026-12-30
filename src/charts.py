"""Matplotlib / Seaborn chart builders."""
import matplotlib.pyplot as plt
import seaborn as sns

RED, GREEN = "#B3261E", "#2F6B45"
sns.set_theme(style="whitegrid")


def bar(series, title, ylabel, color=RED, horizontal=False):
    fig, ax = plt.subplots(figsize=(7, 4))
    labels, values = series.index.astype(str), series.values
    if horizontal:
        sns.barplot(x=values, y=labels, color=color, ax=ax)
        ax.set(xlabel=ylabel, ylabel="")
    else:
        sns.barplot(x=labels, y=values, color=color, ax=ax)
        ax.set(xlabel="", ylabel=ylabel)
        ax.tick_params(axis="x", rotation=45 if len(series) > 7 else 0)
    ax.set_title(title, loc="left", fontweight="bold")
    fig.tight_layout()
    return fig


def line(series, title, ylabel):
    fig, ax = plt.subplots(figsize=(12, 3.5))
    ax.plot(series.index, series.values, color=GREEN)
    ax.set(ylabel=ylabel)
    ax.set_title(title, loc="left", fontweight="bold")
    fig.autofmt_xdate()
    fig.tight_layout()
    return fig
