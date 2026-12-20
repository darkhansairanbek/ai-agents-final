# StatAgent — AI Statistical A/B Testing Agent

## 1. Project Description

StatAgent is an AI-powered agent for statistical A/B testing.

The application helps users analyze experiments by comparing two groups, checking statistical significance, and evaluating practical significance.

The agent receives a request in natural language, selects the appropriate statistical tools, executes calculations, verifies the results, and provides an explanation.

## 2. Main Features

- **Binary A/B Testing:** Compares conversion rates between two groups.
- **Continuous A/B Testing:** Compares the means of two groups using Welch's t-test.
- **Practical Significance:** Checks whether an observed effect reaches a predefined practical threshold.
- **LLM Tool Selection:** Selects statistical tools based on the user's request.
- **Multi-Step Execution:** Supports planning, tool execution, and replanning.
- **Agent State Management:** Tracks execution steps, results, errors, and status.
- **Tool Permissions:** Restricts execution to authorized statistical tools.
- **Argument Validation:** Checks tool arguments before execution.
- **Output Verification:** Checks the structure and consistency of tool results.
- **Execution Tracing:** Records information about tool execution.

## 3. Technologies

The project uses the following technologies:

- Python — main programming language.
- OpenAI API — language model integration.
- SciPy — statistical calculations.
- pytest — Python automated testing.
- Node.js — repository validation and automated checks.

## 4. Requirements

Before running the application, install:

- Python 3.10 or newer.
- Node.js 22 or newer for repository checks.
- An API key supported by the OpenAI Python client.

## 5. Installation

Clone the repository:

```bash
git clone https://github.com/darkhansairanbek/ai-agents-final.git
```

Open the project directory:

```bash
cd ai-agents-final
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

## 6. Configuration

Create a `.env` file using `.env.example` as a template.

Configure the required environment variables:

- `LLM_API_KEY` — API key for model access.
- `LLM_MODEL` — model name.

Keep your API key private. Do not commit the `.env` file to GitHub.

## 7. How to Run

Start the application with:

```bash
python -m src.main
```

The application opens an interactive command-line interface.

Enter a request describing the statistical analysis you want to perform.

To stop the application, type:

```text
exit
```

or

```text
quit
```

## 8. Example Request

```text
Analyze an A/B test for an online store.

Compare the conversion rates of two groups.
Check whether the difference is statistically significant.
Evaluate practical significance.
Explain the results and provide a conclusion.
```

## 9. Testing

Run the Python test suite:

```bash
python -m pytest -v
```

Run the repository checks:

```bash
npm test
npm run validate
```

These commands help check statistical functions, agent behavior, security controls, and repository requirements.

## 10. Project Architecture

The project is organized into several components.

| File or Directory | Purpose |
|---|---|
| `src/agent.py` | Main agent orchestration and execution workflow. |
| `src/agent_state.py` | Stores the agent's execution state. |
| `src/agent_tools.py` | Defines the tools available to the language model. |
| `src/permissions.py` | Controls which tools can be executed. |
| `src/tool_dispatcher.py` | Validates and executes tool calls. |
| `src/output_verifier.py` | Checks the structure and consistency of results. |
| `src/tools/` | Contains statistical calculation functions. |
| `src/main.py` | Starts the interactive command-line application. |
| `tests/` | Contains automated tests. |
| `reports/` | Contains weekly reports and project documentation. |

## 11. Agent Workflow

The application follows this workflow:

1. The user enters a statistical analysis request.
2. The language model interprets the request.
3. The agent selects an appropriate statistical tool.
4. The tool dispatcher checks permissions and validates arguments.
5. The statistical function performs the calculation.
6. The output verifier checks the returned result.
7. The agent continues or replans if another step is needed.
8. The application provides the final explanation to the user.

Execution is limited by predefined step and failure limits.

## 12. Security and Reliability

StatAgent includes several mechanisms to improve reliability:

- Tool permissions prevent unauthorized tool execution.
- Argument validation checks inputs before execution.
- Output verification checks returned statistical results.
- Execution limits prevent unlimited agent loops.
- Failure handling allows the agent to respond to unsuccessful tool calls.
- Execution traces record validated tool arguments.

API credentials are stored in environment variables and are not included in execution traces.

## 13. AI Assistance Disclosure

AI assistance was used during development for programming support, debugging, code explanations, and documentation. The project implementation was reviewed and tested by the student.

The student is responsible for understanding the code, explaining the architecture, and demonstrating the application's functionality.

## 14. Project Repository

GitHub: https://github.com/darkhansairanbek/ai-agents-final

---

# Original CSS 4007 Course Instructions

The original instructor-provided course instructions are preserved below.