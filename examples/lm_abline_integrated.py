"""
Example: Using abline parameters in model.plot()

This example shows how to use the built-in abline parameters
when creating diagnostic plots with the lm model.
"""

import pandas as pd
import numpy as np
from kma_pas import lm
from kma_pas.graphs import setup_plots, show_plots

# Set random seed
np.random.seed(42)

# ============================================================================
# Example 1: Add Reference Lines to Residual Plot
# ============================================================================

print("=" * 70)
print("Example 1: Residual Plot with Reference Lines")
print("=" * 70)

# Create data
df = pd.DataFrame({
    "height": [160, 165, 170, 175, 180, 155, 172, 168, 178, 162],
    "weight": [55, 60, 65, 70, 75, 50, 68, 63, 73, 58]
})

# Fit model
model = lm("weight ~ height", data=df)

# Create residual plot with horizontal line at 0
_, ax = setup_plots()
model.plot(ax, plot_type="residuals", abline_h=0,
           abline_color="green", abline_label="Zero Line")

show_plots()

# ============================================================================
# Example 2: Compare Two Models on Same Plot
# ============================================================================

print("\n" + "=" * 70)
print("Example 2: Comparing Two Models")
print("=" * 70)

# Create two datasets
df1 = pd.DataFrame({
    "x": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "y": [2, 4, 5, 4, 5, 7, 8, 9, 10, 11]
})

df2 = pd.DataFrame({
    "x": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "y": [1, 3, 4, 5, 6, 6, 7, 8, 9, 10]
})

# Fit both models
model1 = lm("y ~ x", data=df1)
model2 = lm("y ~ x", data=df2)

print(f"Model 1: y = {model1.coefficients[0]:.2f} + {model1.coefficients[1]:.2f}x")
print(f"Model 2: y = {model2.coefficients[0]:.2f} + {model2.coefficients[1]:.2f}x")

# Plot model 1 with model 2 as reference
_, ax = setup_plots()
model1.plot(ax, plot_type="fit", show_interval=False,
            abline_model=model2, abline_color="green",
            abline_label="Model 2", abline_linewidth=2)

show_plots()

# ============================================================================
# Example 3: Add Custom Reference Line with Slope/Intercept
# ============================================================================

print("\n" + "=" * 70)
print("Example 3: Custom Reference Line")
print("=" * 70)

# Create data
x = np.linspace(0, 10, 30)
y = 2 + 3*x + np.random.normal(0, 3, 30)
df3 = pd.DataFrame({"x": x, "y": y})

# Fit model
model3 = lm("y ~ x", data=df3)

print(f"Fitted: y = {model3.coefficients[0]:.2f} + {model3.coefficients[1]:.2f}x")
print(f"True relationship: y = 2 + 3x")

# Plot with true relationship as reference
_, ax = setup_plots()
model3.plot(ax, plot_type="fit", show_interval=True,
            abline_a=2, abline_b=3,  # True parameters
            abline_color="orange", abline_label="True: y = 2 + 3x",
            abline_linewidth=2)

show_plots()

# ============================================================================
# Example 4: Multiple Diagnostic Plots with References
# ============================================================================

print("\n" + "=" * 70)
print("Example 4: Diagnostic Plots with Reference Lines")
print("=" * 70)

# Create data with some structure
np.random.seed(123)
x = np.arange(1, 51)
y = 5 + 2*x + np.random.normal(0, 5, 50)
df4 = pd.DataFrame({"x": x, "y": y})

# Fit model
model4 = lm("y ~ x", data=df4)

# Create 2x2 grid of diagnostic plots
_, axes = setup_plots(nrows=2, ncols=2, figsize=(12, 10))

# Plot 1: Fitted line with vertical reference at x=25
model4.plot(axes[0, 0], plot_type="fit", show_interval=True,
            abline_v=25, abline_color="purple", abline_label="x = 25")

# Plot 2: Residuals with horizontal line at 0
model4.plot(axes[0, 1], plot_type="residuals",
            abline_h=0, abline_color="green", abline_label="Zero")

# Plot 3: Q-Q plot (no reference line needed)
model4.plot(axes[1, 0], plot_type="qq")

# Plot 4: Scale-Location with horizontal reference
model4.plot(axes[1, 1], plot_type="scale-location",
            abline_h=1, abline_color="orange", abline_label="Reference")

show_plots()

# ============================================================================
# Example 5: Residual Plot with Mean Reference
# ============================================================================

print("\n" + "=" * 70)
print("Example 5: Residuals with Mean Line")
print("=" * 70)

# Fit model
model5 = lm("weight ~ height", data=df)

# Calculate mean of fitted values
mean_fitted = np.mean(model5.fitted_values)

# Plot residuals with vertical line at mean fitted value
_, ax = setup_plots()
model5.plot(ax, plot_type="residuals",
            abline_v=mean_fitted,
            abline_color="blue",
            abline_label=f"Mean Fitted = {mean_fitted:.1f}",
            abline_linestyle=":")

show_plots()

print("\n" + "=" * 70)
print("All examples completed!")
print("=" * 70)
print("\nKey features:")
print("- abline_h: horizontal reference line")
print("- abline_v: vertical reference line")
print("- abline_a, abline_b: line with slope and intercept")
print("- abline_model: compare with another model")
print("- Customize with abline_color, abline_linestyle, etc.")
