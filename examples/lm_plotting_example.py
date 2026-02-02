"""
Example: How to plot linear regression results with kma_pas

This example shows different ways to visualize linear regression models
using the kma_pas.graphs module.
"""

import pandas as pd
import numpy as np
from kma_pas import lm
from kma_pas.graphs import setup_plots, show_plots

# Set random seed for reproducibility
np.random.seed(42)

# ============================================================================
# Example 1: Simple Linear Regression with Fitted Line
# ============================================================================

print("=" * 70)
print("Example 1: Simple Linear Regression - Fitted Line")
print("=" * 70)

# Create sample data
df = pd.DataFrame({
    "height": [160, 165, 170, 175, 180, 155, 172, 168, 178, 162],
    "weight": [55, 60, 65, 70, 75, 50, 68, 63, 73, 58]
})

# Fit the model
model = lm("weight ~ height", data=df)
model.summary()

# Create plots
_, axes = setup_plots(nrows=2, ncols=2, figsize=(12, 10))

# Plot 1: Fitted line with confidence interval
model.plot(axes[0, 0], plot_type="fit", show_interval=True,
           interval_type="confidence", level=0.95)

# Plot 2: Fitted line with prediction interval
model.plot(axes[0, 1], plot_type="fit", show_interval=True,
           interval_type="prediction", level=0.95)

# Plot 3: Residuals vs Fitted
model.plot(axes[1, 0], plot_type="residuals")

# Plot 4: Q-Q plot
model.plot(axes[1, 1], plot_type="qq")

show_plots()

# ============================================================================
# Example 2: Multiple Regression - Diagnostic Plots Only
# ============================================================================

print("\n" + "=" * 70)
print("Example 2: Multiple Regression - Diagnostic Plots")
print("=" * 70)

# Create data with two predictors
df2 = pd.DataFrame({
    "price": [100, 150, 200, 250, 300, 120, 180, 220, 280, 160],
    "size": [50, 75, 100, 125, 150, 60, 90, 110, 140, 80],
    "age": [10, 8, 5, 3, 1, 9, 7, 6, 2, 8]
})

# Fit multiple regression model
model2 = lm("price ~ size + age", data=df2)
model2.summary()

# Create diagnostic plots (can't use "fit" for multiple regression)
_, axes2 = setup_plots(nrows=2, ncols=2, figsize=(12, 10))

# Plot 1: Residuals vs Fitted
model2.plot(axes2[0, 0], plot_type="residuals")

# Plot 2: Q-Q plot
model2.plot(axes2[0, 1], plot_type="qq")

# Plot 3: Scale-Location
model2.plot(axes2[1, 0], plot_type="scale-location")

# Plot 4: Another residuals plot with custom colors
model2.plot(axes2[1, 1], plot_type="residuals", color="darkgreen", alpha=0.7)

show_plots()

# ============================================================================
# Example 3: Manual Plotting with graphs.py functions
# ============================================================================

print("\n" + "=" * 70)
print("Example 3: Manual Plotting")
print("=" * 70)

from kma_pas.graphs import plot_scatter, plot_line

# Fit a simple model
model3 = lm(x=df["height"], y=df["weight"])

# Manual plotting
_, ax = setup_plots()

# Plot scatter of original data
plot_scatter(
    ax=ax,
    values=df["weight"],
    x=df["height"],
    xlabel="Height (cm)",
    ylabel="Weight (kg)",
    title="Height vs Weight - Manual Plot",
    color="steelblue",
    alpha=0.6
)

# Plot fitted line
x_sorted = np.sort(df["height"].values)
y_fitted = model3.coefficients[0] + model3.coefficients[1] * x_sorted

plot_line(
    ax=ax,
    values=pd.Series(y_fitted),
    x=pd.Series(x_sorted),
    color="red",
    linestyle="-"
)

# Add prediction intervals manually
predictions = model3.predict(pd.Series(x_sorted), interval="prediction", level=0.95)
ax.fill_between(
    x_sorted,
    predictions["lwr"],
    predictions["upr"],
    alpha=0.2,
    color="red",
    label="95% Prediction Interval"
)
ax.legend()

show_plots()

print("\n" + "=" * 70)
print("Examples completed!")
print("=" * 70)
