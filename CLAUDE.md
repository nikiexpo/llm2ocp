# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**llm2control** translates natural-language maneuver descriptions into optimal control actions. Claude (via OpenRouter's OpenAI-compatible API) interprets a user prompt using tool/function calling and returns structured MPC parameters (target position, cost weights, simulation time), which are then fed into a convex MPC solver to execute the maneuver.

## Build & Run

This is a Poetry project requiring **Python >= 3.14**.

```bash
poetry install          # install dependencies
poetry run python src/llm2control/main.py   # run the main pipeline
```

No tests, linting, or formatting tooling is configured yet.

## Architecture

The pipeline flows linearly: **natural language → Claude tool call → parsed parameters → MPC control loop**.

- `src/llm2control/agent.py` — `ClaudeAgent` calls Claude via OpenRouter (OpenAI-compatible API) with a forced function call (`translation_skill`) that returns `{target, weights: {Q, R}, sim_time}`. The tool schema constrains Claude's output to valid MPC parameters.
- `src/llm2control/parser.py` — `ManeuverParser.parse()` validates the tool-call JSON and extracts numpy arrays for target/weights, with a default `v_max=2.0` safety constraint.
- `src/llm2control/mpc.py` — `MPCSolver` implements a receding-horizon MPC over a linear double-integrator model (`[pos, vel]` state). Uses CVXPY with the OSQP solver. Horizon defaults to 15 steps, dt=0.1s.
- `src/llm2control/main.py` — Orchestrator: instantiates agent and solver, gets a plan, runs the closed-loop simulation.

## Known Issues

- `mpc.py` uses `np` without importing numpy.
- `main.py` uses bare imports (`import mpc`) instead of package-relative imports, so it only works when run from `src/llm2control/` directly.
