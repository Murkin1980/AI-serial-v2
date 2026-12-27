# External Claude Code handoff

Status: HOLD. The upstream repository is private pending a security and rights review. Do not copy or fork restricted material to a public location. Start only after the owner confirms an approved, accessible upstream and the audit passes.

1. Fork the approved upstream repository on GitHub. Keep the fork private if the upstream is private.
2. Clone your fork and add the approved upstream as the upstream remote.
3. Create a focused branch such as claude/<task-id> from the approved base. Read AGENTS.md and the applicable project standards.
4. Implement only the assigned scope. Keep credentials in local secret storage. Do not deploy, merge, or modify production.
5. Run relevant tests and security checks. Commit source files, tests, documentation and permitted visual outputs to the working branch. Include a ZIP of permitted deliverables, a manifest, test results and a concise handoff. Exclude credentials, personal data and unlicensed assets.
6. Push the branch to your fork and open a pull request to the approved upstream base. Include the scope, commit SHA, tests, artifact paths, limitations and license attribution. Leave the PR for owner review. Do not merge.
