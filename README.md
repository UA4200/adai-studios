# ADAI Studios: Multi-Agent Operating System with Human Review Gates

ADAI Studios is a multi-agent operating system for running AI agents on research, content, outreach, and client delivery. It includes task packet templates, human-in-the-loop review gates, and a free-first LLM routing policy with a small Python demo.

This is a sanitized showcase: architecture, templates, and a deterministic demo. Private systems, credentials, client data, and production code are not included.

## Quickstart

You need Python 3. The demo needs no API keys, makes no network calls, and calls no model.

```bash
git clone https://github.com/UA4200/adai-studios.git
cd adai-studios
python3 demo/router.py
```

The demo prints the recommended tier for four sample tasks:

| Sample task | Difficulty (1-5) | Risk (1-5) | Recommended tier |
| --- | --- | --- | --- |
| Simple, low risk | 1 | 1 | `tier-0-deterministic` |
| Needs fresh evidence | 3 | 2 | `tier-1-free-model` |
| Hard sub-task | 5 | 3 | `tier-2-paid-subtask` |
| Public or financial | 2 | 5 | `tier-3-human-gate` |

To run the tests: `python3 -m pip install pytest`, then `python3 -m pytest demo`.

To use the workflow yourself, copy the [task packet template](docs/task-packet-template.md) and compare it with the [filled-in sample](examples/sample-task-packet.md).

## Why this exists

Most agent demos optimize for autonomy. This system optimizes for useful work with receipts:

- Start with the cheapest capable route.
- Split work into clear roles instead of one overloaded prompt.
- Require evidence before claims.
- Keep a human approval gate before anything public, financial, or irreversible.
- Log decisions so the next run starts from facts, not vibes.

## Architecture

```mermaid
flowchart TD
    Human[Human owner] --> Lead[Crew lead]
    Lead --> Research[Researcher]
    Lead --> Builder[Builder]
    Lead --> Reviewer[Reviewer / gate]
    Lead --> Closer[Closer / marketer]
    Research --> Packet[Task packet]
    Builder --> Packet
    Packet --> Reviewer
    Reviewer -->|changes requested| Builder
    Reviewer -->|approved draft| Human
    Human -->|explicit approval| Ship[Publish / send / spend]
    Closer --> Packet
```

## Agent roles

| Role | Job | Output |
| --- | --- | --- |
| Crew lead | Frame the task, assign work, protect scope | One clear packet and decision |
| Researcher | Verify claims with sources | Evidence, gaps, confidence |
| Builder | Produce the draft, code, or asset | Reviewable artifact |
| Reviewer / gate | Attack quality, safety, and truthfulness | Approve, revise, or block |
| Closer / marketer | Turn approved work into distribution | Copy, follow-up, pipeline notes |

## Workflow

1. **Frame:** define done in one sentence.
2. **Packet:** write context, constraints, inputs, and acceptance checks.
3. **Route:** choose the lowest-cost tier that can meet the quality bar.
4. **Build:** produce a draft artifact, not a public action.
5. **Gate:** reviewer checks evidence, privacy, legality, and quality.
6. **Approve:** human approves public, financial, or irreversible steps.
7. **Log:** record outcome, links, and next action.

## Free-first LLM tier routing

Free routes are tried first when quality is equal. Paid routes are reserved for the exact sub-task that needs them, then combined back into the free workflow. See the [routing rules](docs/tier-routing.md) and the decision logic in [`demo/router.py`](demo/router.py).

## Daily rhythm

- Morning: priorities, blockers, money surfaces.
- Midday: build and review packets.
- Evening: receipts, decisions, tomorrow's first move.

## About the author

Built and maintained by **Nathan Ugo Asiegbu**, healthtech implementation leader and AI builder.

- GitHub: https://github.com/UA4200
- Zero Receipts: https://zeroreceipts.substack.com
- LinkedIn: https://www.linkedin.com/in/unasiegbu

## Repository map

- [`docs/architecture.md`](docs/architecture.md): system design and boundaries
- [`docs/task-packet-template.md`](docs/task-packet-template.md): reusable delegation packet
- [`docs/review-gates.md`](docs/review-gates.md): quality, privacy, and approval checks
- [`docs/tier-routing.md`](docs/tier-routing.md): free-first routing doctrine
- [`examples/`](examples/): sanitized sample packet and daily brief
- [`demo/`](demo/): deterministic router demo with tests

## License and contributing

MIT. See [LICENSE](LICENSE). To suggest a change, read [CONTRIBUTING.md](CONTRIBUTING.md). To report a security problem, read [SECURITY.md](SECURITY.md).
