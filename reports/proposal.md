# Project Proposal — Semester Week 10

## Project Title

StatAgent — AI Agent for Statistical A/B Testing and Business Decision Support

## Problem Description

Businesses often run A/B tests to compare two versions of a product, website, or service. However, interpreting statistical results can be difficult for people without a statistics background. They may confuse statistical significance with practical business importance or make decisions based only on p-values.

StatAgent will help users analyze A/B test data, calculate statistical results, evaluate confidence intervals, and explain whether the observed difference is statistically significant and practically meaningful based on a business threshold provided by the user.

## Target Users

Small and medium-sized businesses, product managers, marketing analysts, and students who need to interpret A/B test results but may not have advanced statistical knowledge.

## Selected Difficulty

A — Advanced

## Expected Functionality

1. Accept A/B test data and the business objective from the user.
2. Identify the appropriate statistical analysis based on the data type.
3. Calculate statistical results, including p-values, effect sizes, and confidence intervals.
4. Compare the confidence interval with a business threshold provided by the user.
5. Explain the results in simple language and provide a recommendation.
6. Verify calculations and report limitations before presenting the final result.

## Proposed Functions

1. collect_test_data
Purpose: Receive A/B test data and business requirements from the user.
Inputs: Group A data, Group B data, metric type, significance level, and business threshold.
Outputs: Validated test configuration.
Dependencies: Input validation.

2. select_analysis
Purpose: Choose the appropriate statistical analysis for the test.
Inputs: Validated test configuration.
Outputs: Selected statistical method.
Dependencies: collect_test_data.

3. analyze_test
Purpose: Calculate statistical results for the A/B test.
Inputs: Test data and selected statistical method.
Outputs: P-value, effect size, confidence interval, and sample information.
Dependencies: Statistical calculation tools.

4. evaluate_business_impact
Purpose: Determine whether the observed effect meets the business threshold.
Inputs: Effect size, confidence interval, and user-provided threshold.
Outputs: Business significance classification.
Dependencies: analyze_test.

5. generate_report
Purpose: Explain the results and provide a recommendation.
Inputs: Validated statistical results and business significance classification.
Outputs: Final report with limitations and recommendation.
Dependencies: Previous functions.

## Proposed Agent Tools

1. calculate_binary_ab_test
Purpose: Analyze an A/B test with binary outcomes, such as clicks, purchases, or conversions.
Inputs: Number of successes and total observations for groups A and B.
Outputs: Conversion rates, effect size, p-value, and confidence interval.

2. calculate_continuous_ab_test
Purpose: Analyze an A/B test with numerical measurements, such as revenue, time, or order value.
Inputs: Sample sizes, means, and standard deviations for groups A and B.
Outputs: Difference between means, p-value, and confidence interval.

3. evaluate_practical_significance
Purpose: Check whether the observed effect is meaningful for the business.
Inputs: Effect size, confidence interval, and business threshold provided by the user.
Outputs: Practical significance classification and explanation.

## Model Selection

The project will use an OpenAI-compatible language model through an API. The model will interpret user requests, select appropriate statistical tools, decide the next action based on tool results, and explain the final analysis.

Statistical calculations will be performed by Python functions rather than by the language model. This separation will reduce calculation errors and make the results easier to verify.

The exact model will be selected during implementation based on API availability, cost, and tool-calling support.

## Architecture

The system will use a single LLM-based agent with access to statistical tools.

1. The user sends an A/B testing request and provides the required data.
2. The agent interprets the request and creates an analysis plan.
3. The agent selects an appropriate statistical tool.
4. The tool performs calculations and returns structured results.
5. The agent observes the results and decides whether another action is needed.
6. The agent checks statistical and practical significance using the user's business threshold.
7. The agent verifies the results and produces a final report.

The agent will maintain an explicit execution state, including the current task, completed actions, tool results, errors, and remaining steps. It will use execution limits and stopping conditions to prevent endless tool calls.

Python will handle statistical calculations and validation. The LLM will handle reasoning, tool selection, and explanations.
## Example Requests

1. Compare conversion rates between Group A and Group B and explain whether the new website version performs better.

2. Analyze the difference in average revenue between two groups. The minimum business-relevant improvement is 5%.

3. Analyze this A/B test, check statistical and practical significance, and explain whether we have enough evidence to recommend the new version.

## Evaluation Plan

The project will be evaluated using automated tests and practical A/B testing scenarios.

1. Test statistical calculations using known input examples and expected results.
2. Test whether the agent selects the correct tool for binary and continuous data.
3. Test whether the agent correctly interprets p-values, effect sizes, and confidence intervals.
4. Test whether business significance is evaluated only when a user-provided threshold is available.
5. Test invalid inputs, missing data, and calculation errors.
6. Test guardrails against prompt injection, unauthorized actions, repeated tool failures, and execution limit violations.
7. Evaluate whether final explanations are accurate, clear, and supported by tool results.

The project will include at least 12 automated tests, including all four required A-level guardrail tests.

## Weekly Milestones

Week 10: Define the project idea, select A-level difficulty, and prepare the project proposal.

Week 11: Set up the development environment and implement initial LLM integration.

Week 12: Implement core A/B testing functionality and statistical calculations.

Week 13: Develop at least three statistical tools and connect them to the agent.

Week 14: Implement multi-step execution, planning, execution state, and stopping conditions. Select a research paper.

Week 15: Implement guardrails, input validation, error handling, and recovery mechanisms.

Week 16: Write and run at least 12 automated tests, evaluate the agent, and fix identified problems.

Week 17: Complete documentation, prepare the final report, and practice the oral defense.

For each function give its name, purpose, inputs, outputs, and dependencies. For C/A identify model-callable tools and their purpose; D may write “Not applicable — D level”. Give at least three example requests and milestones for Weeks 10–17.
