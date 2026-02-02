"""
Linear regression functions (like R's lm).

Functions for fitting linear models:
- lm: Fit linear regression models
"""

from typing import Union, Optional, Literal
import pandas as pd
import numpy as np
from scipy import stats

from kma_pas.internal import clean_series


class LinearModel:
    """Linear regression model result (like R's lm object).

    This class stores the results of a linear regression and provides
    methods for accessing coefficients, fitted values, residuals, and
    statistical summaries.

    Attributes:
        coefficients: Regression coefficients (intercept and slopes)
        residuals: Residuals (observed - fitted)
        fitted_values: Fitted values (predictions)
        call: The formula/call used to fit the model
        terms: Names of the predictor variables
        df_residual: Residual degrees of freedom
        rank: Rank of the model matrix

    Methods:
        summary(): Print detailed model summary
        predict(newdata): Make predictions on new data
        confint(level): Confidence intervals for coefficients
    """

    def __init__(
        self,
        coefficients: np.ndarray,
        residuals: np.ndarray,
        fitted_values: np.ndarray,
        X: np.ndarray,
        y: np.ndarray,
        formula: Optional[str] = None,
        response_name: str = "y",
        predictor_names: list = None,
    ):
        """Initialize LinearModel object."""
        self.coefficients = coefficients
        self.residuals = residuals
        self.fitted_values = fitted_values
        self._X = X
        self._y = y
        self.call = formula
        self.response_name = response_name

        # Create coefficient names
        if predictor_names is None:
            if X.shape[1] == 2:
                self.terms = ["(Intercept)", "x"]
            else:
                self.terms = ["(Intercept)"] + [f"x{i}" for i in range(1, X.shape[1])]
        else:
            self.terms = ["(Intercept)"] + predictor_names

        # Model statistics
        self.df_residual = len(y) - X.shape[1]
        self.rank = X.shape[1]
        self.df_model = X.shape[1] - 1  # Excluding intercept

        # Calculate R-squared
        self.r_squared = self._calculate_r_squared()
        self.adj_r_squared = self._calculate_adj_r_squared()

        # Calculate residual standard error
        self.residual_std_error = np.sqrt(np.sum(residuals**2) / self.df_residual)

        # Calculate coefficient statistics
        self._calculate_coefficient_stats()

    def _calculate_r_squared(self) -> float:
        """Calculate R-squared (coefficient of determination)."""
        ss_res = np.sum(self.residuals**2)
        ss_tot = np.sum((self._y - np.mean(self._y))**2)
        return 1 - (ss_res / ss_tot)

    def _calculate_adj_r_squared(self) -> float:
        """Calculate adjusted R-squared."""
        n = len(self._y)
        p = self._X.shape[1] - 1  # Excluding intercept
        return 1 - (1 - self.r_squared) * (n - 1) / (n - p - 1)

    def _calculate_coefficient_stats(self):
        """Calculate standard errors, t-values, and p-values for coefficients."""
        # Calculate variance-covariance matrix
        X_transpose_X_inv = np.linalg.inv(self._X.T @ self._X)
        var_coef = self.residual_std_error**2 * X_transpose_X_inv

        # Standard errors
        self.std_errors = np.sqrt(np.diag(var_coef))

        # t-statistics
        self.t_values = self.coefficients / self.std_errors

        # p-values (two-tailed)
        self.p_values = 2 * (1 - stats.t.cdf(np.abs(self.t_values), self.df_residual))

        # F-statistic
        if self.df_model > 0:
            ms_model = (np.sum((self.fitted_values - np.mean(self._y))**2)) / self.df_model
            ms_residual = np.sum(self.residuals**2) / self.df_residual
            self.f_statistic = ms_model / ms_residual
            self.f_pvalue = 1 - stats.f.cdf(self.f_statistic, self.df_model, self.df_residual)
        else:
            self.f_statistic = None
            self.f_pvalue = None

    def summary(self):
        """Print detailed model summary (like R's summary.lm())."""
        print("\nCall:")
        if self.call:
            print(f"lm(formula = {self.call})")
        else:
            print("lm(y ~ x)")

        print("\nResiduals:")
        residual_summary = {
            "Min": np.min(self.residuals),
            "1Q": np.percentile(self.residuals, 25),
            "Median": np.median(self.residuals),
            "3Q": np.percentile(self.residuals, 75),
            "Max": np.max(self.residuals)
        }
        print("    " + "      ".join([f"{k:>8s}" for k in residual_summary.keys()]))
        print("    " + "  ".join([f"{v:10.4f}" for v in residual_summary.values()]))

        print("\nCoefficients:")
        print(f"{'':>15s} {'Estimate':>12s} {'Std. Error':>12s} {'t value':>10s} {'Pr(>|t|)':>12s}")
        for i, term in enumerate(self.terms):
            sig = ""
            if self.p_values[i] < 0.001:
                sig = "***"
            elif self.p_values[i] < 0.01:
                sig = "**"
            elif self.p_values[i] < 0.05:
                sig = "*"
            elif self.p_values[i] < 0.1:
                sig = "."

            print(f"{term:>15s} {self.coefficients[i]:12.6f} {self.std_errors[i]:12.6f} "
                  f"{self.t_values[i]:10.3f} {self.p_values[i]:12.6e} {sig}")

        print("---")
        print("Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1")

        print(f"\nResidual standard error: {self.residual_std_error:.4f} on {self.df_residual} degrees of freedom")
        print(f"Multiple R-squared:  {self.r_squared:.4f},\tAdjusted R-squared:  {self.adj_r_squared:.4f}")

        if self.f_statistic is not None:
            print(f"F-statistic: {self.f_statistic:.4f} on {self.df_model} and {self.df_residual} DF,  p-value: {self.f_pvalue:.4e}")

        print()

        return self

    def predict(
        self,
        newdata: Optional[Union[pd.DataFrame, pd.Series, np.ndarray]] = None,
        interval: Optional[Literal["none", "confidence", "prediction"]] = "none",
        level: float = 0.95
    ) -> Union[np.ndarray, pd.DataFrame]:
        """Make predictions using the fitted model.

        Args:
            newdata: New data for prediction. If None, uses original data.
            interval: Type of interval ("none", "confidence", "prediction")
            level: Confidence level for intervals (default: 0.95)

        Returns:
            If interval="none": array of predictions
            Otherwise: DataFrame with fit, lwr, upr columns
        """
        if newdata is None:
            X_new = self._X
        else:
            # Convert to appropriate format
            if isinstance(newdata, pd.Series):
                X_new = np.column_stack([np.ones(len(newdata)), newdata.values])
            elif isinstance(newdata, pd.DataFrame):
                # Assume first column(s) are predictors
                X_new = np.column_stack([np.ones(len(newdata)), newdata.values])
            elif isinstance(newdata, np.ndarray):
                if newdata.ndim == 1:
                    X_new = np.column_stack([np.ones(len(newdata)), newdata])
                else:
                    X_new = np.column_stack([np.ones(newdata.shape[0]), newdata])
            else:
                raise ValueError("newdata must be Series, DataFrame, or ndarray")

        # Make predictions
        predictions = X_new @ self.coefficients

        if interval == "none":
            return predictions

        # Calculate intervals
        alpha = 1 - level
        t_crit = stats.t.ppf(1 - alpha/2, self.df_residual)

        # Calculate standard errors of predictions
        X_transpose_X_inv = np.linalg.inv(self._X.T @ self._X)

        if interval == "confidence":
            # Confidence interval for mean response
            var_fit = np.array([
                self.residual_std_error**2 * (X_new[i:i+1] @ X_transpose_X_inv @ X_new[i:i+1].T)[0, 0]
                for i in range(len(X_new))
            ])
            se_fit = np.sqrt(var_fit)
        else:  # prediction interval
            # Prediction interval for individual response
            var_pred = np.array([
                self.residual_std_error**2 * (1 + (X_new[i:i+1] @ X_transpose_X_inv @ X_new[i:i+1].T)[0, 0])
                for i in range(len(X_new))
            ])
            se_fit = np.sqrt(var_pred)

        lwr = predictions - t_crit * se_fit
        upr = predictions + t_crit * se_fit

        return pd.DataFrame({
            "fit": predictions,
            "lwr": lwr,
            "upr": upr
        })

    def confint(self, level: float = 0.95) -> pd.DataFrame:
        """Calculate confidence intervals for model coefficients.

        Args:
            level: Confidence level (default: 0.95)

        Returns:
            DataFrame with lower and upper bounds for each coefficient
        """
        alpha = 1 - level
        t_crit = stats.t.ppf(1 - alpha/2, self.df_residual)

        lwr = self.coefficients - t_crit * self.std_errors
        upr = self.coefficients + t_crit * self.std_errors

        return pd.DataFrame({
            f"{level*100:.1f} %": lwr,
            f"{level*100:.1f} % ": upr  # Extra space for unique column name
        }, index=self.terms).rename(columns={f"{level*100:.1f} % ": f"{level*100:.1f} %  "})

    def plot(
        self,
        ax=None,
        plot_type: Literal["fit", "residuals", "qq", "scale-location"] = "fit",
        show_interval: bool = True,
        interval_type: Literal["confidence", "prediction"] = "confidence",
        level: float = 0.95,
        abline_h: Optional[float] = None,
        abline_v: Optional[float] = None,
        abline_a: Optional[float] = None,
        abline_b: Optional[float] = None,
        abline_model = None,
        abline_color: str = "blue",
        abline_linestyle: str = "--",
        abline_linewidth: float = 1.5,
        abline_alpha: float = 0.7,
        abline_label: Optional[str] = None,
        **kwargs
    ):
        """Create diagnostic plots for the linear model.

        This method works with kma_pas.graphs module to create standard regression plots.

        Args:
            ax: Matplotlib axes object. If None, uses setup_plots() from kma_pas.graphs
            plot_type: Type of plot to create:
                - "fit": Fitted line with data points (only for simple regression)
                - "residuals": Residuals vs fitted values
                - "qq": Q-Q plot of residuals
                - "scale-location": Scale-location plot (sqrt(|residuals|) vs fitted)
            show_interval: Whether to show confidence/prediction intervals (only for "fit" plot)
            interval_type: Type of interval ("confidence" or "prediction")
            level: Confidence level for intervals (default: 0.95)
            abline_h: Add horizontal reference line at this y-value
            abline_v: Add vertical reference line at this x-value
            abline_a: Intercept for reference line (use with abline_b)
            abline_b: Slope for reference line (use with abline_a)
            abline_model: Another LinearModel to add as reference line
            abline_color: Color of the reference line (default: "blue")
            abline_linestyle: Line style for reference line (default: "--")
            abline_linewidth: Line width for reference line (default: 1.5)
            abline_alpha: Transparency of reference line (default: 0.7)
            abline_label: Label for reference line (for legend)
            **kwargs: Additional arguments passed to plotting functions

        Returns:
            The axes object with the plot

        Example:
            ```python
            model = lm("weight ~ height", data=df)

            # Using kma_pas.graphs
            from kma_pas.graphs import setup_plots
            _, ax = setup_plots()

            # Add horizontal reference line at mean
            model.plot(ax, plot_type="residuals", abline_h=0)

            # Add vertical line at specific x value
            model.plot(ax, plot_type="fit", abline_v=170)

            # Compare with another model
            model2 = lm("weight ~ height", data=df2)
            model.plot(ax, plot_type="fit", abline_model=model2,
                      abline_color="green", abline_label="Model 2")
            ```

        Note:
            - "fit" plot only works for simple linear regression (one predictor)
            - For multiple regression, use "residuals" or "qq" plots
            - Only one abline type can be specified at a time
        """
        try:
            from kma_pas.graphs import plot_scatter, plot_line, plot_qq
        except ImportError:
            raise ImportError("kma_pas.graphs module required for plotting")

        import matplotlib.pyplot as plt

        if ax is None:
            from kma_pas.graphs import setup_plots
            _, ax = setup_plots()

        if plot_type == "fit":
            # Only works for simple linear regression
            if self._X.shape[1] != 2:
                raise ValueError(
                    "Fitted line plot only available for simple linear regression (one predictor). "
                    "Use plot_type='residuals' or 'qq' for multiple regression."
                )

            # Extract x and y
            x_vals = self._X[:, 1]  # Second column (first is intercept)
            y_vals = self._y

            # Sort for smooth line
            sort_idx = np.argsort(x_vals)
            x_sorted = x_vals[sort_idx]
            fitted_sorted = self.fitted_values[sort_idx]

            # Get predictor name
            predictor_name = self.terms[1] if len(self.terms) > 1 else "x"

            # Plot scatter points
            plot_scatter(
                ax=ax,
                values=pd.Series(y_vals, name=self.response_name),
                x=pd.Series(x_vals, name=predictor_name),
                xlabel=predictor_name,
                ylabel=self.response_name,
                title=f"Linear Regression: {self.response_name} ~ {predictor_name}",
                color=kwargs.get("color", "steelblue"),
                alpha=kwargs.get("alpha", 0.6)
            )

            # Plot fitted line
            plot_line(
                ax=ax,
                values=pd.Series(fitted_sorted),
                x=pd.Series(x_sorted),
                color=kwargs.get("line_color", "red"),
                linestyle=kwargs.get("linestyle", "-")
            )

            # Add confidence/prediction intervals if requested
            if show_interval:
                intervals = self.predict(
                    pd.Series(x_sorted),
                    interval=interval_type,
                    level=level
                )
                ax.fill_between(
                    x_sorted,
                    intervals["lwr"],
                    intervals["upr"],
                    alpha=kwargs.get("interval_alpha", 0.2),
                    color=kwargs.get("interval_color", "red"),
                    label=f"{level*100:.0f}% {interval_type} interval"
                )
                ax.legend()

        elif plot_type == "residuals":
            # Residuals vs Fitted values
            plot_scatter(
                ax=ax,
                values=pd.Series(self.residuals, name="Residuals"),
                x=pd.Series(self.fitted_values, name="Fitted values"),
                xlabel="Fitted values",
                ylabel="Residuals",
                title="Residuals vs Fitted",
                color=kwargs.get("color", "steelblue"),
                alpha=kwargs.get("alpha", 0.6)
            )
            # Add horizontal line at 0
            ax.axhline(y=0, color='red', linestyle='--', linewidth=1, alpha=0.7)

        elif plot_type == "qq":
            # Q-Q plot of residuals
            plot_qq(
                ax=ax,
                values=pd.Series(self.residuals, name="Residuals"),
                title="Normal Q-Q Plot"
            )

        elif plot_type == "scale-location":
            # Scale-Location plot
            sqrt_std_resid = np.sqrt(np.abs(self.residuals / self.residual_std_error))
            plot_scatter(
                ax=ax,
                values=pd.Series(sqrt_std_resid, name="√|Standardized residuals|"),
                x=pd.Series(self.fitted_values, name="Fitted values"),
                xlabel="Fitted values",
                ylabel="√|Standardized residuals|",
                title="Scale-Location",
                color=kwargs.get("color", "steelblue"),
                alpha=kwargs.get("alpha", 0.6)
            )

        else:
            raise ValueError(f"Unknown plot_type: {plot_type}")

        # Add abline if requested
        if any([abline_h is not None, abline_v is not None,
                (abline_a is not None and abline_b is not None),
                abline_model is not None]):
            try:
                from kma_pas.graphs import abline

                # Determine which abline to add
                if abline_h is not None:
                    abline(ax, h=abline_h, color=abline_color, linestyle=abline_linestyle,
                          linewidth=abline_linewidth, alpha=abline_alpha, label=abline_label)
                elif abline_v is not None:
                    abline(ax, v=abline_v, color=abline_color, linestyle=abline_linestyle,
                          linewidth=abline_linewidth, alpha=abline_alpha, label=abline_label)
                elif abline_a is not None and abline_b is not None:
                    abline(ax, a=abline_a, b=abline_b, color=abline_color,
                          linestyle=abline_linestyle, linewidth=abline_linewidth,
                          alpha=abline_alpha, label=abline_label)
                elif abline_model is not None:
                    abline(ax, model=abline_model, color=abline_color,
                          linestyle=abline_linestyle, linewidth=abline_linewidth,
                          alpha=abline_alpha, label=abline_label)

                # Add legend if label was provided
                if abline_label is not None:
                    ax.legend()

            except ImportError:
                import warnings
                warnings.warn("abline function not available. Install kma_pas.graphs module.")

        return ax

    def __repr__(self):
        """String representation of the model."""
        return f"LinearModel(coefficients={dict(zip(self.terms, self.coefficients))})"


