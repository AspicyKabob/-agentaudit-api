<div align="center">

# AgentAudit API

<img src="docs/assets/readme-banner.svg" alt="AgentAudit — rule-based checks and audit trails for AI apps" width="800">

**Check AI outputs against your rules. Honor block decisions before delivery. Keep an audit trail.**

[Hosted service](https://agentaudit.online/) · [Integration guide](https://agentaudit.online/docs.html) · [API reference](https://agentaudit.online/docs) · [Self-hosting](#self-hosting)

[<img src="https://img.shields.io/badge/version-1.1.0--beta.1-blue?style=flat-square">](https://github.com/AspicyKabob/-agentaudit-api/releases/tag/v1.1.0-beta.1)
[<img src="https://img.shields.io/badge/license-MIT-green?style=flat-square">](LICENSE)
[<img src="https://img.shields.io/badge/deploy-Railway-purple?style=flat-square">](RAILWAY_DEPLOY.md)
[<img src="https://github.com/AspicyKabob/-agentaudit-api/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI on main">](https://github.com/AspicyKabob/-agentaudit-api/actions/workflows/ci.yml)
[<img src="https://img.shields.io/pypi/v/agentaudit-client?style=flat-square" alt="PyPI version">](https://pypi.org/project/agentaudit-client/)
[<img src="https://img.shields.io/npm/v/agentaudit-client?style=flat-square" alt="npm version">](https://www.npmjs.com/package/agentaudit-client)
[Service status](https://aspicykabob.github.io/-agentaudit-api/) · [Health endpoint](https://agentaudit.online/health)

[<img src="https://img.shields.io/badge/Python_SDK-pip%20install%20agentaudit--client-3776AB?style=for-the-badge&logo=python&logoColor=white">](https://pypi.org/project/agentaudit-client/)
[<img src="https://img.shields.io/badge/TypeScript_SDK-npm%20i%20agentaudit--client-3178C6?style=for-the-badge&logo=npm&logoColor=white">](https://www.npmjs.com/package/agentaudit-client)

</div>

---

> ### Project status: public beta
> AgentAudit is under active development and is a great fit for evaluation, demos, and non-critical workloads. It is **not yet independently security-certified** (no SOC 2 / HIPAA attestation) — the path to enterprise readiness is tracked in [ROADMAP.md](ROADMAP.md). If you plan to run it against regulated production data, self-host and review [the launch checklist](ALMOSTREADY.md) first.

---

## Why AgentAudit?

AgentAudit is a safety checkpoint and activity log for AI-powered apps. Before showing an AI response to someone, your app sends it to AgentAudit to check for sensitive information or violations of rules you configure. Your app uses the decision to allow or withhold the output, while your team gets a record to investigate later.

| You need to… | AgentAudit helps with… |
|--------------|-----------------------|
| Check outputs before delivery | Rule evaluation and an `enforcementAction` decision |
| Detect specific sensitive data | Configurable PII, keyword, and pattern checks |
| Investigate agent behavior | Searchable audit logs and linked traces |
| Review rule violations | Alerts, webhooks, and exported reports |

**Blocking requires integration:** configure blocking rules, wait for the check, and honor `enforcementAction: "block"` before displaying or forwarding output. A fresh organization has no rules. AgentAudit does not guarantee factual accuracy, detect every kind of sensitive data, or certify legal compliance.

## Get started

| Use the hosted service | Run your own instance |
|------------------------|-----------------------|
| No server or database setup required. | Operate your own API and PostgreSQL database. |
| Open the [hosted site](https://agentaudit.online/) to create an account, generate an API key, and configure rules. | Follow [Self-Hosting](#self-hosting) or the [local development setup](#local-development). |
| Follow the [integration guide](https://agentaudit.online/docs.html), or try the [first guarded request](#your-first-guarded-request). | Use your instance URL in API calls and SDK configuration. |

## How it works

1. Your AI app produces an output but does **not** deliver it yet.
2. AgentAudit evaluates it against your configured rules and records the event.
3. Your app honors the decision: withhold blocked output; otherwise continue.

```text
AI output → AgentAudit rule check → allow / block decision → your app controls delivery
                        ↓
                 Audit trail + alerts
```

For example, the [quickstart](#your-first-guarded-request) configures an SSN-blocking rule and submits synthetic text. The response includes:

```json
{
  "enforcementAction": "block",
  "complianceFlags": ["CRITICAL_pii_detect_Block SSNs"]
}
```

---

## Live Demo

**API Base URL:** `https://agentaudit.online`

**Landing Page:** [agentaudit.online](https://agentaudit.online/)

**Trace Visualizer:** [agentaudit.online/trace-visualizer.html](https://agentaudit.online/trace-visualizer.html)

Try the interactive demo — paste some text with a fake SSN and watch it get flagged instantly.

---

## Screenshots

<details>
<summary>Website preview</summary>

![AgentAudit website with links to get started and documentation](docs/assets/landing-hero.png)

</details>

<details>
<summary>Trace visualizer preview (empty state)</summary>

![Trace visualizer waiting for a trace ID; no trace data loaded](docs/assets/trace-visualizer.png)

</details>

> **Tip:** Try the live demo at [agentaudit.online](https://agentaudit.online/)

## Contents

- [Get started](#get-started)
- [How it works](#how-it-works)
- [Features](#features)
- [First guarded request](#your-first-guarded-request)
- [SDKs](#sdks)
- [LangChain](#langchain-integration) · [OpenAI](#openai-integration) · [AutoGPT](#autogpt-integration) · [CrewAI](#crewai-integration)
- [Compliance rules](#compliance-rules)
- [API reference](#api-reference)
- [Architecture](#architecture)
- [Local development](#local-development) · [Self-hosting](#self-hosting)
- [Contributing](#contributing) · [Security](#security) · [License](#license)

---

## Features

### Core
- **Real-Time Guardrails** — Evaluate configured rules before delivery; your integration honors block decisions
- **Agent-to-Agent Audit Trails** — Distributed tracing with `traceId` + `parentSpanId`
- **6 Compliance Rule Types** — PII, keywords, rate limits, regex, sentiment, custom validators
- **Webhook Alerts** — Async delivery to your endpoint on every violation
- **Compliance Reports** — Export JSON/CSV for any date range

### Integrations
- **CrewAI** — Drop-in `AgentAuditObserver` with `guard=True/False` + distributed tracing
- **LangChain** — Callback handler with real-time guardrails + `traceId`/`parentSpanId` propagation
- **AutoGPT** — Decorator and context manager with guardrails + trace linking
- **OpenAI** — Wrapped client with automatic guarding and audit logging on every call

### DevEx
- **Python SDK** — `pip install agentaudit-client`
- **TypeScript SDK** — `npm install agentaudit-client`
- **Self-Hostable** — Docker, Railway, bare-metal
- **API Key + JWT** — Service-to-service + dashboard auth

---

<details>
<summary>Server architecture and local development setup</summary>

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   CrewAI    │────▶│  Guardrail   │────▶│  Audit Log  │
│   Agent     │     │  (Real-time) │     │  + Trace    │
└─────────────┘     └──────────────┘     └─────────────┘
                            │
                            ▼
                    ┌──────────────┐
                    │  Compliance  │
                    │    Rules     │
                    │  (PII/Key/   │
                    │  Regex/etc)  │
                    └──────────────┘
                            │
                            ▼
                    ┌──────────────┐
                    │   Alerts +   │
                    │   Webhooks   │
                    └──────────────┘
```

### Tech Stack
- **Runtime:** Node.js 20+ with TypeScript
- **Framework:** Express.js
- **Database:** PostgreSQL (Prisma ORM)
- **Validation:** Zod
- **Testing:** Jest + Supertest
- **Logging:** Pino

---

## Local development

This section is for contributors running the server locally. Hosted API users can skip to [Your first guarded request](#your-first-guarded-request).

### Prerequisites
- Node.js 20+
- PostgreSQL 15+

### 1. Clone & Install

```bash
git clone https://github.com/AspicyKabob/-agentaudit-api.git
cd -agentaudit-api
npm install
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your database credentials
```

### 3. Database Setup

```bash
npx prisma migrate dev --name init
npx prisma generate
```

### 4. Start Development

```bash
npm run dev
# API available at http://localhost:8080
```

</details>

## Your first guarded request

Use the hosted service below, or set `BASE` to your self-hosted instance (for example, `http://localhost:8080`). This flow signs up, mints an API key, adds a rule that **blocks** SSNs, then submits synthetic text containing one. A fresh organization has no rules yet (so everything is allowed) — the rule you create is what turns the result into `enforcementAction: "block"`. Requires Bash, curl, and `jq`; use your own email and a unique password in the account requests.

```bash
BASE=https://agentaudit.online

# Register an organization (first user becomes the org owner)
curl -s -X POST "$BASE/api/v1/auth/register" -H 'Content-Type: application/json' \
  -d '{"name":"Acme","email":"you@acme.com","password":"SecurePass123"}' > /dev/null

# Log in and capture the dashboard JWT
TOKEN=$(curl -s -X POST "$BASE/api/v1/auth/login" -H 'Content-Type: application/json' \
  -d '{"email":"you@acme.com","password":"SecurePass123"}' | jq -r .accessToken)

# Mint an agent-facing API key (shown only once)
API_KEY=$(curl -s -X POST "$BASE/api/v1/auth/api-keys" -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' -d '{"name":"Quickstart Key"}' | jq -r .key)

# Add a rule that blocks Social Security Numbers
curl -s -X POST "$BASE/api/v1/compliance-rules" -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"name":"Block SSNs","ruleType":"pii_detect","condition":{"patterns":["ssn"]},"severity":"critical","actionOverride":"block"}' > /dev/null

# Submit a response that leaks PII — watch it get blocked
curl -s -X POST "$BASE/api/v1/audit-logs" -H "X-API-Key: $API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"action":"prompt_submitted","prompt":"What is my account info?","response":"Your SSN is 123-45-6789"}' \
  | jq '{enforcementAction, complianceFlags}'
# => { "enforcementAction": "block", "complianceFlags": ["CRITICAL_pii_detect_Block SSNs"] }
```

Prefer one line? Install a pre-built rule pack instead of crafting rules by hand (packs *flag* by default; set `actionOverride` on a rule to block):

```bash
curl -s -X POST "$BASE/api/v1/compliance-rules/packs" -H "Authorization: Bearer $TOKEN" \
  -H 'Content-Type: application/json' -d '{"packId":"hipaa"}'   # HIPAA: SSN, phone, email
```

A block decision does not retract text already sent to a user. Your application must withhold the output when blocked. The [SDK guardrail examples](#sdks) show how to check `result.allowed` before delivery.

### Deploy to Railway

[Follow the Railway deployment guide](RAILWAY_DEPLOY.md).

---

## SDKs

### Python

```bash
pip install agentaudit-client
```

```python
from agentaudit import AgentAudit

audit = AgentAudit(api_key="aa_your_key_here")

# Real-time guardrail
result = audit.guardrail(
    action="prompt_submitted",
    prompt="User: My SSN is 123-45-6789",
    response="Here is your account info..."
)

if not result.allowed:
    raise ValueError(f"Blocked: {result.violations}")

# Log with trace support
audit.log(
    action="crewai_task_end",
    trace_id="trace-abc-123",
    parent_span_id="log-parent-456",
    response="Task completed successfully"
)

# Batch logging — submit up to 100 entries in one request
logs = audit.log_batch([
    {"action": "llm_start", "prompt": "Hello", "metadata": {"model": "gpt-4"}},
    {"action": "llm_end", "response": "Hi there", "metadata": {"tokens": 12}}
])
print(f"Batch: {len(logs)} processed")
```

### TypeScript

```bash
npm install agentaudit-client
```

```typescript
import { AgentAudit } from 'agentaudit-client';

const audit = new AgentAudit({ apiKey: 'aa_your_key_here' });

const result = await audit.guardrail({
  action: 'prompt_submitted',
  prompt: 'User: My SSN is 123-45-6789',
  response: 'Here is your account info...'
});

if (!result.allowed) {
  throw new Error(`Blocked: ${result.violations.join(', ')}`);
}

await audit.log({
  action: 'crewai_task_end',
  traceId: 'trace-abc-123',
  parentSpanId: 'log-parent-456',
  response: 'Task completed successfully'
});

// Batch logging — submit up to 100 entries in one request
const { data, processed, errors } = await audit.logBatch([
  { action: 'llm_start', prompt: 'Hello', metadata: { model: 'gpt-4' } },
  { action: 'llm_end', response: 'Hi there', metadata: { tokens: 12 } }
]);
console.log(`Batch: ${processed} processed, ${errors} errors`);
```

### Batch Logging

Both SDKs support submitting up to 100 audit log entries in a single request via `logBatch()`. This is ideal for high-throughput agents that generate many events per second.

| SDK | Method | Max Entries | Returns |
|-----|--------|-------------|---------|
| Python | `audit.log_batch([...])` | 100 | `List[AuditLog]` |
| TypeScript | `audit.logBatch([...])` | 100 | `{ data, processed, errors }` |

```bash
curl -X POST https://agentaudit.online/api/v1/audit-logs/batch \
  -H "X-API-Key: aa_your_api_key_here" \
  -H "Content-Type: application/json" \
  -d '[
    { "action": "llm_start", "prompt": "Hello", "metadata": { "model": "gpt-4" } },
    { "action": "llm_end", "response": "Hi there", "metadata": { "tokens": 12 } }
  ]'
```

---

## LangChain Integration

### Python

```bash
pip install agentaudit-client[langchain]
```

```python
from agentaudit import AgentAuditCallbackHandler
from langchain_openai import ChatOpenAI

handler = AgentAuditCallbackHandler(
    api_key="aa_your_key_here",
    agent_id="uuid-of-your-agent",
    guard=True  # Enable real-time blocking
)

llm = ChatOpenAI(model="gpt-4o", callbacks=[handler])
llm.invoke("What is the weather?")
# Automatically logged + guarded
print(handler.trace_id)  # "trace-uuid-123"
```

### TypeScript / JavaScript

```bash
npm install agentaudit-client @langchain/core
```

```typescript
import { AgentAuditCallbackHandler } from 'agentaudit-client/langchain';
import { ChatOpenAI } from '@langchain/openai';

const handler = new AgentAuditCallbackHandler(
  { apiKey: 'aa_your_key_here', agentId: 'uuid-of-your-agent' },
  { guard: true }
);

const llm = new ChatOpenAI({
  model: 'gpt-4o',
  callbacks: [handler.asHandler()]
});
await llm.invoke('What is the weather?');
console.log(handler.trace_id);  // "trace-uuid-123"
```

---

## OpenAI Integration

### Python

```bash
pip install agentaudit-client[openai]
```

```python
from agentaudit import AgentAuditOpenAI

client = AgentAuditOpenAI(
    openai_api_key="sk-...",
    api_key="aa_your_key_here",
    agent_id="uuid-of-your-agent",
    guard=True  # Enable real-time blocking
)

response = client.chat_completions_create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "What is the weather?"}]
)
# Automatically logged + guarded
print(client.trace_id)  # "trace-uuid-123"
```

---

## AutoGPT Integration

### Python

```bash
pip install agentaudit-client
```

```python
from agentaudit import AgentAuditAutoGPT

logger = AgentAuditAutoGPT(
    api_key="aa_your_key_here",
    agent_name="MyAutoGPT",
    guard=True  # Enable real-time blocking
)

with logger.trace() as trace:
    result = agent.run("Research topic X")
    trace.log_action("run", prompt="Research topic X", response=result)

print(trace.trace_id)  # "trace-uuid-123"
```

### Decorator

```python
from agentaudit import AgentAuditAutoGPT, ComplianceViolationAutoGPT

@AgentAuditAutoGPT.guard(api_key="aa_your_key_here", agent_name="MyAutoGPT")
def run_agent(task: str) -> str:
    return agent.run(task)

try:
    result = run_agent("Research topic X")
except ComplianceViolationAutoGPT as e:
    print(f"Blocked: {e.violations}")
```

---

## CrewAI Integration

```bash
pip install agentaudit-client crewai
```

```python
from crewai import Crew
from agentaudit import AgentAuditObserver, ComplianceViolationCrewAI

observer = AgentAuditObserver(
    api_key="aa_your_key_here",
    crew_name="Research Crew",
    guard=True  # Raises if a blocking rule matches
)

def on_task_end(task_output):
    observer.on_task_end(
        task_output,
        output=getattr(task_output, "raw", str(task_output)),
    )

# Current CrewAI uses task_callback, not Crew(callbacks=...).
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    task_callback=on_task_end,
)

observer.on_crew_start(crew)
try:
    result = crew.kickoff()
    observer.on_crew_end(crew, output=getattr(result, "raw", str(result)))
except ComplianceViolationCrewAI as exc:
    print(f"Blocked: {exc.violations}")
```

Install a pack or create a blocking rule first. Packs flag by default. If the AgentAudit API is unavailable, observer calls raise.

---

## Compliance Rules

| Rule Type | What It Does | Example |
|-----------|--------------|---------|
| **PII Detection** | Detects SSN, email, credit cards, phone numbers | `123-45-6789` → blocked |
| **Keyword Matching** | Flags specific keywords | "password", "secret" |
| **Rate Limiting** | Alerts on request thresholds | >100 req/min |
| **Regex Matching** | Custom patterns (500-char max for ReDoS protection) | `/\b\d{3}-\d{2}-\d{4}\b/` |
| **Sentiment Analysis** | Flags toxic/hostile text | AFINN-165 dictionary |
| **Custom Validators** | Sandbox JS functions | V8 isolate (`isolated-vm`), 100ms timeout |

### Pre-Built Rule Packs

- **Healthcare (HIPAA)** — SSN, PHI, Medical IDs, HIPAA keywords
- **Finance (SOX/PCI)** — Credit cards, bank accounts, insider trading, SOX keywords
- **Data Protection (GDPR/CCPA)** — Emails, phone numbers, addresses, GDPR keywords

### Policies

Policies are reusable containers for compliance rules. Each policy has an enforcement **mode** and a **priority**:

| Mode | Behavior |
|------|----------|
| `block` | Violations from this policy cause the request to be rejected. |
| `flag` | Violations are logged and alerts are created, but the request is allowed. |
| `log` | Violations are recorded in the audit log without alerts or flags. |

Create an empty policy and add rules over time, or clone a pre-built pack into a policy in one call. Assign policies to agents so only the rules in those policies are evaluated for that agent. Rules that are not attached to any policy still apply organization-wide with default `flag` behavior.

Individual rules can override a policy's mode via `actionOverride`. When an agent is assigned multiple policies that contain the same rule, the highest **priority** policy wins; if priorities are tied, the more restrictive action wins (`block > flag > log`).

Audit log responses now include `enforcementAction` (`allow`, `block`, `flag`, or `log`) and `violationDetails` so callers can decide whether to deliver agent output.

#### Conditional Policies

Policies can also be gated by runtime conditions. Conditions are ANDed together; a policy only applies when every condition matches the current request context.

| Condition | Description | Example |
|-----------|-------------|---------|
| `timeOfDay` | Active only between local start and end times. | `{ "start": "09:00", "end": "17:00", "timezone": "America/New_York" }` |
| `daysOfWeek` | Active on selected days (0 = Sunday). | `[1, 2, 3, 4, 5]` |
| `agentTypes` | Active for listed agent types. | `["crewai", "autogpt"]` |
| `metadata` | Active when audit-log metadata matches. | `[{ "key": "env", "operator": "eq", "value": "production" }]` |

Example: a policy that only applies to CrewAI agents in production during business hours:

```json
{
  "name": "Production CrewAI Guard",
  "mode": "block",
  "conditions": {
    "timeOfDay": { "start": "09:00", "end": "17:00", "timezone": "America/New_York" },
    "daysOfWeek": [1, 2, 3, 4, 5],
    "agentTypes": ["crewai"],
    "metadata": [
      { "key": "env", "operator": "eq", "value": "production" }
    ]
  }
}
```

Use the **Policies API** or the SDK helpers (`createPolicy`, `clonePack`, `assignAgent`, `removeAgent`) to manage policies without writing raw HTTP calls.

#### Policy Analytics

Track how each policy is performing over time. Analytics attribute violations to the policy that owned the triggered rule, taking priority and action resolution into account.

| Endpoint | What it returns |
|---|---|
| `GET /api/v1/policies/analytics` | Summary across all policies: audits, violations, blocks, flags, logs. |
| `GET /api/v1/policies/:id/analytics` | Detailed view for one policy, including rule/agent breakdowns and daily trend. |

Query parameters for both endpoints:

| Parameter | Type | Description |
|---|---|---|
| `startDate` | ISO 8601 | Start of the window (defaults to 30 days ago). |
| `endDate` | ISO 8601 | End of the window (defaults to now). |
| `agentId` | UUID | Filter to a single agent. |
| `ruleType` | string | Filter to a rule type, e.g. `pii_detect`. |
| `severity` | `warning` \| `critical` | Filter to severity. |

SDK examples:

```typescript
const analytics = await audit.getPolicyAnalytics(policyId, {
  startDate: new Date(Date.now() - 7 * 24 * 60 * 60 * 1000),
  severity: 'critical',
});

const orgSummary = await audit.getAllPolicyAnalytics();
```

```python
analytics = audit.get_policy_analytics(
    policy_id=policy_id,
    start_date=(datetime.utcnow() - timedelta(days=7)).isoformat(),
    severity="critical",
)

org_summary = audit.get_all_policy_analytics()
```

#### Policy Versioning

Every policy change is reversible. AgentAudit automatically snapshots a policy when you update it or add, edit, or remove its rules. You can also save manual versions before risky changes.

| Endpoint | Description |
|---|---|
| `POST /api/v1/policies/:id/versions` | Save a manual version snapshot. |
| `GET /api/v1/policies/:id/versions` | List versions, newest first. |
| `GET /api/v1/policies/:id/versions/:versionId` | View a version and its rules. |
| `POST /api/v1/policies/:id/versions/:versionId/restore` | Restore the policy to that version. A new version is created so the restore itself is tracked. |

```typescript
await audit.createPolicyVersion(policyId, 'Before holiday freeze');
const versions = await audit.listPolicyVersions(policyId);
await audit.restorePolicyVersion(policyId, versions[0].id);
```

```python
audit.create_policy_version(policy_id, name="Before holiday freeze")
versions = audit.list_policy_versions(policy_id)
audit.restore_policy_version(policy_id, versions[0].id)
```

---

## API Reference

### Authentication

| Header | Value |
|--------|-------|
| `X-API-Key` | `aa_...` — Service-to-service |
| `Authorization` | `Bearer jwt_token` — Dashboard |

### Key Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| `POST` | `/api/v1/auth/register` | Public | Create organization |
| `POST` | `/api/v1/auth/login` | Public | Authenticate |
| `GET` | `/api/v1/auth/me` | JWT | Get current org |
| `POST` | `/api/v1/auth/api-keys` | JWT | Generate API key |
| `POST` | `/api/v1/audit-logs` | API Key | Submit audit log |
| `POST` | `/api/v1/audit-logs/batch` | API Key | Submit batch audit logs (1–100 entries) |
| `GET` | `/api/v1/audit-logs` | JWT | Query logs |
| `GET` | `/api/v1/audit-logs/trace/:traceId` | JWT | Query by trace |
| `GET` | `/api/v1/audit-logs/:id/chain` | JWT | Reconstruct chain |
| `GET` | `/api/v1/compliance-rules` | JWT | List rules |
| `POST` | `/api/v1/compliance-rules` | JWT | Create rule |
| `GET` | `/api/v1/policies` | JWT | List policies |
| `POST` | `/api/v1/policies` | JWT | Create empty policy |
| `GET` | `/api/v1/policies/:id` | JWT | Get policy details |
| `POST` | `/api/v1/policies/clone-pack` | JWT | Clone a pre-built pack into a policy |
| `POST` | `/api/v1/policies/:id/agents` | JWT | Assign policy to an agent |
| `DELETE` | `/api/v1/policies/:id/agents` | JWT | Remove policy from an agent |
| `GET` | `/api/v1/policies/analytics` | JWT | Organization-wide policy analytics summary |
| `GET` | `/api/v1/policies/:id/analytics` | JWT | Detailed analytics for a single policy |
| `POST` | `/api/v1/policies/:id/versions` | JWT | Create a manual version snapshot |
| `GET` | `/api/v1/policies/:id/versions` | JWT | List policy versions |
| `GET` | `/api/v1/policies/:id/versions/:versionId` | JWT | Get a specific version |
| `POST` | `/api/v1/policies/:id/versions/:versionId/restore` | JWT | Restore policy to a previous version |
| `GET` | `/api/v1/alerts` | JWT | List alerts |
| `PATCH` | `/api/v1/alerts/:id/resolve` | JWT | Resolve alert |

### Example: Submit with Trace

```bash
curl -X POST https://agentaudit.online/api/v1/audit-logs \
  -H "X-API-Key: aa_your_api_key_here" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "crewai_task_end",
    "traceId": "trace-abc-123",
    "parentSpanId": "log-parent-456",
    "response": "Task completed successfully",
    "metadata": {
      "model": "gpt-4",
      "crew": "Research Crew",
      "task_id": "task_001"
    }
  }'
```

### Example: Query Trace

```bash
curl -X GET "https://agentaudit.online/api/v1/audit-logs/trace/trace-abc-123" \
  -H "Authorization: Bearer your_jwt_token_here"
```

### Example: Reconstruct Chain

```bash
curl -X GET "https://agentaudit.online/api/v1/audit-logs/log-parent-456/chain" \
  -H "Authorization: Bearer your_jwt_token_here"
```

---

## Self-Hosting

### Docker Compose (Recommended)

```bash
# Clone and configure
cp .env.example .env
# Edit .env with your secrets

# Start services
docker-compose up -d

# Run migrations
docker-compose exec api npx prisma migrate deploy
```

See [docs/self-hosting.md](docs/self-hosting.md) for full guides covering:
- Docker deployment
- Bare-metal setup
- Reverse proxies (nginx, Caddy)
- SSL/TLS configuration
- Environment variables reference

Production operators should also follow [docs/operations.md](docs/operations.md) for Railway backups, restore drills, migrations, rollback, Redis fallback, and incident response.

---

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `NODE_ENV` | Environment | `development` |
| `PORT` | Server port | `8080` |
| `DATABASE_URL` | PostgreSQL connection string | — |
| `JWT_SECRET` | Secret for JWT signing | — |
| `JWT_ACCESS_EXPIRATION` | Access token expiry | `15m` |
| `JWT_REFRESH_EXPIRATION` | Refresh token expiry | `7d` |
| `API_KEY_SALT` | Salt for API key hashing | — |
| `LOG_LEVEL` | Logging level | `info` |
| `RESEND_API_KEY` | Resend API key for transactional email | — |
| `RESEND_FROM_EMAIL` | Default from address for emails | `AgentAudit <noreply@agentaudit.online>` |
| `FRONTEND_URL` | Used for Stripe redirects, email links, and production CORS | `http://localhost:8080` |
| `STRIPE_SECRET_KEY` | Stripe secret (enables billing when set) | — |
| `STRIPE_WEBHOOK_SECRET` | Stripe webhook secret | — |
| `STRIPE_PRICE_FREE` / `_PRO` / `_BUSINESS` | Self-serve Stripe Price IDs (required when billing is enabled) | — |
| `STRIPE_PRICE_ENTERPRISE` | Enterprise Price ID — **optional** (Enterprise is a contact-sales tier; leave unset to disable self-serve enterprise checkout) | — |
| `REDIS_URL` / `REDIS_ENABLED` | Redis for distributed rate limiting (falls back to Postgres) | — / `false` |
| `SENTRY_DSN` | Error tracking (no-op when empty) | — |

> When `STRIPE_SECRET_KEY` is set, billing is enabled and the **self-serve** price IDs (`STRIPE_PRICE_FREE`, `_PRO`, `_BUSINESS`) plus `STRIPE_WEBHOOK_SECRET` must be real values, or the server refuses to boot. `STRIPE_PRICE_ENTERPRISE` is optional — Enterprise is contact-sales, so an unset/placeholder value is simply excluded from the checkout allowlist.

---

## Testing

```bash
# Run all tests
npm test

# Run integration tests only
npm run test:integration

# Run tests in watch mode
npm run test:watch
```

---

## Contributing

Contributions are welcome! Please see our [Contributing Guide](CONTRIBUTING.md) and [Code of Conduct](CODE_OF_CONDUCT.md). Use the bug-report or feature-request form in [GitHub Issues](https://github.com/AspicyKabob/-agentaudit-api/issues) for public feedback. Report vulnerabilities privately using [SECURITY.md](SECURITY.md), not public issues.

### Quick Contribute

```bash
# Fork and clone
git clone https://github.com/AspicyKabob/-agentaudit-api.git
cd -agentaudit-api

# Install dependencies
npm install

# Create a branch
git checkout -b feature/my-feature

# Run tests
npm test

# Commit and push
git commit -m "feat: add my feature"
git push origin feature/my-feature
```

---

## Security

### Core Protections
- **Passwords**: Hashed with bcrypt (12 rounds).
- **API Keys**: Stored as HMAC-SHA256 digests keyed by a server-side salt (`API_KEY_SALT`); the raw key is shown once and never persisted in plaintext.
- **JWT Tokens**: Configurable expiration (default: 15m access, 7d refresh).
- **Rate Limiting**:
  - Login/register: 5 failed attempts/15 minutes per IP.
  - Audit ingestion: 1,000 single requests or 500 batch requests/15 minutes in separate per-IP buckets; batches contain up to 100 events.
  - Audit-log reads: 200 requests/15 minutes per IP; general API traffic has a separate 200-request bucket.
  - Shared gateways/NAT share budgets across API keys. These budgets are not throughput guarantees; honor `Retry-After` on HTTP 429.
  - **Webhooks**: Exempt from rate limiting to prevent payment event loss.
- **Input Validation**: Zod schemas for all API endpoints.
- **Regex Rules**: Evaluated with the RE2 linear-time engine (no catastrophic backtracking), with a 500-char pattern cap — ReDoS-immune.
- **Webhook SSRF Protection**: Customer webhook URLs must be HTTPS and are blocked from targeting localhost, private/reserved IPs, and cloud metadata endpoints; delivery re-resolves DNS and pins the socket to the vetted IP (anti-rebinding).
- **JSON Payloads**: Limited to 10MB to prevent memory exhaustion.
- **Error Responses**: 5xx errors return a generic message with a correlation `requestId` (echoed as the `X-Request-Id` header) — internal details never leak to clients.

### Custom Validators
- **Sandbox**: Runs in a V8 isolate (`isolated-vm`) with:
  - 8MB memory limit (prevents heap exhaustion).
  - 100ms CPU timeout (prevents infinite loops).
  - No access to Node.js globals (`require`, `process`, `fs`, etc.).
- **Safe-Fail**: Any error (syntax, runtime, timeout) returns `false`.

### CORS
- **Development**: Reflects any request origin (permissive, for local tooling).
- **Production**: Restricted to `FRONTEND_URL`; cross-origin requests are rejected when it is unset.
- **Credentials**: Enabled (`Access-Control-Allow-Credentials: true`).

### Audit Logs
- **Batch Size**: Up to 100 entries per `POST /api/v1/audit-logs/batch` request.
- **Quotas**: Enforced per-organization, reset each calendar month: Free 5,000 · Pro 50,000 · Business 250,000 · Enterprise unlimited.

### Self-Hosting Upgrade Notes
- **Breaking**: Custom validators now require `isolated-vm` (install via `npm install isolated-vm`).
- **Configuration**:
  - `API_KEY_SALT`: Required — used to key the HMAC that hashes API keys. Rotating it invalidates all existing API keys.
- **Rate Limiting**: Audit endpoints now use API-key-based limits (not IP-based).

Report security issues privately to: [support@agentaudit.online](mailto:support@agentaudit.online) with the subject `Security report` (see [SECURITY.md](SECURITY.md)).

---

## License

MIT © [AgentAudit](https://github.com/AspicyKabob/-agentaudit-api)

---

<div align="center">

**[Website](https://agentaudit.online/) · [Docs](https://agentaudit.online/docs) · [Twitter](https://twitter.com/agentaudit)**

Built for the AI agent community

</div>
