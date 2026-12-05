# Semester Week 14 Progress Report

## Completed Work

- Added `src/agent_state.py` to track the agent's execution state.
- Added tracking for the user goal, execution steps, tool calls, tool results, errors, and stopping reason.
- Updated `src/agent.py` to use AgentState.
- Added sequential tool execution and a maximum execution step limit.
- Added execution tracing for every tool call and result.
- Added 6 tests for AgentState.
- Tested a real multi-step agent task using two statistical tools.

## Important Commits

- Week 13 implementation and report were committed previously.
- Week 14 changes are prepared and will be committed after verification.

## Current Functionality

StatAgent can:
- Select statistical tools using an LLM.
- Execute multiple tools sequentially.
- Use previous tool results in the next step.
- Track execution state and tool results.
- Record errors and execution traces.
- Stop after reaching the maximum number of steps.
- Return both the final answer and execution state.

## Problems Encountered

- The agent previously did not explicitly store its execution state.
- It was difficult to inspect which tools were called and why execution stopped.

## Solutions

- Created the AgentState class.
- Added tool call and result tracking.
- Added execution trace events.
- Added a maximum step stopping condition.

## What I Learned

I learned how an AI agent maintains state during execution, how sequential tool calling works, and why execution limits are important for reliability.

## Next Week

- Improve reliability and guardrails.
- Test unauthorized tool calls and invalid inputs.
- Add recovery behavior for tool failures.
- Improve execution tracing.
- Prepare additional guardrail tests.
