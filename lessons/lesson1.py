# External
import pandas as pd

# Internal
from kma_pas.frequency import freq_rel, freq_abs, freq_cum_rel, freq_cum_abs
from kma_pas.graphs import (
    plot_bar,
    plot_histogram,
    plot_scatter,
    setup_plots,
    show_plots,
)
from kma_pas.io import load_rdata
from kma_pas.table import prop_table


if __name__ == "__main__":
    # Read RData file
    rdata = load_rdata("data/Kojeni.RData")
    # Extract DataFrame
    df = rdata["Kojeni"]
    assert isinstance(df, pd.DataFrame)

    # Work with 'Hoch' column
    hoch = df["Hoch"]
    assert isinstance(hoch, pd.Series)

    # Absolute and relative frequencies
    print(freq_abs(hoch))
    print(freq_rel(hoch))

    # Create categorized variable
    df["Category"] = (
        df["Hoch"].astype(str)
        + " z "
        + df["Porodnice"].astype(str).replace({"okresní": "venkova"})
    )

    # Get categorized variable
    categorized = df["Category"]
    assert isinstance(categorized, pd.Series)

    # Calculate absolute frequencies of categorized variable
    abs_freq = freq_abs(categorized)
    print(abs_freq)

    # Plotting tests 4 plots in 2x2 grid
    fig, axes = setup_plots(ncols=2, nrows=2, figsize=(15, 15))

    # Bar plot of absolute frequencies
    plot_bar(
        ax=axes[0][0],
        labels=list(abs_freq.keys()),
        values=abs_freq.tolist(),
        title="Absolutní četnosti podle kategorie",
        xlabel="Kategorie",
        ylabel="Absolutní četnost",
        colors=["skyblue", "red", "green", "yellow"],
        edgecolor="black",
    )

    # Histogram of newborn weights
    plot_histogram(
        ax=axes[0][1],
        data=df["hmotnost"].tolist(),
        bins=15,
        title="Histogram hmotnosti novorozenců",
        xlabel="Hmotnost (g)",
        ylabel="Frekvence",
        color="lightgreen",
        edgecolor="black",
    )

    # Scatter plot of mother's age vs newborn weight
    plot_scatter(
        ax=axes[1][1],
        x=df["vekM"].tolist(),
        y=df["hmotnost"].tolist(),
        title="Věk matky vs. hmotnost novorozence",
        xlabel="Věk matky (roky)",
        ylabel="Hmotnost (g)",
        color="purple",
    )

    # Scatter plot of father's age vs newborn weight
    plot_scatter(
        ax=axes[1][0],
        x=df["vekO"].tolist(),
        y=df["hmotnost"].tolist(),
        title="Věk otce vs. hmotnost novorozence",
        xlabel="Věk otce (roky)",
        ylabel="Hmotnost (g)",
        color="purple",
    )

    show_plots()

    vzdelani = df["Vzdelani"]
    assert isinstance(vzdelani, pd.Series)

    # Frequency calculations for 'Vzdelani' column
    abs_freq_vzdelani = freq_abs(vzdelani)
    rel_freq_vzdelani = freq_rel(vzdelani, percentile=False)
    cum_freq_vzdelani = freq_cum_rel(vzdelani, percentile=False)
    cum_freq_vzdelani_abs = freq_cum_abs(vzdelani)

    # Print frequency results
    print("AC : ", abs_freq_vzdelani)
    print("KAC: ", cum_freq_vzdelani_abs)
    print("RC : ", rel_freq_vzdelani)
    print("KRC: ", cum_freq_vzdelani)
