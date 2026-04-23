# temporal-langgraph-starter

A minimal Python starter that keeps:

- Temporal responsible for durable orchestration
- Activities responsible for nondeterministic boundaries
- LangGraph responsible for local control flow
- provider adapters responsible for SDK-specific model calls

## Architecture

```text
client request
  -> Temporal Workflow
    -> Activity
      -> LangGraph runner
        -> provider adapter
          -> OpenAI | Gemini | Claude
```

## Project layout

```text
app/
  config.py
  models.py
  providers/
  graph/
  temporal/
scripts/
  start-local.sh
  stop-local.sh
  run-worker.sh
  run-client.sh
tests/
```

## Prerequisites

- Python 3.11+
- `uv`
- Docker with Compose
- At least one provider API key

## Quick start

1. Copy the environment template and add an API key:

   ```bash
   cp .env.example .env
   ```

2. Install dependencies:

   ```bash
   UV_CACHE_DIR=/tmp/uv-cache uv sync --extra dev
   ```

3. Start Temporal locally:

   ```bash
   ./scripts/start-local.sh
   ```

4. Start the worker in a separate terminal:

   ```bash
   ./scripts/run-worker.sh
   ```

5. Run the sample client:

   ```bash
   ./scripts/run-client.sh --provider openai
   ```

Temporal gRPC will be available at `localhost:7233` and the Web UI at `http://localhost:8233`.

## Useful commands

Run the tests:

```bash
UV_CACHE_DIR=/tmp/uv-cache uv run pytest -q
```

Stop the local Temporal stack:

```bash
./scripts/stop-local.sh
```

## Notes

- This starter intentionally keeps the graph simple so the boundary stays obvious.
- The local Docker setup uses the maintained `temporalio/temporal` development server image instead of the older `auto-setup` image.
- The repo favors current SDK ergonomics over strict 1:1 fidelity with the article snippets.
