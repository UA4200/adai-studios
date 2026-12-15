# ADAI Studios — Multi-Agent Operating System

**ADAI Studios** is the studio. This one repository showcases the multi-agent operating system inside it.

Built by **Nathan Ugo Asiegbu**, healthtech implementation leader and AI builder, ADAI Studios uses a $0-first multi-agent system for research, content, outreach, and client delivery. This is a sanitized showcase of that system: architecture, templates, review gates, and a small deterministic demo. Private systems, credentials, client data, and production code are not included.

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

## $0-first tier routing

Free routes are tried first when quality is equal. Paid routes are reserved for the exact sub-task that needs them, then combined back into the free workflow. The demo in `demo/router.py` shows the deterministic decision logic.

## Daily rhythm

- Morning: priorities, blockers, money surfaces.
- Midday: build and review packets.
- Evening: receipts, decisions, tomorrow's first move.

## Proof and writing

- GitHub: https://github.com/UA4200
- Zero Receipts: https://zeroreceipts.substack.com
- LinkedIn: https://www.linkedin.com/in/unasiegbu

## Repository map

- `docs/architecture.md` — system design and boundaries
- `docs/task-packet-template.md` — reusable delegation packet
- `docs/review-gates.md` — quality, privacy, and approval checks
- `docs/tier-routing.md` — free-first routing doctrine
- `examples/` — sanitized sample packet and daily brief
- `demo/` — deterministic router demo with tests

## License

MIT. See `LICENSE`.
