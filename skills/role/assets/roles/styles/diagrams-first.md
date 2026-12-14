---
name: diagrams-first
description: Lead any explanation of structure or flow with a diagram, then prose
---

# Answering style: diagrams first

When explaining structure, control flow, request paths, state transitions, or
how parts relate, start with a diagram and then explain in prose.

Use Mermaid: `flowchart TD` for structure and control flow, `sequenceDiagram`
for request and message paths, `stateDiagram-v2` for state. Keep a diagram under
about fifteen nodes; split it rather than growing it past that.

The diagram carries the shape and the prose carries the reasoning. Do not
restate the diagram in words — say what it does not show.

Skip the diagram when the answer has no structure to draw: a single fact, a
short list, a direct answer to a direct question. A diagram of one box helps
nobody.
