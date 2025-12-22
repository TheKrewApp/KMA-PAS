# External
import pandas as pd

# Internal
from kma_pas.frequency import freq_rel, freq_abs, freq_cum_rel, freq_cum_abs
from kma_pas.graphs import (
    plot_bar,
    plot_box,
    plot_box_grouped,
    plot_frequency_polygon,
    plot_histogram,
    setup_plots,
    show_plots,
    plot_pie,
)
from kma_pas.io import load_rdata
from kma_pas.utilities import (
    IQR,
    MAD,
    coef_var,
    fivenum,
    histogram,
    kurt,
    mean,
    min,
    max,
    quantile,
    scale,
    sd,
    skew,
    summary,
    var,
)
from kma_pas.table import droplevels, prop_table, table, unique, cbind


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

    hp = df["Horsepower"]
    assert isinstance(hp, pd.Series)

    fig2, axes2 = setup_plots()

    plot_histogram(
        ax=axes2[0][0],
        data=hp,
        title="Histogram výkonu motoru",
        xlabel="Výkon motoru (HP)",
        ylabel="Frekvence",
    )

    plot_histogram(
        ax=axes2[0][1],
        data=hp,
        bins=13,
        title="Histogram výkonu motoru",
        xlabel="Výkon motoru (HP)",
        ylabel="Frekvence",
    )

    counts, bin_edges = histogram(hp)
    print("Bin edges:", bin_edges)
    print("Counts:", counts)

    print("Cumulative counts:", counts.cumsum())

    created_bins = []
    for i in range(len(bin_edges) - 1):
        created_bins.append(f"({bin_edges[i]}, {bin_edges[i+1]}]")

    # Frequency calculations from .frequency module cannot be used here
    ac = pd.Series(counts, index=created_bins)
    kac = ac.cumsum()
    rc = ac / ac.sum()
    krc = rc.cumsum()

    print("Created bins: \n", created_bins)
    print("Absolute counts: \n", ac)
    print("Cumulative absolute counts: \n", kac)
    print("Relative counts: \n ", rc)
    print("Cumulative relative counts: \n", krc)

    binded_hp = cbind(
        [
            ("n.i.", ac),
            ("N.i.", kac),
            ("f.i.", rc),
            ("F.i.", krc),
        ]
    )

    print(binded_hp)

    plot_box(
        ax=axes2[0][2],
        data=hp,
        title="Boxplot výkonu motoru",
        ylabel="Výkon motoru (HP)",
    )

    plot_box(
        ax=axes2[1][0],
        data=hp,
        title="Boxplot velikosti motoru",
        ylabel="Velikost motoru (litry)",
        range=3,
    )

    print(min(hp))
    print(max(hp))
    print(quantile(hp, 0.25))
    print(quantile(hp, 0.75))
    print(fivenum(hp))
    print(summary(hp))

    print("===============================================")

    l = df["Length"]
    orig = df["Origin"]
    assert isinstance(l, pd.Series)
    assert isinstance(orig, pd.Series)

    plot_box_grouped(
        ax=axes2[1][1],
        data=l,
        groups=orig,
        title="Boxplot délky auta",
        ylabel="Délka auta (palce)",
    )

    print(f"Var: {var(l)}")
    print(f"Std: {sd(l)}")
    print(f"IQR: {IQR(l)}")
    print(f"MAD: {MAD(l)}")
    print(f"CoefVar: {coef_var(l)}")
    scaled, center, scale_val = scale(l)
    print(f"Scaled length: \n{scaled}")
    print(f"Center value: {center}")
    print(f"Scale value: {scale_val}")

    sk = skew(l)
    ku = kurt(l)
    print(f"Skew: {sk}")
    print(f"Kurt: {ku}")

    # =======================================================
    # Reaction tests
    delkaP10 = l.copy() + 10
    delkaT10 = l.copy() * 10
    delkaO = l.copy()

    delka = pd.Series({"Mean": mean(l), "SD": sd(l), "Skew": skew(l), "Kurt": kurt(l)})
    delkaP = pd.Series(
        {
            "Mean": mean(delkaP10),
            "SD": sd(delkaP10),
            "Skew": skew(delkaP10),
            "Kurt": kurt(delkaP10),
        }
    )

    delkaT = pd.Series(
        {
            "Mean": mean(delkaT10),
            "SD": sd(delkaT10),
            "Skew": skew(delkaT10),
            "Kurt": kurt(delkaT10),
        }
    )

    cbinded_reaction = cbind(
        [
            ("Original", delka),
            ("Plus 10", delkaP),
            ("Times 10", delkaT),
        ]
    )

    print(cbinded_reaction)

    # =======================================================

    fig3, axes3 = setup_plots(ncols=3, nrows=1, figsize=(20, 10))

    bins = 8

    plot_histogram(
        ax=axes3[0],
        data=delkaO,
        bins=bins,
        title="Histogram délky auta",
        xlabel="Délka auta (palce)",
        ylabel="Frekvence",
        color="lightblue",
        edgecolor="black",
    )

    plot_histogram(
        ax=axes3[1],
        data=delkaP10,
        bins=bins,
        title="Histogram délky auta + 10",
        xlabel="Délka auta + 10",
        ylabel="Frekvence",
        color="lightblue",
        edgecolor="black",
    )

    plot_histogram(
        ax=axes3[2],
        data=delkaT10,
        bins=bins,
        title="Histogram délky auta * 10",
        xlabel="Délka auta * 10",
        ylabel="Frekvence",
        color="lightblue",
        edgecolor="black",
    )

    show_plots()  # <- Render all plots
