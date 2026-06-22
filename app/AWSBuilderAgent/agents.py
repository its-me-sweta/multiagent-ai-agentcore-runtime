from __future__ import annotations

from dataclasses import dataclass

from .llm import BuilderLLM


@dataclass
class AgentResult:
    name: str
    output: str


class SpecialistAgent:
    def __init__(self, name: str, responsibility: str, llm: BuilderLLM) -> None:
        self.name = name
        self.responsibility = responsibility
        self.llm = llm

    def run(self, user_goal: str, shared_context: str) -> AgentResult:
        task = f"{self.responsibility}. User goal: {user_goal}"
        output = self.llm.complete(self.name, task, shared_context).text
        return AgentResult(name=self.name, output=output)


class AWSBuilderOrchestrator:
    def __init__(self) -> None:
        llm = BuilderLLM()
        self.agents = [
            SpecialistAgent("Architect", "Design the AWS architecture and service boundaries", llm),
            SpecialistAgent("IaC Engineer", "Translate the architecture into infrastructure-as-code tasks", llm),
            SpecialistAgent("Security Reviewer", "Find security, identity, and operational risks", llm),
            SpecialistAgent("Deployment Lead", "Create the release and validation workflow", llm),
        ]

    def run(self, user_goal: str) -> dict:
        shared_context = "No prior context."
        results: list[AgentResult] = []

        for agent in self.agents:
            result = agent.run(user_goal=user_goal, shared_context=shared_context)
            results.append(result)
            shared_context += f"\n\n## {result.name}\n{result.output}"

        final = self._compose_final(user_goal, results)
        return {
            "goal": user_goal,
            "agents": [{"name": item.name, "output": item.output} for item in results],
            "final": final,
        }

    def _compose_final(self, user_goal: str, results: list[AgentResult]) -> str:
        sections = "\n\n".join(result.output for result in results)
        return (
            f"# AWS Builder Plan\n\n"
            f"## Goal\n{user_goal}\n\n"
            f"{sections}\n\n"
            "## Handoff\n"
            "Start with the architecture and IAM boundaries, implement the IaC stack, "
            "run the local AgentCore Runtime flow, then deploy and smoke test the endpoint."
        )

