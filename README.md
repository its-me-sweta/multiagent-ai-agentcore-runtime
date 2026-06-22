# Multi-Agent AWS Builder on Amazon Bedrock AgentCore Runtime

This sample shows a small multi-agent "AWS Builder" that turns a product idea into:

- an architecture plan
- an IaC outline
- a security review
- a deployment checklist
- a final build brief

The app is written as a code-based AgentCore Runtime agent. It runs locally without AWS in mock mode, and can be deployed to Amazon Bedrock AgentCore Runtime with the AgentCore CLI.

## Architecture

```mermaid
flowchart LR
    U["User prompt"] --> O["Orchestrator agent"]
    O --> A["Architect agent"]
    O --> I["IaC agent"]
    O --> S["Security agent"]
    O --> D["Deploy agent"]
    A --> F["Final response"]
    I --> F
    S --> F
    D --> F
```

## Local run

```bash
cd outputs/agentcore-multiagent-builder
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
python -m app.AWSBuilderAgent.local_test "Build a serverless order tracking app on AWS"
```

By default, the project uses deterministic mock responses. To call Amazon Bedrock, set:

```bash
export AWS_BUILDER_USE_BEDROCK=true
export AWS_REGION=us-east-1
export BEDROCK_MODEL_ID=us.anthropic.claude-sonnet-4-20250514
```

## Deploy with AgentCore Runtime

Install prerequisites:

```bash
npm install -g @aws/agentcore
aws configure
```

Create an AgentCore project, then copy this agent code into the generated app folder:

```bash
agentcore create \
  --name AWSBuilderAgent \
  --framework Strands \
  --model-provider Bedrock \
  --memory none \
  --build CodeZip
```

Replace the generated `app/AWSBuilderAgent` with this sample's `app/AWSBuilderAgent`, then run:

```bash
cd AWSBuilderAgent
agentcore dev
agentcore deploy --plan
agentcore deploy
agentcore invoke --prompt "Design a multi-agent AI support workflow on AWS"
agentcore logs --since 30m
```

## Files

- `app/AWSBuilderAgent/main.py` - AgentCore Runtime entrypoint
- `app/AWSBuilderAgent/agents.py` - multi-agent orchestration
- `app/AWSBuilderAgent/llm.py` - Bedrock/mock LLM adapter
- `app/AWSBuilderAgent/local_test.py` - local CLI test harness
- `blog/deploying-on-agentcore-runtime.md` - ready-to-post blog
- `workflow.md` - end-to-end build/deploy workflow

