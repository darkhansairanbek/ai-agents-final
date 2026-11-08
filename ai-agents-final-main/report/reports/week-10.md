# Semester Week 10 Progress Report

## Completed Work

- Read the course README and the A-level requirements (autonomous agent, guardrails, 12 tests, paper presentation).
- Compared several project ideas and chose the topic: StatAgent, an autonomous agent for hypothesis testing and A/B-test analysis. I chose it because it is close to my future work as a data analyst and uses my mathematics background.
- Chose difficulty level A.
- Wrote `reports/proposal.md`: problem statement, target users, expected functionality, function specifications, four LLM-callable tools, model and adapter approach, architecture and guardrails, example requests, evaluation plan with 12 tests, and milestones for Weeks 10-17.
- Planned the test data: seeded synthetic datasets with known properties, so expected results are known in advance.

## Important Commits

- Commit hash: to be added after I push the proposal and this report.
- Description: add `reports/proposal.md` and `reports/week-10.md` for StatAgent.
- Link: to be added with the commit hash.

## Current Functionality

There is no running code yet. The deliverable of this week is the proposal: it defines the tools (`describe_data`, `check_assumptions`, `run_hypothesis_test`, `write_report`), the agent loop and the guardrails that will be implemented in later weeks.

## Problems Encountered

- It was hard to choose a topic that is useful for my profession, fits the A-level requirements and is realistic within the time. My first idea was based on SQL, which I do not know well enough to explain fully in a defence.
- It was not obvious how an agent can decide that a statistical conclusion is unreliable without guessing.

## Solutions

- I chose a topic where tools are written in Python with pandas and scipy and where I can explain the statistics myself, and I dropped the SQL-based idea.
- I decided that reliability is determined by deterministic checks in code (sample size, Shapiro-Wilk, Levene, outlier share), and the LLM only chooses which tool to call and how to react to the results. Numbers in the final report are verified against stored tool results.

## What I Learned

- What the A level requires beyond a simple tool-calling agent: explicit state, planning and replanning, execution limits, stopping conditions, tracing, and output verification.
- Why guardrails must be enforced in application code (permissions, validation, approval) and not only in prompts, and what prompt injection through untrusted content looks like.
- Why test assumptions matter: for example, a t-test on strongly non-normal or tiny samples can give a misleading result, so the agent should check assumptions before choosing a test.

## Next Week

Week 11: set up the development environment and the repository structure, implement the LLM adapter (with an injectable mock client), make the first working request, add a basic README and the `.env` configuration, and commit working code.
