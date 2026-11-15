
from scipy import stats
import math


def calculate_continuous_ab_test(
    mean_a,
    std_a,
    n_a,
    mean_b,
    std_b,
    n_b,
    alpha=0.05
):
    # Check sample sizes
    if n_a < 2 or n_b < 2:
        raise ValueError("Each group must have at least 2 observations")

    # Check standard deviations
    if std_a < 0 or std_b < 0:
        raise ValueError("Standard deviations cannot be negative")

    # Check that all input values are finite
    if not all(math.isfinite(x) for x in [mean_a, mean_b, std_a, std_b]):
        raise ValueError("All values must be finite numbers")

    # Check significance level
    if not (0 < alpha < 1):
        raise ValueError("Alpha must be between 0 and 1")

    # Calculate difference between groups
    difference = mean_b - mean_a

    # Calculate standard error
    se = math.sqrt(
        (std_a ** 2 / n_a) + (std_b ** 2 / n_b)
    )

    if se == 0:
        raise ValueError("Standard error is zero; test cannot be calculated")

    # Calculate t-statistic
    t_statistic = difference / se

    # Calculate degrees of freedom (Welch-Satterthwaite)
    df_numerator = (
        (std_a ** 2 / n_a + std_b ** 2 / n_b) ** 2
    )

    df_denominator = (
        (std_a ** 2 / n_a) ** 2 / (n_a - 1)
        + (std_b ** 2 / n_b) ** 2 / (n_b - 1)
    )

    degrees_of_freedom = df_numerator / df_denominator

    # Calculate p-value
    p_value = 2 * stats.t.sf(
        abs(t_statistic),
        degrees_of_freedom
    )

    # Calculate critical value
    critical_value = stats.t.ppf(
        1 - alpha / 2,
        degrees_of_freedom
    )

    # Calculate confidence interval
    ci_lower = difference - critical_value * se
    ci_upper = difference + critical_value * se

    return {
        "mean_a": mean_a,
        "mean_b": mean_b,
        "difference": difference,
        "t_statistic": t_statistic,
        "degrees_of_freedom": degrees_of_freedom,
        "p_value": p_value,
        "confidence_interval": [ci_lower, ci_upper],
        "statistically_significant": p_value < alpha
    }
