
STATISTICAL_TOOLS = [
    {
        "type": "function",
        "name": "binary_ab_test",
        "description": (
            "Compare conversion rates between two groups "
            "using a statistical A/B test. Use this tool "
            "when the outcome is binary, such as conversion "
            "or purchase: success or failure."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "successes_a": {
                    "type": "integer",
                    "description": "Number of successes in group A."
                },
                "total_a": {
                    "type": "integer",
                    "description": "Total observations in group A."
                },
                "successes_b": {
                    "type": "integer",
                    "description": "Number of successes in group B."
                },
                "total_b": {
                    "type": "integer",
                    "description": "Total observations in group B."
                }
            },
            "required": [
                "successes_a",
                "total_a",
                "successes_b",
                "total_b"
            ],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "continuous_ab_test",
        "description": (
            "Compare the means of a continuous metric "
            "between two independent groups using Welch's "
            "t-test. Use for metrics such as revenue, "
            "average order value, or time spent."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "mean_a": {"type": "number"},
                "std_a": {"type": "number"},
                "n_a": {"type": "integer"},
                "mean_b": {"type": "number"},
                "std_b": {"type": "number"},
                "n_b": {"type": "integer"}
            },
            "required": [
                "mean_a", "std_a", "n_a",
                "mean_b", "std_b", "n_b"
            ],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "practical_significance",
        "description": (
            "Evaluate whether an observed effect meets "
            "the minimum practical effect threshold "
            "explicitly provided by the user."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "observed_effect": {"type": "number"},
                "minimum_effect": {"type": "number"}
            },
            "required": [
                "observed_effect",
                "minimum_effect"
            ],
            "additionalProperties": False
        },
        "strict": True
    }
]
