# Human-led orchestration
Daniel is accountable for decisions and approvals. Use only relevant agents, not all six for each task.

1. Discovery -> Product: evidence, hypotheses, alternatives.
2. Product -> human scope gate -> UX and Engineering: approved stories and acceptance. UX and engineering analysis may run in separate sessions; avoid concurrent writes to the same branch.
3. Engineering -> QA: source diff, tests, known limitations. QA should not implement the same change it reviews; cross-provider review is optional.
4. QA -> human quality gate -> DevOps: verified release checklist and rollback.
5. Human approves merge and deployment; record the actual release independently.

## CLI
From repository root, use `python scripts/squad.py ROLE PROVIDER --task docs/brief.md --issue 1`.
Use --dry-run first; --write is only for engineering on a non-main branch. Run sequentially by default. No model calls until explicitly invoked. For separate parallel tasks use separate clones/worktrees; pick non-overlapping scopes.
For Claude review the runner uses print/plan mode; for authorized engineering it uses acceptEdits. Codex uses exec with sandbox read-only/workspace-write respectively. These don't replace isolated environments or provider permission policy. Claude plan mode is not an OS sandbox. Never supply production credentials to the environment.
Inspect .squad-local logs, record sanitized AI usage and commit metadata from evidence/runs/ only after review. Logs are not automatically pushed.

## Cloud/manual
In a Codex Cloud task select repo/branch and paste: "Act as [role]. Read AGENTS.md, agents/[role].md, the Issue and approved inputs. Follow the contract. Do not merge or deploy. Return evidence and handoff." For Claude Code use the native agent or same role instruction. Record task URL/ID, changed files and outcome manually; runner does not integrate with Cloud task API.

Commands require installed authenticated tools; check provider CLI version/help. Reference: https://developers.openai.com/codex/ and https://code.claude.com/docs/en/overview.
