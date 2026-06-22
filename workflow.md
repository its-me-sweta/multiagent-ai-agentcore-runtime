# Full Workflow: Multi-Agent AWS Builder on AgentCore Runtime

## 1. Prerequisites

- AWS account and configured AWS credentials
- Node.js 20+
- npm
- Python 3.10+
- Amazon Bedrock model access in your target AWS Region
- IAM permissions for AgentCore, Bedrock, CloudWatch, and CDK bootstrap roles

## 2. Install AgentCore CLI

```bash
npm install -g @aws/agentcore
agentcore --version
```

## 3. Create the AgentCore project

```bash
agentcore create \
  --name AWSBuilderAgent \
  --framework Strands \
  --model-provider Bedrock \
  --memory none \
  --build CodeZip
```

The generated project contains:

```text
AWSBuilderAgent/
├── agentcore/
│   ├── agentcore.json
│   ├── aws-targets.json
│   └── cdk/
└── app/
    └── AWSBuilderAgent/
        ├── main.py
        └── pyproject.toml
```

## 4. Add the multi-agent code

Replace the generated `app/AWSBuilderAgent` folder with this sample's folder. The key runtime contract is in `main.py`:

```python
app = BedrockAgentCoreApp()

@app.entrypoint
def invoke(payload: dict) -> dict:
    return handle_request(payload)
```

## 5. Test locally

```bash
agentcore dev
```

In another terminal:

```bash
agentcore invoke --prompt "Build a SaaS onboarding workflow on AWS"
```

## 6. Preview deployment

```bash
agentcore deploy --plan
```

Review IAM, runtime, logging, and endpoint changes before deploying.

## 7. Deploy

```bash
agentcore deploy
agentcore status
```

AgentCore packages the code, provisions AWS resources using CDK, creates the Runtime endpoint, and configures CloudWatch logging and observability.

## 8. Invoke the deployed runtime

```bash
agentcore invoke --prompt "Design an event-driven ecommerce workflow with agents"
```

## 9. Observe

```bash
agentcore logs --since 30m
agentcore traces list
```

Check the orchestrator flow, specialist outputs, latency, model calls, and errors.

## 10. Iterate

1. Change the specialist prompts or add tools.
2. Run `agentcore dev`.
3. Smoke test locally.
4. Run `agentcore deploy --plan`.
5. Deploy.
6. Invoke and inspect logs.

## 11. Cleanup

```bash
agentcore remove all
agentcore deploy
```

