__version__ = "0.2.0"
# Expose key functions to the top level
from .io import load_rdata, save_json, save_csv
from .frequency import freq_abs, freq_rel, freq_cum_abs, freq_cum_rel
from .graphs import (
    plot_bar,
    plot_pie,
    plot_histogram,
    plot_line,
    plot_scatter,
    plot_box,
    plot_distribution,
    setup_plots,
    show_plots,
)
from .utilities import unique, table, prop_table, cbind, droplevels, min, max
