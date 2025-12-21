# External
from unicodedata import category
from numpy import percentile
import pandas as pd

# Internal
from kma_pas.frequency import freq_rel, freq_abs, freq_cum_rel, freq_cum_abs
from kma_pas.graphs import (
    plot_bar,
    plot_frequency_polygon,
    plot_histogram,
    plot_scatter,
    setup_plots,
    show_plots,
    plot_pie,
)
from kma_pas.io import load_rdata
from kma_pas.utilities import droplevels, prop_table, table, unique, cbind, min, max


if __name__ == "__main__":
    # Read RData file
    rdata = load_rdata("data/Cars93.RData")
    # Extract DataFrame
    df = rdata["Cars93"]
    assert isinstance(df, pd.DataFrame)

    typ = df["Type"]
    assert isinstance(typ, pd.Series)
    print(unique(typ))
    ac = table(typ)
    rc = prop_table(typ)

    binded = cbind([("Absolute", ac), ("Relative", rc)])
    print(binded)

    # Plotting
    fig, axes = setup_plots(ncols=3, nrows=2, figsize=(8, 6))

    plot_bar(
        ax=axes[0][0],
        labels=ac.index.tolist(),
        values=ac,
        title="Absolutní četnosti podle typu auta",
        xlabel="Typ auta",
        ylabel="Absolutní četnost",
        colors=["lightgreen", "orange", "skyblue", "cyan", "magenta", "yellow"],
        edgecolor="black",
    )

    plot_pie(
        ax=axes[0][1],
        labels=rc.index.tolist(),
        values=rc,
        title="Podíl typů aut",
        colors=["lightgreen", "orange", "skyblue", "cyan", "magenta", "yellow"],
        edgecolor="black",
    )

    airbag = df["AirBags"]
    assert isinstance(airbag, pd.Series)

    ac2 = freq_abs(airbag)
    kac = freq_cum_abs(airbag)
    rc2 = freq_rel(airbag, percentile=False)
    krc = freq_cum_rel(airbag, percentile=False)

    cbinded2 = cbind(
        [
            ("n.i.", ac2),
            ("N.i.", kac),
            ("f.i.", rc2),
            ("F.i.", krc),
        ]
    )

    print(cbinded2)

    cylinders = df["Cylinders"]
    assert isinstance(cylinders, pd.Series)
    un_cyl = unique(cylinders)
    print(un_cyl)

    plot_histogram(
        ax=axes[1][0],
        data=cylinders,
        bins=len(un_cyl) - 1,  # -1 because NaN is also counted
        title="Histogram počtu válců",
        xlabel="Počet válců",
        ylabel="Frekvence",
    )

    valce2 = droplevels(cylinders, categories=["rotary"])

    val_ac = freq_abs(valce2, dropna=True)
    val_kac = freq_cum_abs(valce2, dropna=True)
    val_rc = freq_rel(valce2, percentile=False, dropna=True)
    val_krc = freq_cum_rel(valce2, percentile=False, dropna=True)

    val_cbinded = cbind(
        [
            ("n.i.", val_ac),
            ("N.i.", val_kac),
            ("f.i.", val_rc),
            ("F.i.", val_krc),
        ]
    )
    print(val_cbinded)

    v_min = int(min(valce2))
    v_max = int(max(valce2))
    bins = list(range(v_min, v_max + 1))

    freq_pol = pd.Series(0, index=bins)
    for k in val_ac.index:
        freq_pol[int(k)] = val_ac[k]

    plot_frequency_polygon(
        ax=axes[1][1],
        labels=freq_pol.index.tolist(),
        values=freq_pol,
        title="Frekvenční polygon",
        xlabel="Počet válců",
        ylabel="Absolutní četnost",
        color="red",
    )

    mot = df["EngineSize"]
    assert isinstance(mot, pd.Series)

    plot_histogram(
        ax=axes[0][2],
        data=mot,
        bins=len(unique(mot)),
        title="Histogram velikosti motoru",
        xlabel="Velikost motoru (litry)",
        ylabel="Frekvence",
    )

    show_plots()
