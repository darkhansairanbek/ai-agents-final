
import math
from scipy import stats


def calculate_continuous_ab_test(
    mean_a,
    std_a,
    n_a,
    mean_b,
    std_b,
    n_b,
    alpha=0.05
):
    numeric_values = [mean_a, std_a, mean_b, std_b, alpha]

    if any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        for value in numeric_values
    ):
        raise ValueError("All inputs must be numeric")

    if not all(math.isfinite(value) for value in numeric_values):
        raise ValueError("All inputs must be finite numbers")

    if type(n_a) is not int or type(n_b) is not int:
        raise ValueError("Sample sizes must be integers")

    if n_a < 2 or n_b < 2:
        raise ValueError("Each group must have at least 2 observations")

    if std_a < 0 or std_b < 0:
        raise ValueError("Standard deviations cannot be negative")

    if not (0 < alpha < 1):
        raise ValueError("Alpha must be between 0 and 1")

    difference = mean_b - mean_a

    variance_a = std_a ** 2 / n_a
    variance_b = std_b ** 2 / n_b

    se = math.sqrt(variance_a + variance_b)

    if se == 0:
        raise ValueError("Standard error is zero; test cannot be calculated")

    t_statistic = difference / se

    df_numerator = (variance_a + variance_b) ** 2

    df_denominator = (
        variance_a ** 2 / (n_a - 1)
        + variance_b ** 2 / (n_b - 1)
    )

    degrees_of_freedom = df_numerator / df_denominator

    p_value = 2 * stats.t.sf(abs(t_statistic), degrees_of_freedom)

    critical_value = stats.t.ppf(
        1 - alpha / 2,
        degrees_of_freedom
    )

    ci_lower = difference - critical_value * se
    ci_upper = difference + critical_value * se

    return {
        "mean_a": float(mean_a),
        "mean_b": float(mean_b),
        "difference": float(difference),
        "t_statistic": float(t_statistic),
        "degrees_of_freedom": float(degrees_of_freedom),
        "p_value": float(p_value),
        "confidence_interval": [float(ci_lower), float(ci_upper)],
        "statistically_significant": bool(p_value < alpha)
    }
