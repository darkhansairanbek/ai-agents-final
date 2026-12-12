
import pytest

from src.tools.binary_ab_test import calculate_binary_ab_test
from src.tools.continuous_ab_test import calculate_continuous_ab_test
from src.tools.practical_significance import evaluate_practical_significance


def test_binary_ab_test_valid_data():
    result = calculate_binary_ab_test(100, 1000, 130, 1000)
    assert result["conversion_a"] == 0.10
    assert result["conversion_b"] == 0.13
    assert result["statistically_significant"] is True


def test_binary_ab_test_invalid_sample_size():
    with pytest.raises(ValueError):
        calculate_binary_ab_test(100, 1000, 130, 1.5)


def test_continuous_ab_test_valid_data():
    result = calculate_continuous_ab_test(100, 20, 100, 110, 22, 100)
    assert result["difference"] == 10.0
    assert result["statistically_significant"] is True


def test_continuous_ab_test_invalid_sample_size():
    with pytest.raises(ValueError):
        calculate_continuous_ab_test(100, 20, 100, 110, 22, 1.5)


def test_practical_significance_above_threshold():
    result = evaluate_practical_significance(0.05, 0.03)
    assert result["practically_significant"] is True


def test_practical_significance_below_threshold():
    result = evaluate_practical_significance(0.02, 0.03)
    assert result["practically_significant"] is False


def test_practical_significance_invalid_input():
    with pytest.raises(ValueError):
        evaluate_practical_significance("abc", 0.03)







def test_binary_ab_test_rejects_negative_successes():
    with pytest.raises(ValueError):
        calculate_binary_ab_test(-1, 1000, 130, 1000)


def test_binary_ab_test_rejects_successes_above_total():
    with pytest.raises(ValueError):
        calculate_binary_ab_test(1001, 1000, 130, 1000)


def test_continuous_ab_test_rejects_negative_standard_deviation():
    with pytest.raises(ValueError):
        calculate_continuous_ab_test(100, -5, 100, 110, 22, 100)


def test_continuous_ab_test_rejects_invalid_alpha():
    with pytest.raises(ValueError):
        calculate_continuous_ab_test(
            100, 20, 100, 110, 22, 100, alpha=1.5
        )


def test_practical_significance_rejects_negative_threshold():
    with pytest.raises(ValueError):
        evaluate_practical_significance(0.05, -0.03)
















# Additional validation tests

def test_binary_ab_test_rejects_boolean_values():
    with pytest.raises(ValueError):
        calculate_binary_ab_test(True, 1000, 130, 1000)


@pytest.mark.parametrize("alpha", [0, 1, -0.1, 1.1])
def test_binary_ab_test_rejects_invalid_alpha(alpha):
    with pytest.raises(ValueError):
        calculate_binary_ab_test(100, 1000, 130, 1000, alpha)


def test_continuous_ab_test_rejects_nan():
    with pytest.raises(ValueError):
        calculate_continuous_ab_test(
            float("nan"), 20, 100, 110, 22, 100
        )


def test_continuous_ab_test_rejects_infinity():
    with pytest.raises(ValueError):
        calculate_continuous_ab_test(
            100, float("inf"), 100, 110, 22, 100
        )


def test_continuous_ab_test_rejects_boolean_values():
    with pytest.raises(ValueError):
        calculate_continuous_ab_test(
            True, 20, 100, 110, 22, 100
        )


@pytest.mark.parametrize("alpha", [0, 1])
def test_continuous_ab_test_rejects_alpha_boundaries(alpha):
    with pytest.raises(ValueError):
        calculate_continuous_ab_test(
            100, 20, 100, 110, 22, 100, alpha
        )


def test_practical_significance_rejects_infinity():
    with pytest.raises(ValueError):
        evaluate_practical_significance(
            float("inf"), 0.03
        )


def test_practical_significance_rejects_boolean_values():
    with pytest.raises(ValueError):
        evaluate_practical_significance(True, 0.03)
