__version__ = "1.0.0"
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
    nrow,
    sample,
    ifelse,
    seq,
)
from .distributions import (
    dnorm,
    pnorm,
    qnorm,
    rnorm,
    dunif,
    punif,
    runif,
)
from .math import (
    log,
    log10,
    log2,
    sqrt,
    pow,
    exp,
    abs,
    round,
    floor,
    ceil,
    reciprocal,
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
    cov,
    cor,
)
from .table import (
    unique,
    table,
    prop_table,
    addmargins,
    cbind,
    droplevels,
    pivot,
    tapply,
)
from .internal import clean_series
