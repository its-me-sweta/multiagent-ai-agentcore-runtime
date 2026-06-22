from __future__ import annotations

import json
import os
from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str


class BuilderLLM:
    """Small adapter that can run in deterministic mock mode or call Bedrock."""

    def __init__(self) -> None:
        self.use_bedrock = os.getenv("AWS_BUILDER_USE_BEDROCK", "false").lower() == "true"
        self.region = os.getenv("AWS_REGION", "us-east-1")
        self.model_id = os.getenv("BEDROCK_MODEL_ID", "us.anthropic.claude-sonnet-4-20250514")

    def complete(self, role: str, task: str, context: str) -> LLMResponse:
        if not self.use_bedrock:
            return LLMResponse(text=self._mock(role, task, context))
        return LLMResponse(text=self._bedrock(role, task, context))

    def _bedrock(self, role: str, task: str, context: str) -> str:
        import boto3

        client = boto3.client("bedrock-runtime", region_name=self.region)
        prompt = (
            f"You are the {role} in a multi-agent AWS builder workflow.\n"
            f"Task: {task}\n"
            f"Context:\n{context}\n\n"
            "Return concise, implementation-ready Markdown."
        )
        body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 900,
            "temperature": 0.2,
            "messages": [{"role": "user", "content": [{"type": "text", "text": prompt}]}],
        }
        response = client.invoke_model(modelId=self.model_id, body=json.dumps(body))
        payload = json.loads(response["body"].read())
        return payload["content"][0]["text"]

    def _mock(self, role: str, task: str, context: str) -> str:
        if role == "Architect":
            return (
                "### Architecture\n"
                "- Use Amazon API Gateway for public HTTPS entry.\n"
                "- Use AWS Lambda for workflow handlers.\n"
                "- Store operational state in Amazon DynamoDB.\n"
                "- Use Amazon Bedrock for LLM calls and AgentCore Runtime for the agent host.\n"
                "- Emit structured logs and traces to Amazon CloudWatch.\n"
            )
        if role == "IaC Engineer":
            return (
                "### IaC Outline\n"
                "- Create a CDK stack for API Gateway, Lambda, DynamoDB, IAM, and CloudWatch alarms.\n"
                "- Use least-privilege IAM policies scoped to table, log group, and Bedrock model ARNs.\n"
                "- Keep app configuration in environment variables, not source code.\n"
            )
        if role == "Security Reviewer":
            return (
                "### Security Review\n"
                "- Require authenticated access before invoking business tools.\n"
                "- Validate and size-limit user input.\n"
                "- Avoid logging secrets or raw customer data.\n"
                "- Add CloudWatch alarms for errors, throttles, and unusual invocation volume.\n"
            )
        if role == "Deployment Lead":
            return (
                "### Deployment Checklist\n"
                "- Run local tests with `agentcore dev`.\n"
                "- Preview changes with `agentcore deploy --plan`.\n"
                "- Deploy with `agentcore deploy`.\n"
                "- Smoke test with `agentcore invoke`.\n"
                "- Review logs and traces before announcing the release.\n"
            )
        return f"### {role}\n- Task: {task}\n- Context received: {context[:500]}"

