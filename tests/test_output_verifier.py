
import pytest

from src.tool_dispatcher import execute_tool
from src.output_verifier import verify_output


def binary_result():
    return execute_tool(
        "binary_ab_test",
        {
            "successes_a": 100,
            "total_a": 1000,
            "successes_b": 130,
            "total_b": 1000
        }
    )


def continuous_result():
    return execute_tool(
        "continuous_ab_test",
        {
            "mean_a": 100,
            "std_a": 20,
            "n_a": 100,
            "mean_b": 110,
            "std_b": 22,
            "n_b": 100
        }
    )


def practical_result():
    return execute_tool(
        "practical_significance",
        {
            "observed_effect": 0.05,
            "minimum_effect": 0.03
        }
    )


# Valid output tests

def test_binary_output_is_verified():
    verification = verify_output(binary_result())
    assert verification["verified"] is True
    assert verification["errors"] == []


def test_continuous_output_is_verified():
    assert verify_output(continuous_result())["verified"] is True


def test_practical_significance_output_is_verified():
    assert verify_output(practical_result())["verified"] is True


# General validation tests

def test_verifier_rejects_failed_tool():
    result = {
        "tool_name": "binary_ab_test",
        "success": False,
        "error": "Calculation failed"
    }
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_invalid_p_value():
    result = binary_result()
    result["result"]["p_value"] = 1.5
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_non_numeric_p_value():
    result = binary_result()
    result["result"]["p_value"] = "abc"
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_inconsistent_significance():
    result = binary_result()
    result["result"]["statistically_significant"] = False
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_invalid_confidence_interval():
    result = binary_result()
    result["result"]["confidence_interval"] = [2.0, 1.0]
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_nan_confidence_interval():
    result = binary_result()
    result["result"]["confidence_interval"] = [0.01, float("nan")]
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_missing_required_field():
    result = binary_result()
    del result["result"]["p_value"]
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_invalid_alpha():
    result = binary_result()
    result["validated_arguments"]["alpha"] = 1.0
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_inconsistent_practical_result():
    result = practical_result()
    result["result"]["practically_significant"] = False
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_negative_practical_threshold():
    result = practical_result()
    result["result"]["minimum_effect"] = -0.1
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_invalid_result_type():
    result = {
        "tool_name": "binary_ab_test",
        "success": True,
        "result": "invalid"
    }
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_unknown_tool():
    result = {
        "tool_name": "unknown_tool",
        "success": True,
        "result": {}
    }
    assert verify_output(result)["verified"] is False


# Binary A/B test consistency tests

def test_verifier_rejects_inconsistent_binary_conversion():
    result = binary_result()
    result["result"]["conversion_a"] = 0.5
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_inconsistent_binary_difference():
    result = binary_result()
    result["result"]["difference"] = 0.5
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_conversion_outside_probability_range():
    result = binary_result()
    result["result"]["conversion_a"] = 1.5
    assert verify_output(result)["verified"] is False


# Continuous A/B test consistency tests

def test_verifier_rejects_inconsistent_continuous_difference():
    result = continuous_result()
    result["result"]["difference"] = 50
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_inconsistent_continuous_mean():
    result = continuous_result()
    result["result"]["mean_a"] = 500
    assert verify_output(result)["verified"] is False


def test_verifier_rejects_non_positive_degrees_of_freedom():
    result = continuous_result()
    result["result"]["degrees_of_freedom"] = 0
    assert verify_output(result)["verified"] is False


# Practical significance consistency tests

def test_verifier_rejects_inconsistent_practical_arguments():
    result = practical_result()
    result["validated_arguments"]["observed_effect"] = 0.10
    assert verify_output(result)["verified"] is False


# Confidence interval consistency test

def test_verifier_rejects_confidence_interval_not_containing_difference():
    result = binary_result()
    result["result"]["confidence_interval"] = [0.10, 0.20]
    assert verify_output(result)["verified"] is False
