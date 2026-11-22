
import math


def evaluate_practical_significance(
    observed_effect,
    minimum_effect
):
    values = [observed_effect, minimum_effect]

    if any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        for value in values
    ):
        raise ValueError("Effects must be numeric values")

    if not all(math.isfinite(value) for value in values):
        raise ValueError("Effects must be finite numbers")

    if minimum_effect < 0:
        raise ValueError("Minimum effect cannot be negative")

    practically_significant = observed_effect >= minimum_effect

    if practically_significant:
        status = "practically_significant"
        explanation = (
            "The observed effect meets or exceeds "
            "the minimum effect required by the user."
        )
    else:
        status = "below_practical_threshold"
        explanation = (
            "The observed effect is below the minimum "
            "effect required by the user."
        )

    return {
        "observed_effect": float(observed_effect),
        "minimum_effect": float(minimum_effect),
        "practically_significant": practically_significant,
        "status": status,
        "explanation": explanation
    }
