# Research Paper Selection — Semester Week 14 (A level)

## Title

Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution

## Authors

Subba Reddy Oota, Francisco Herrera, Jordi Cabot Sagrera, Marcos López de Prado, Shadab Khan.

## Original Public Release Date

29 September 2026.

## Paper Link

https://arxiv.org/abs/2609.38108

## Relevance and Technical Contribution

This paper studies whether LLM agents follow the plans they declare.

The authors identify the Plan Declaration–Execution Gap. It means that an agent may create a plan but fail to follow its structure during execution.

The paper introduces Planning-as-Routing. The LLM selects one of four planning modes:

- Predefined
- Sequential
- Hierarchical
- Search

A deterministic router sends the task to an executor that follows the selected planning mode.

The authors evaluate this approach using four benchmarks and three language models. They report that specialized executors can improve task execution compared with a general Plan+ReAct approach.

This paper is relevant to my StatAgent project because my agent also needs to select tools, execute actions in the correct order, use previous results, and stop safely.

My project currently implements sequential tool execution, execution state, and a maximum step limit. The paper provides ideas for improving planning and execution reliability.

## Figure, Algorithm, or Experiment to Explain

I will explain the Planning-as-Routing architecture.

The process has three main stages:

1. The LLM receives a task and selects a planning mode.
2. A deterministic router selects the corresponding executor.
3. The executor performs actions according to the selected planning structure.

The main idea is that generating a plan is not enough. An agent must also follow that plan during execution.

I will compare this architecture with my StatAgent implementation, where the LLM selects statistical tools and executes them sequentially while AgentState tracks the execution.

