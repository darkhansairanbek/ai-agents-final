
import math
from statistics import NormalDist


def calculate_binary_ab_test(
    successes_a,
    total_a,
    successes_b,
    total_b,
    alpha=0.05
):
    values = [successes_a, total_a, successes_b, total_b]

    if any(type(value) is not int for value in values):
        raise ValueError("Successes and sample sizes must be integers")

    if total_a <= 0 or total_b <= 0:
        raise ValueError("Sample sizes must be positive")

    if not (0 <= successes_a <= total_a):
        raise ValueError("Invalid data for group A")

    if not (0 <= successes_b <= total_b):
        raise ValueError("Invalid data for group B")

    if isinstance(alpha, bool) or not isinstance(alpha, (int, float)):
        raise ValueError("Alpha must be a number")

    if not math.isfinite(alpha) or not (0 < alpha < 1):
        raise ValueError("Alpha must be between 0 and 1")

    rate_a = successes_a / total_a
    rate_b = successes_b / total_b

    difference = rate_b - rate_a

    pooled_rate = (successes_a + successes_b) / (total_a + total_b)

    standard_error = math.sqrt(
        pooled_rate * (1 - pooled_rate)
        * (1 / total_a + 1 / total_b)
    )

    if standard_error == 0:
        p_value = 1.0
    else:
        z_score = difference / standard_error
        p_value = math.erfc(abs(z_score) / math.sqrt(2))

    confidence_se = math.sqrt(
        rate_a * (1 - rate_a) / total_a
        + rate_b * (1 - rate_b) / total_b
    )

    z_critical = NormalDist().inv_cdf(1 - alpha / 2)

    ci_lower = difference - z_critical * confidence_se
    ci_upper = difference + z_critical * confidence_se

    return {
        "conversion_a": float(rate_a),
        "conversion_b": float(rate_b),
        "difference": float(difference),
        "p_value": float(p_value),
        "confidence_interval": [float(ci_lower), float(ci_upper)],
        "statistically_significant": bool(p_value < alpha)
    }
