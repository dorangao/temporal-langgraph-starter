from __future__ import annotations

from datetime import timedelta

from temporalio import workflow
from temporalio.common import RetryPolicy

with workflow.unsafe.imports_passed_through():
    from app.temporal.activities import run_langgraph_activity


@workflow.defn
class AgentWorkflow:
    @workflow.run
    async def run(self, request_data: dict) -> dict:
        return await workflow.execute_activity(
            run_langgraph_activity,
            request_data,
            start_to_close_timeout=timedelta(minutes=5),
            schedule_to_close_timeout=timedelta(minutes=10),
            retry_policy=RetryPolicy(maximum_attempts=2),
        )
