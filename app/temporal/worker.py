from __future__ import annotations

import asyncio

from temporalio.client import Client
from temporalio.worker import Worker

from app.config import settings
from app.temporal.activities import run_langgraph_activity
from app.temporal.workflows import AgentWorkflow


async def main() -> None:
    client = await Client.connect(
        settings.temporal_server,
        namespace=settings.temporal_namespace,
    )

    worker = Worker(
        client,
        task_queue=settings.temporal_task_queue,
        workflows=[AgentWorkflow],
        activities=[run_langgraph_activity],
    )

    print(f"Worker listening on task queue: {settings.temporal_task_queue}")
    await worker.run()


if __name__ == "__main__":
    asyncio.run(main())
