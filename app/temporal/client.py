from __future__ import annotations

import argparse
import asyncio
import json
import uuid

from temporalio.client import Client

from app.config import settings
from app.models import AgentRequest
from app.temporal.workflows import AgentWorkflow


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the sample Temporal + LangGraph workflow.")
    parser.add_argument(
        "--prompt",
        default="Write a two-sentence summary of why durable workflows help LLM apps.",
        help="Prompt to send into the starter workflow.",
    )
    parser.add_argument(
        "--provider",
        choices=["openai", "gemini", "claude"],
        default=None,
        help="Optional provider override. Defaults to DEFAULT_PROVIDER from the environment.",
    )
    return parser.parse_args()


async def main() -> None:
    args = parse_args()

    client = await Client.connect(
        settings.temporal_server,
        namespace=settings.temporal_namespace,
    )

    request = AgentRequest(
        prompt=args.prompt,
        provider=args.provider,
    )

    result = await client.execute_workflow(
        AgentWorkflow.run,
        request.model_dump(mode="json"),
        id=f"agent-run-{uuid.uuid4()}",
        task_queue=settings.temporal_task_queue,
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
