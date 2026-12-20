# Quality gates
| Gate | Must provide | Decision |
|---|---|---|
| Scope | Problem, evidence, acceptance, non-goals | Human approved before implementation |
| Implementation | Issue, diff, build/lint/unit tests where applicable | Report real exit codes |
| QA | Acceptance matrix, regression, failure/security checks, known gaps | No unresolved critical/high findings |
| Release | Preview, rollback, access/secret checks, CI status | Human explicit approval |
| Delivery | README, demonstration, limitations, decisions, AI records | Human final review |

Each check is PASS, FAIL, NOT RUN or N/A with rationale. Never equate CLI success or framework CI with app correctness. Avoid real transactions: use mock/synthetic data. For financial flows consider idempotency, authorization, reconciliation, decimal precision, audit and error recovery. Block release on failed critical checks; record residual risk and explicit human approvals. Branch protection is not configured by this template; enable required checks in new repo if plan supports them.
