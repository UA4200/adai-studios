# Architecture

## Design goals

1. Useful output over autonomous theater.
2. Evidence before claims.
3. Human approval before public, financial, or irreversible actions.
4. $0-first routing without sacrificing the quality bar.
5. Small packets that another agent or human can pick up cold.

## Components

- **Crew lead:** owns framing, assignment, scope, and final synthesis.
- **Specialist agents:** research, build, review, and distribution roles with narrow mandates.
- **Task packets:** durable units of work with context, constraints, and acceptance checks.
- **Review gates:** independent checks for truth, privacy, legality, and quality.
- **Decision log:** what was decided, why, and what happens next.

## Boundaries

Agents may draft, research, code, and prepare. They do not publish, spend, message third parties, or change production systems without explicit human approval for that action.

## Failure handling

- Missing evidence: label the gap and stop the claim.
- Failed tool: report the failure and the verified state, never invent success.
- Conflicting instructions: surface the conflict and ask for the decision.
- Sensitive data: keep it out of public artifacts and shared packets.
