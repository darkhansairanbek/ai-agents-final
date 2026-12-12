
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


def _is_close(first, second):
    return (
        _is_finite_number(first)
        and _is_finite_number(second)
        and math.isclose(
            first,
            second,
            rel_tol=1e-9,
            abs_tol=1e-12
        )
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

            required_arguments = {
                "successes_a",
                "total_a",
                "successes_b",
                "total_b"
            }

        else:
            required_fields.update({
                "mean_a",
                "mean_b",
                "t_statistic",
                "degrees_of_freedom"
            })

            required_arguments = {
                "mean_a",
                "std_a",
                "n_a",
                "mean_b",
                "std_b",
                "n_b"
            }

        missing = required_fields - set(result)
        missing_arguments = required_arguments - set(arguments)

        if missing:
            errors.append(
                f"Missing fields: {sorted(missing)}"
            )

        if missing_arguments:
            errors.append(
                f"Missing validated arguments: "
                f"{sorted(missing_arguments)}"
            )

        if missing or missing_arguments:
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

        interval_valid = (
            isinstance(interval, (list, tuple))
            and len(interval) == 2
            and all(
                _is_finite_number(value)
                for value in interval
            )
            and interval[0] <= interval[1]
        )

        if not interval_valid:
            errors.append(
                "confidence_interval must contain "
                "two finite numbers in ascending order"
            )

        # Validate statistical significance
        significant = result["statistically_significant"]

        if type(significant) is not bool:
            errors.append(
                "statistically_significant must be a boolean"
            )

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
            and significant != (p_value < alpha)
        ):
            errors.append(
                "statistically_significant is inconsistent "
                "with p_value and alpha"
            )

        # Verify binary A/B test consistency
        if tool_name == "binary_ab_test":

            successes_a = arguments["successes_a"]
            total_a = arguments["total_a"]
            successes_b = arguments["successes_b"]
            total_b = arguments["total_b"]

            valid_counts = (
                type(successes_a) is int
                and type(total_a) is int
                and type(successes_b) is int
                and type(total_b) is int
                and total_a > 0
                and total_b > 0
                and 0 <= successes_a <= total_a
                and 0 <= successes_b <= total_b
            )

            if not valid_counts:
                errors.append(
                    "Binary test arguments are invalid"
                )

            elif all(
                _is_finite_number(result[field])
                for field in (
                    "conversion_a",
                    "conversion_b",
                    "difference"
                )
            ):
                expected_a = successes_a / total_a
                expected_b = successes_b / total_b
                expected_difference = expected_b - expected_a

                if not _is_close(
                    result["conversion_a"], expected_a
                ):
                    errors.append(
                        "conversion_a is inconsistent "
                        "with input arguments"
                    )

                if not _is_close(
                    result["conversion_b"], expected_b
                ):
                    errors.append(
                        "conversion_b is inconsistent "
                        "with input arguments"
                    )

                if not _is_close(
                    result["difference"], expected_difference
                ):
                    errors.append(
                        "difference is inconsistent "
                        "with conversion rates"
                    )

            for field in ("conversion_a", "conversion_b"):
                value = result[field]

                if (
                    _is_finite_number(value)
                    and not 0 <= value <= 1
                ):
                    errors.append(
                        f"{field} must be between 0 and 1"
                    )

        # Verify continuous A/B test consistency
        else:

            mean_a = arguments["mean_a"]
            mean_b = arguments["mean_b"]

            if not all(
                _is_finite_number(value)
                for value in (mean_a, mean_b)
            ):
                errors.append(
                    "Continuous test means must be finite numbers"
                )

            elif _is_finite_number(result["difference"]):
                expected_difference = mean_b - mean_a

                if not _is_close(
                    result["difference"], expected_difference
                ):
                    errors.append(
                        "difference is inconsistent "
                        "with input means"
                    )

            if (
                _is_finite_number(result["mean_a"])
                and not _is_close(result["mean_a"], mean_a)
            ):
                errors.append(
                    "mean_a is inconsistent with input arguments"
                )

            if (
                _is_finite_number(result["mean_b"])
                and not _is_close(result["mean_b"], mean_b)
            ):
                errors.append(
                    "mean_b is inconsistent with input arguments"
                )

            if (
                _is_finite_number(result["degrees_of_freedom"])
                and result["degrees_of_freedom"] <= 0
            ):
                errors.append(
                    "degrees_of_freedom must be positive"
                )

        # Confidence interval must contain the difference
        if (
            interval_valid
            and _is_finite_number(result["difference"])
            and not (
                interval[0] <= result["difference"] <= interval[1]
            )
        ):
            errors.append(
                "confidence_interval must contain difference"
            )

    # Practical significance
    elif tool_name == "practical_significance":

        required_fields = {
            "observed_effect",
            "minimum_effect",
            "practically_significant",
            "status"
        }

        required_arguments = {
            "observed_effect",
            "minimum_effect"
        }

        missing = required_fields - set(result)
        missing_arguments = required_arguments - set(arguments)

        if missing:
            errors.append(
                f"Missing fields: {sorted(missing)}"
            )

        if missing_arguments:
            errors.append(
                f"Missing validated arguments: "
                f"{sorted(missing_arguments)}"
            )

        if missing or missing_arguments:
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

            if not _is_close(
                observed, arguments["observed_effect"]
            ):
                errors.append(
                    "observed_effect is inconsistent "
                    "with input arguments"
                )

            if not _is_close(
                minimum, arguments["minimum_effect"]
            ):
                errors.append(
                    "minimum_effect is inconsistent "
                    "with input arguments"
                )

    else:
        errors.append(
            f"Unsupported tool: {tool_name}"
        )

    return {
        "verified": len(errors) == 0,
        "errors": errors
    }
