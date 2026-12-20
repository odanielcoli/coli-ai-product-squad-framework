# Coli AI Product Squad Framework

Created by Daniel Coli, a reusable framework for Product Builders to orchestrate specialist AI agents under human supervision. No challenge-specific solution or application is included.

## Quick start
1. Verify the challenge's rules on AI, reusable templates and external services. Create a new private repository from this template only if permitted.
2. Clone the new repo; install Python 3.10+, Git and either authenticated Codex CLI or Claude Code CLI on your own account. Run each tool's `--version` and `--help`.
3. Fill [brief](docs/brief.md), [PRD](docs/PRD.md) and [decisions](docs/decisions.md) as work progresses. Create Issues for the work, one branch per task.
4. Run `python scripts/squad.py --help`. Preview a role via `python scripts/squad.py discovery codex --task docs/brief.md --issue 1 --dry-run`.
5. Remove `--dry-run` to actually invoke the installed CLI. Review local logs, record sanitized evidence and commit it on the task branch. For Engineering, explicitly add `--write` after approving scope and using a dedicated branch.
6. Review with QA (prefer the other provider if available), run the real project tests, record QA results and submit a PR. Only the designated human Product Leader approves merges and releases.

## Squad
| Role | Scope | Primary output |
|---|---|---|
| Discovery | Evidence and assumptions | Problem and alternatives |
| Product | Scope and value | PRD, acceptance, metrics |
| UX | Journey and interaction | Flow, errors, accessibility |
| Engineering | Implementation | Small diff, tests |
| QA | Independent verification | Findings, test evidence |
| DevOps | Release preparation | Rollback, deployment checklist |

## What's executable?
- `scripts/squad.py` invokes one actual CLI process per role and records provider, role, time, exit code, branch and input hashes. There is no automatic multi-agent execution or LLM call on GitHub Actions.
- `.claude/agents/` includes native Claude Code subagent definitions. Codex uses the common role file via the runner, or the explicit role prompt in Cloud. These are separate sessions, not six licenses.
- `.github/workflows/framework.yml` runs deterministic framework tests. It does NOT prove a future application passes functional tests.
- `AGENTS.md`, `CLAUDE.md`, templates and role contracts are instructions; they aren't autonomous orchestration.

See [orchestration](docs/orchestration.md), [quality gates](docs/quality-gates.md), [24-hour plan](docs/24h.md), [AI usage](docs/ai-usage.md), [release](docs/release.md).
No API keys, external automation subscriptions, automatic push, merge or deploy are configured. CLI availability and authentication are prerequisites; do not share accounts or credentials.

## Ownership and licensing

Created by Daniel Coli. No open-source license is granted. Public availability is intended for portfolio review and does not grant broad rights to reuse or redistribute the framework.
