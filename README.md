# StatAgent — AI Statistical A/B Testing Agent

StatAgent is a Python-based AI agent for statistical A/B testing. It uses an LLM to understand user requests, select appropriate statistical tools, execute analyses, verify tool results, and explain the findings.

## Features

- Binary A/B testing for conversion rates.
- Continuous A/B testing using Welch's t-test.
- Practical significance evaluation.
- LLM-based tool selection and execution.
- Multi-step planning and replanning.
- Execution state and stopping conditions.
- Tool permissions and argument validation.
- Output verification and execution traces.
- Automated Python tests for statistical calculations, agent behavior, and security.
- Interactive command-line interface.

## Technologies

- Python — main application and statistical tools.
- OpenAI API — language model integration.
- SciPy — statistical calculations.
- pytest — Python testing.
- Node.js — instructor-provided repository checks and starter tests.

## Requirements

- Python 3.10 or newer.
- An API key and a model supported by the OpenAI Python client.

## Installation

1. Clone the repository:

   `git clone https://github.com/darkhansairanbek/ai-agents-final.git`

2. Enter the project directory.

3. Create a virtual environment:

   `python -m venv .venv`

4. Activate it:

   `.venv\Scripts\Activate.ps1`

5. Install dependencies:

   `python -m pip install -r requirements.txt`

## Configuration

Create a local `.env` file based on `.env.example`.

Set `LLM_API_KEY` and `LLM_MODEL` inside that file.

Never commit `.env` or share your API key.

## Run

Start the application with:

`python -m src.main`

Type `exit` or `quit` to stop it.

## Tests

Run the StatAgent Python test suite:

`python -m pytest -v`

The Python tests cover statistical tools, agent state, replanning, output verification, permissions, and security.

The repository also contains JavaScript tests and scripts provided as part of the instructor's course infrastructure:

- `npm test` — runs the instructor-provided starter utility tests.
- `npm run validate` — checks repository reports.
- `npm run proposal` — checks the project proposal.
- `npm run report -- 10` — checks a weekly report.
- `npm run activity` — displays commit activity by semester week.
- `npm run grade` — previews the published grading formula.

These JavaScript scripts are separate from the main StatAgent implementation.

## Project Structure

- `src/agent.py` — agent orchestration.
- `src/agent_state.py` — execution state.
- `src/agent_tools.py` — statistical tool definitions.
- `src/permissions.py` — permission checks.
- `src/tool_dispatcher.py` — tool execution.
- `src/output_verifier.py` — result verification.
- `src/tools/` — statistical implementations.
- `src/main.py` — interactive command-line interface.
- `tests/test_*.py` — Python tests for StatAgent.
- `tests/starter.test.mjs` — instructor-provided JavaScript starter tests.
- `scripts/` — instructor-provided repository checks.
- `reports/` — project reports and paper selection.

## Security

Tool arguments are validated and permissions are checked before execution.

Agent execution is limited by a maximum step count. Tool outputs are verified before being used in the final answer.

API credentials must not be committed or included in execution traces.

## AI Assistance

AI assistance was used for limited explanations of technical concepts. The implementation, testing, and evaluation of the project are documented in this repository.