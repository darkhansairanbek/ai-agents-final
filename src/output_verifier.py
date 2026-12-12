
import math


def _is_finite_number(value):
    return (
        not isinstance(value, bool)
        and isinstance(value, (int, float))
        and math.isfinite(value)
    )


def _has_valid_probability(value):
    return (
        _is_finite_number(value)
        and 0 <= value <= 1
    )


def verify_output(tool_result):
    """
    Verify the structure and consistency of statistical tool results.

    Returns:
        {
            "verified": bool,
            "errors": list
        }
    """

    errors = []

    if not isinstance(tool_result, dict):
        return {
            "verified": False,
            "errors": ["Tool result must be a dictionary"]
        }

    if tool_result.get("success") is not True:
        return {
            "verified": False,
            "errors": ["Tool execution was not successful"]
        }

    tool_name = tool_result.get("tool_name")
    result = tool_result.get("result")
    arguments = tool_result.get("validated_arguments", {})

    if not isinstance(result, dict):
        return {
            "verified": False,
            "errors": ["Result must be a dictionary"]
        }

    if not isinstance(arguments, dict):
        return {
            "verified": False,
            "errors": ["Validated arguments must be a dictionary"]
        }

    # Binary and continuous A/B tests
    if tool_name in ("binary_ab_test", "continuous_ab_test"):

        required_fields = {
            "difference",
            "p_value",
            "confidence_interval",
            "statistically_significant"
        }

        if tool_name == "binary_ab_test":
            required_fields.update({
                "conversion_a",
                "conversion_b"
            })

        else:
            required_fields.update({
                "mean_a",
                "mean_b",
                "t_statistic",
                "degrees_of_freedom"
            })

        missing = required_fields - set(result)

        if missing:
            errors.append(
                f"Missing fields: {sorted(missing)}"
            )

            return {
                "verified": False,
                "errors": errors
            }

        numeric_fields = required_fields - {
            "confidence_interval",
            "statistically_significant"
        }

        for field in numeric_fields:
            if not _is_finite_number(result[field]):
                errors.append(
                    f"{field} must be a finite number"
                )

        # Validate p-value
        p_value = result["p_value"]

        if not _has_valid_probability(p_value):
            errors.append(
                "p_value must be between 0 and 1"
            )

        # Validate confidence interval
        interval = result["confidence_interval"]

        if (
            not isinstance(interval, (list, tuple))
            or len(interval) != 2
            or not all(
                _is_finite_number(value)
                for value in interval
            )
            or interval[0] > interval[1]
        ):
            errors.append(
                "confidence_interval must contain "
                "two finite numbers in ascending order"
            )

        # Validate significance
        significant = result["statistically_significant"]

        if type(significant) is not bool:
            errors.append(
                "statistically_significant must be a boolean"
            )

        # Validate alpha
        alpha = arguments.get("alpha", 0.05)

        if (
            not _has_valid_probability(alpha)
            or alpha in (0, 1)
        ):
            errors.append(
                "alpha must be between 0 and 1"
            )

        elif (
            type(significant) is bool
            and _has_valid_probability(p_value)
        ):
            expected = p_value < alpha

            if significant != expected:
                errors.append(
                    "statistically_significant is inconsistent "
                    "with p_value and alpha"
                )

    # Practical significance
    elif tool_name == "practical_significance":

        required_fields = {
            "observed_effect",
            "minimum_effect",
            "practically_significant",
            "status"
        }

        missing = required_fields - set(result)

        if missing:
            errors.append(
                f"Missing fields: {sorted(missing)}"
            )

            return {
                "verified": False,
                "errors": errors
            }

        observed = result["observed_effect"]
        minimum = result["minimum_effect"]
        significant = result["practically_significant"]
        status = result["status"]

        if not _is_finite_number(observed):
            errors.append(
                "observed_effect must be a finite number"
            )

        if (
            not _is_finite_number(minimum)
            or minimum < 0
        ):
            errors.append(
                "minimum_effect must be a finite "
                "non-negative number"
            )

        if type(significant) is not bool:
            errors.append(
                "practically_significant must be a boolean"
            )

        if (
            _is_finite_number(observed)
            and _is_finite_number(minimum)
            and type(significant) is bool
        ):
            expected = observed >= minimum

            if significant != expected:
                errors.append(
                    "practically_significant is inconsistent "
                    "with the effects"
                )

            expected_status = (
                "practically_significant"
                if expected
                else "below_practical_threshold"
            )

            if status != expected_status:
                errors.append(
                    "status is inconsistent with the effects"
                )

    else:
        errors.append(
            f"Unsupported tool: {tool_name}"
        )

    return {
        "verified": len(errors) == 0,
        "errors": errors
    }
