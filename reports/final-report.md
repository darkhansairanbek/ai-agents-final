# Final Report

## Fork URL and Final Commit Hash

**Repository:** https://github.com/darkhansairanbek/ai-agents-final

**Latest verified commit before this report update:**

`ea10ea3962559cd8c5fa46098438b2fed52c6844`

Commit message: `Document StatAgent setup and dependencies`

The final commit hash should be updated after all final report changes are committed and pushed.

## Demonstrated Level and Functionality

**Target level: A-level.**

The project, StatAgent, is an AI agent for statistical A/B testing.

It uses an LLM to interpret user requests, select statistical tools, execute them, process intermediate results, and provide a final response.

The implemented statistical tools are:

- `binary_ab_test` — performs statistical analysis of binary conversion data.
- `continuous_ab_test` — performs statistical analysis of continuous data.
- `practical_significance` — evaluates whether an observed effect is practically meaningful.

The agent supports multi-step execution, execution state, planning, replanning after tool failures, output verification, and execution limits.

It also includes permission checks and input validation to prevent unauthorized or invalid tool calls.

## Setup and Execution

### Requirements

- Python 3.13 or compatible version.
- Node.js 22 or newer.
- Git.
- An API key for the configured LLM provider.

### Python setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a local `.env` file based on `.env.example` and configure:

```text
LLM_API_KEY=your_api_key
LLM_MODEL=your_model_name
```

The actual API key must remain private and must not be committed to Git.

### Run the agent

```bash
python -m src.main
```

The application starts an interactive CLI. Users can enter statistical questions and receive results. Enter `exit` or `quit` to stop the application.

### Run Python tests

```bash
python -m pytest -v
```

### Run Node.js tests

```bash
npm test
```

### Validate the course project

```bash
npm run validate
```

## Architecture and Decisions

The project separates the agent logic, state management, statistical tools, permissions, tool execution, and result verification.

Main components:

- `src/agent.py` — controls the agent execution loop, planning, tool selection, replanning, and stopping conditions.
- `src/agent_state.py` — stores execution state and intermediate information.
- `src/agent_tools.py` — contains statistical tool definitions.
- `src/tool_dispatcher.py` — handles tool execution.
- `src/permissions.py` — checks tool permissions and validates allowed operations.
- `src/output_verifier.py` — verifies the structure and consistency of statistical results.
- `src/llm_client.py` — configures the LLM client.
- `src/main.py` — provides the interactive command-line interface.

The architecture separates LLM decision-making from deterministic tool execution and validation.

This design makes the agent easier to test and reduces the risk of accepting invalid tool arguments or unreliable results.

## Evaluation Results and Limitations

### Automated tests

The latest verified test results were:

| Test suite | Result |
|---|---:|
| Python tests | 77 passed |
| Node.js tests | 10 passed |
| Total | 87 passed |

The Python tests cover statistical validation, permissions, state management, replanning, output verification, and agent security.

The Node.js tests cover the course framework, tool invocation, security scenarios, execution limits, and validation.

### Demonstration

A live CLI demonstration completed successfully using binary A/B test data:

- Group A: 100 conversions out of 1,000 users.
- Group B: 130 conversions out of 1,000 users.
- Conversion rate A: 10%.
- Conversion rate B: 13%.
- Absolute lift: 3 percentage points.
- Relative lift: 30%.
- p-value: approximately 0.0355.
- 95% confidence interval: approximately 0.21 to 5.79 percentage points.

The agent returned a statistically significant result at the 5% significance level. Practical significance depends on the business threshold and costs.

The execution completed in one step, with verified tool results.

### Limitations

- The agent depends on an external LLM provider and API availability.
- The quality of planning and tool selection depends partly on the LLM response.
- The current implementation primarily uses sequential execution.
- The project does not yet implement all possible planning strategies, such as hierarchical planning or search-based planning.
- Statistical conclusions depend on the validity and quality of the input data.
- The project is an educational prototype and has not been evaluated as a production statistical platform.

## Tool Selection Evidence (C/A)

StatAgent provides three meaningful statistical tools:

1. `binary_ab_test`
2. `continuous_ab_test`
3. `practical_significance`

The LLM selects tools according to the user's statistical task.

For binary conversion data, the agent can select the binary A/B test tool. For continuous measurements, it can select the continuous A/B test tool. When an observed effect needs business interpretation, it can use the practical significance tool.

The tools have separate input validation and return structured results.

This demonstrates tool selection based on task requirements rather than using one fixed operation for every request.

## State, Multi-step Trace, and Guardrails (A)

The project implements explicit execution state and an agent execution loop.

The agent can:

- Track the user's goal and execution progress.
- Store intermediate tool results.
- Select and execute tools.
- Replan after a failed tool call.
- Stop when the task is completed.
- Stop when the maximum execution step limit is reached.
- Stop after repeated failures.
- Return execution status and stopping information.

The implementation includes several guardrails:

- Tool permissions are enforced in code.
- Tool arguments are validated before execution.
- Unauthorized operations are rejected.
- Repeated failures trigger a stopping condition.
- Maximum execution steps prevent unlimited execution.
- Tool results are checked by the output verifier.
- The agent distinguishes completed, partial, failed, and unverified outcomes.

Security tests cover prompt injection, unauthorized tool use, repeated failures, and execution limits.

The statistical tools are read-oriented and do not perform consequential external actions. Therefore, human approval for external destructive actions is not applicable to the current tool set.

## Research Paper and Presentation (A)

### Selected research paper

**Title:** Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution

**Authors:** Subba Reddy Oota, Francisco Herrera, Jordi Cabot Sagrera, Marcos López de Prado, and Shadab Khan.

**Public release:** 29 September 2026.

**Link:** https://arxiv.org/abs/2609.38108

### Main contribution

The paper studies the gap between the plans declared by LLM agents and their actual execution.

It introduces Planning-as-Routing, where an LLM selects one of four planning modes:

- Predefined
- Sequential
- Hierarchical
- Search

A deterministic router then selects the corresponding executor.

### Connection to StatAgent

The paper is relevant because StatAgent also needs to select tools, execute actions in an appropriate order, use intermediate results, and stop safely.

StatAgent currently implements sequential tool execution, explicit execution state, and replanning after failures.

The paper provides a useful direction for future improvements, especially more specialized planning strategies.

### Presentation status

The paper has been selected and its technical contribution and relevance to StatAgent have been documented in `reports/paper-selection.md`.

The presentation file and completed presentation have not yet been verified. This section must be updated after preparing and delivering the required presentation.

## AI Assistance Disclosure

AI assistance was used during development to help understand programming concepts, review code, identify potential errors, improve documentation, and prepare tests.

The developer reviewed and executed the code, tested the application, and evaluated the results.

AI assistance was used as a development support tool. The project implementation, testing, and final verification were part of the developer's work.