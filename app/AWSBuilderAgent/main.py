from __future__ import annotations

from .agents import AWSBuilderOrchestrator

try:
    from bedrock_agentcore.runtime import BedrockAgentCoreApp
except Exception:  # Allows local import without the AgentCore SDK installed.
    BedrockAgentCoreApp = None


orchestrator = AWSBuilderOrchestrator()


def handle_request(payload: dict) -> dict:
    prompt = payload.get("prompt") or payload.get("inputText") or payload.get("message")
    if not prompt:
        prompt = "Design a production-ready agentic AI workflow on AWS."
    return orchestrator.run(str(prompt))


if BedrockAgentCoreApp:
    app = BedrockAgentCoreApp()

    @app.entrypoint
    def invoke(payload: dict) -> dict:
        return handle_request(payload)

    if __name__ == "__main__":
        app.run()
else:
    app = None

