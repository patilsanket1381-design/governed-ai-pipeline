# Governance Playbook

## 1. Purpose

This document explains the governance rules used in the Governed AI Pipeline project. The goal is to make AI-assisted development safe, controlled, transparent, and auditable.

## 2. Permission Strategy

Claude Code permissions are configured in `.claude/settings.json`.

### Allowed Operations

The following operations are allowed:

- Read project files.
- Search files using Glob and Grep.
- Run `git status`.
- Run `git diff`.
- Run `npm test`.

These permissions support normal development while limiting unnecessary access.

### Denied Operations

The following operations are denied:

- Dangerous recursive deletion commands such as `rm -rf`.
- Force push using Git.
- Hard reset using Git.
- Dangerous database commands such as `DROP TABLE`.

These restrictions help prevent accidental data loss and destructive changes.

## 3. Hook-Based Governance

The project uses hooks to monitor and control tool activities.

| Hook | Purpose |
|---|---|
| PreToolUse | Checks commands before execution |
| PreToolUse | Scans file changes for possible secrets |
| PreToolUse | Applies file-scope restrictions |
| PostToolUse | Records tool activity in the audit log |
| UserPromptSubmit | Records submitted prompts |
| Stop | Generates a session summary |

## 4. Secret Protection

The `check-secrets.py` hook scans file content for patterns that may indicate exposed credentials, API keys, passwords, or tokens.

If a possible secret is detected, the operation is blocked for review.

## 5. File Scope Control

The `scope-guard.sh` hook is intended to restrict file modifications to approved project directories.

Approved directories:

- `src/`
- `tests/`
- `docs/`
- `.claude/`

Changes outside these directories should be reviewed before proceeding.

## 6. Audit and Monitoring

The project maintains two audit files:

- `.claude/audit/audit.jsonl` – Records tool activity.
- `.claude/audit/prompts.jsonl` – Records submitted prompts.

The session summary is generated in:

- `.claude/audit/session-summary.md`

These records help maintain transparency and traceability.

## 7. Settings Hierarchy

Governance settings are maintained in `.claude/settings.json`.

The configuration defines:

1. Default permission mode.
2. Allowed operations.
3. Denied operations.
4. PreToolUse hooks.
5. PostToolUse hooks.
6. UserPromptSubmit hook.
7. Stop hook.

## 8. Governance Principles

- Follow least-privilege access.
- Block destructive operations.
- Protect credentials and sensitive information.
- Keep an audit trail of AI actions.
- Review important changes before committing.
- Run tests before shipping changes.
- Require human approval for sensitive actions.

## 9. Review and Maintenance

Governance rules should be reviewed whenever project workflows, tools, or security requirements change.

The configuration and hooks should be tested regularly to ensure that they work as intended.
## 10. Six-Week Governance Rollout Plan

| Week | Activities | Expected Outcome |
|---|---|---|
| Week 1 | Review project structure and identify governance requirements. | Governance requirements documented. |
| Week 2 | Configure Claude Code permissions and settings. | Permission controls established. |
| Week 3 | Implement and configure governance hooks. | Automated security checks enabled. |
| Week 4 | Enable audit logging and prompt tracking. | AI activities become traceable. |
| Week 5 | Test security restrictions, hooks, and workflows. | Governance controls validated. |
| Week 6 | Review results, document improvements, and finalize governance policies. | Governance system ready for continued use. |

### Rollout Success Criteria

- All required hooks are configured.
- Permission restrictions are enforced.
- Audit logs capture relevant activities.
- Sensitive information is protected.
- Governance policies are documented.
- Human approval is maintained for sensitive operations.