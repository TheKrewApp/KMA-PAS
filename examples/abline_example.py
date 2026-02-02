"""
Example: Using abline() to add reference lines to plots

This example demonstrates the abline() function which works like R's abline(),
allowing you to add reference lines to plots including regression lines.
"""

import pandas as pd
import numpy as np
from kma_pas import lm
from kma_pas.graphs import setup_plots, plot_scatter, abline, show_plots

# Set random seed for reproducibility
np.random.seed(42)

# ============================================================================
# Example 1: Add Regression Line with abline()
# ============================================================================

print("=" * 70)
print("Example 1: Regression Line with abline()")
print("=" * 70)

# Create sample data
df = pd.DataFrame({
    "height": [160, 165, 170, 175, 180, 155, 172, 168, 178, 162],
    "weight": [55, 60, 65, 70, 75, 50, 68, 63, 73, 58]
})

# Fit the model
model = lm("weight ~ height", data=df)
model.summary()

# Create plot
_, ax = setup_plots()

# Scatter plot
plot_scatter(
    ax=ax,
    values=df["weight"],
    x=df["height"],
    xlabel="Height (cm)",
    ylabel="Weight (kg)",
    title="Height vs Weight with Regression Line",
    color="steelblue",
    alpha=0.6
)

# Add regression line using abline with model
abline(ax, model=model, color="red", linewidth=2, label="Regression Line")
ax.legend()

show_plots()

# ============================================================================
# Example 2: Multiple Reference Lines
# ============================================================================

print("\n" + "=" * 70)
print("Example 2: Multiple Reference Lines")
print("=" * 70)

# Create data
x = np.linspace(0, 10, 50)
y = 2 + 3*x + np.random.normal(0, 3, 50)
df2 = pd.DataFrame({"x": x, "y": y})

# Fit model
model2 = lm("y ~ x", data=df2)

# Create plot
_, ax = setup_plots()

# Scatter plot
plot_scatter(
    ax=ax,
    values=df2["y"],
    x=df2["x"],
    xlabel="X",
    ylabel="Y",
    title="Multiple Reference Lines",
    color="darkblue",
    alpha=0.5
)

# Add regression line
abline(ax, model=model2, color="red", linewidth=2, label="y = {:.2f} + {:.2f}x".format(
    model2.coefficients[0], model2.coefficients[1]))

# Add horizontal line at mean of y
abline(ax, h=np.mean(y), color="green", linestyle="--", label="Mean of Y")

# Add vertical line at mean of x
abline(ax, v=np.mean(x), color="purple", linestyle="--", label="Mean of X")

# Add reference line y=x
abline(ax, a=0, b=1, color="orange", linestyle=":", linewidth=2, label="y = x")

ax.legend()
show_plots()

# ============================================================================
# Example 3: Comparing Models
# ============================================================================

print("\n" + "=" * 70)
print("Example 3: Comparing Different Models")
print("=" * 70)

# Create data with different relationships
x_vals = np.linspace(1, 10, 30)
y_actual = 5 + 2*x_vals + np.random.normal(0, 2, 30)

df3 = pd.DataFrame({"x": x_vals, "y": y_actual})

# Fit the actual model
model_actual = lm("y ~ x", data=df3)

# Create plot
_, ax = setup_plots()

# Scatter plot
plot_scatter(
    ax=ax,
    values=df3["y"],
    x=df3["x"],
    xlabel="X",
    ylabel="Y",
    title="Comparing Fitted vs Hypothetical Models",
    color="black",
    alpha=0.6
)

# Add actual fitted line
abline(ax, model=model_actual, color="red", linewidth=2,
       label=f"Fitted: y = {model_actual.coefficients[0]:.2f} + {model_actual.coefficients[1]:.2f}x")

# Add hypothetical lines
abline(ax, a=3, b=2, color="blue", linestyle="--",
       label="Hypothetical: y = 3 + 2x")
abline(ax, a=5, b=2.5, color="green", linestyle="--",
       label="Hypothetical: y = 5 + 2.5x")

ax.legend()
show_plots()

# ============================================================================
# Example 4: Residual Plot with Reference Line
# ============================================================================

print("\n" + "=" * 70)
print("Example 4: Residual Plot with Reference Line")
print("=" * 70)

# Use previous model
residuals = model_actual.residuals
fitted = model_actual.fitted_values

# Create residual plot
_, ax = setup_plots()

# Scatter plot of residuals
plot_scatter(
    ax=ax,
    values=pd.Series(residuals),
    x=pd.Series(fitted),
    xlabel="Fitted Values",
    ylabel="Residuals",
    title="Residual Plot",
    color="steelblue",
    alpha=0.6
)

# Add horizontal line at 0 (should be no pattern if model is good)
abline(ax, h=0, color="red", linestyle="--", linewidth=2, label="Zero Line")
ax.legend()

show_plots()

# ============================================================================
# Example 5: Using Direct Slope and Intercept
# ============================================================================

print("\n" + "=" * 70)
print("Example 5: Direct Slope and Intercept")
print("=" * 70)

# Create plot without a model
_, ax = setup_plots()

# Create some data
x_data = [1, 2, 3, 4, 5]
y_data = [2.1, 4.2, 5.8, 8.1, 10.3]

plot_scatter(
    ax=ax,
    values=pd.Series(y_data),
    x=pd.Series(x_data),
    xlabel="X",
    ylabel="Y",
    title="Manual Lines with Slope and Intercept",
    color="black"
)

# Add lines with different slopes
abline(ax, a=0, b=2, color="red", label="y = 2x")
abline(ax, a=1, b=2, color="blue", label="y = 1 + 2x")
abline(ax, a=2, b=1.5, color="green", label="y = 2 + 1.5x")

ax.legend()
ax.set_xlim(0, 6)
ax.set_ylim(0, 12)

show_plots()

print("\n" + "=" * 70)
print("All examples completed!")
print("=" * 70)
print("\nKey takeaways:")
print("- abline(ax, model=model) adds regression line from lm() model")
print("- abline(ax, h=value) adds horizontal reference line")
print("- abline(ax, v=value) adds vertical reference line")
print("- abline(ax, a=intercept, b=slope) adds line with given slope/intercept")
print("- Just like R's abline()!")
