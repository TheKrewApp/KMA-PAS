__version__ = "0.2.0"
# Expose key functions to the top level
from .io import load_rdata, save_json, save_csv
from .frequency import freq_abs, freq_rel, freq_cum_abs, freq_cum_rel
from .graphs import (
    plot_bar,
    plot_pie,
    plot_hist,
    plot_line,
    plot_scatter,
    plot_box,
    plot_distribution,
    setup_plots,
    show_plots,
    plot_poly,
)
from .utilities import (
    hist,
    factor,
    poly_data,
)
from .descriptive import (
    min,
    max,
    mean,
    median,
    sd,
    IQR,
    MAD,
    quantile,
    fivenum,
    var,
    summary,
    skew,
    kurt,
    coef_var,
    scale,
    modus,
)
from .table import unique, table, prop_table, cbind, droplevels, pivot, tapply
from .internal import clean_series