def lm(
    formula: Optional[str] = None,
    data: Optional[pd.DataFrame] = None,
    x: Optional[Union[pd.Series, np.ndarray]] = None,
    y: Optional[Union[pd.Series, np.ndarray]] = None,
) -> LinearModel:
    """Fit a linear regression model (like R's lm()).

    Fits a linear model using ordinary least squares (OLS).
    Supports both formula interface (like R) and direct x, y specification.

    Args:
        formula (str, optional): Model formula in the form "y ~ x" or "y ~ x1 + x2 + ..."
        data (pd.DataFrame, optional): DataFrame containing the variables in formula
        x (pd.Series or np.ndarray, optional): Predictor variable(s) for direct specification
        y (pd.Series or np.ndarray, optional): Response variable for direct specification

    Returns:
        LinearModel: Fitted linear model object with methods:
            - summary(): Print detailed model summary
            - predict(newdata): Make predictions
            - confint(level): Confidence intervals for coefficients

    Examples:
        Using formula interface (R-style):
        ```python
        import pandas as pd
        df = pd.DataFrame({"height": [165, 170, 175], "weight": [60, 70, 80]})
        model = lm("weight ~ height", data=df)
        model.summary()
        ```

        Using direct x, y specification:
        ```python
        model = lm(x=df["height"], y=df["weight"])
        model.summary()
        ```

        Multiple predictors:
        ```python
        model = lm("y ~ x1 + x2", data=df)
        predictions = model.predict(newdata)
        ci = model.confint(level=0.95)
        ```

    R equivalent:
        lm(formula, data)

    Notes:
        - Always includes an intercept term
        - Uses ordinary least squares (OLS) estimation
        - Assumes linear relationship between predictors and response
        - For model diagnostics, check residuals and fitted values
    """
    # Determine which interface to use
    if formula is not None and data is not None:
        # Formula interface (R-style)
        response_var, predictor_vars = _parse_formula(formula)

        # Extract variables from data
        if response_var not in data.columns:
            raise ValueError(f"Response variable '{response_var}' not found in data")

        # Convert to numpy, handling nullable dtypes
        y_data = np.asarray(data[response_var], dtype=float)
        response_name = response_var

        # Handle predictors
        predictor_list = [p.strip() for p in predictor_vars.split("+")]
        X_data = []
        predictor_names = []

        for pred in predictor_list:
            if pred not in data.columns:
                raise ValueError(f"Predictor variable '{pred}' not found in data")
            X_data.append(np.asarray(data[pred], dtype=float))
            predictor_names.append(pred)

        X_data = np.column_stack(X_data) if len(X_data) > 1 else X_data[0].reshape(-1, 1)

    elif x is not None and y is not None:
        # Direct x, y specification
        # Convert to numpy arrays, handling nullable dtypes
        if isinstance(y, pd.Series):
            y_data = np.asarray(y, dtype=float)
            response_name = y.name if y.name else "y"
        else:
            y_data = np.asarray(y, dtype=float)
            response_name = "y"

        if isinstance(x, pd.Series):
            X_data = np.asarray(x, dtype=float).reshape(-1, 1)
            predictor_names = [x.name if x.name else "x"]
        elif isinstance(x, pd.DataFrame):
            X_data = np.asarray(x, dtype=float)
            predictor_names = list(x.columns)
        else:
            X_data = np.asarray(x, dtype=float)
            if X_data.ndim == 1:
                X_data = X_data.reshape(-1, 1)
                predictor_names = ["x"]
            else:
                predictor_names = [f"x{i+1}" for i in range(X_data.shape[1])]

        formula = None
    else:
        raise ValueError("Must provide either (formula, data) or (x, y)")

    # Remove NaN values
    mask = ~(np.isnan(y_data) | np.any(np.isnan(X_data), axis=1))
    y_clean = y_data[mask]
    X_clean = X_data[mask]

    if len(y_clean) == 0:
        raise ValueError("No valid observations after removing NaN values")

    # Add intercept column
    X_with_intercept = np.column_stack([np.ones(len(X_clean)), X_clean])

    # Fit using ordinary least squares
    # β = (X'X)^(-1) X'y
    try:
        coefficients = np.linalg.inv(X_with_intercept.T @ X_with_intercept) @ X_with_intercept.T @ y_clean
    except np.linalg.LinAlgError:
        raise ValueError("X'X matrix is singular. Check for collinearity in predictors.")

    # Calculate fitted values and residuals
    fitted_values = X_with_intercept @ coefficients
    residuals = y_clean - fitted_values

    # Create and return LinearModel object
    return LinearModel(
        coefficients=coefficients,
        residuals=residuals,
        fitted_values=fitted_values,
        X=X_with_intercept,
        y=y_clean,
        formula=formula,
        response_name=response_name,
        predictor_names=predictor_names,
    )


def _parse_formula(formula: str) -> tuple:
    """Parse a formula string like 'y ~ x' or 'y ~ x1 + x2'.

    Args:
        formula: Formula string

    Returns:
        Tuple of (response_variable, predictor_variables)
    """
    if "~" not in formula:
        raise ValueError("Formula must contain '~' separator")

    parts = formula.split("~")
    if len(parts) != 2:
        raise ValueError("Formula must have exactly one '~'")

    response = parts[0].strip()
    predictors = parts[1].strip()

    return response, predictors
