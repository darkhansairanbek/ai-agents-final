
def evaluate_practical_significance(
    observed_effect,
    minimum_effect
):
    if observed_effect is None:
        raise ValueError("Observed effect must be provided")

    if minimum_effect is None:
        raise ValueError("Minimum effect must be provided")

    if minimum_effect < 0:
        raise ValueError("Minimum effect cannot be negative")

    if observed_effect >= minimum_effect:
        return {
            "observed_effect": observed_effect,
            "minimum_effect": minimum_effect,
            "practically_significant": True,
            "status": "practically_significant",
            "explanation": (
                "The observed effect meets or exceeds "
                "the minimum effect required by the user."
            )
        }

    return {
        "observed_effect": observed_effect,
        "minimum_effect": minimum_effect,
        "practically_significant": False,
        "status": "below_practical_threshold",
        "explanation": (
            "The observed effect is below the minimum "
            "effect required by the user."
        )
    }
