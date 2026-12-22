# Assignment 3 – Governed AI Pipeline

**Project:** Governed AI Pipeline  
**Tool:** Claude Code  
**Platform:** Windows 11, VS Code  
**Version Control:** Git and GitHub

## 1. Project Overview

The Governed AI Pipeline project demonstrates how AI-assisted software development can be managed through permissions, governance hooks, security validation, and audit logging.

The objective is to make AI-assisted development safer, more controlled, transparent, and consistent.

## 2. Permission Management

Claude Code permissions are configured in `.claude/settings.json`.

The configuration includes:

- Read, Glob, and Grep permissions.
- Git status and Git diff commands.
- npm test command.
- Restrictions on destructive commands.
- Restrictions on force push and hard reset operations.

## 3. Governance Hooks

The project includes the following governance scripts:

- `validate-bash.py` – Bash command validation.
- `check-secrets.py` – Secret detection.
- `scope-guard.sh` – File scope validation.
- `audit-log.sh` – Tool activity logging.
- `log-prompt.py` – Prompt logging.
- `session-summary.py` – Session summary generation.

These scripts are configured through the Claude Code settings file.

## 4. Workflow Commands

The `.claude/commands/` directory contains:

- commit.md
- onboard.md
- review.md
- ship.md
- test-gen.md

These files document reusable AI-assisted development workflows.

## 5. Documentation

The `docs/` directory contains:

- governance-playbook.md
- leverage-analysis.md
- roi-report.md
- session-data.md
- workflow-map.md

These documents describe the governance approach, workflow, efficiency analysis, and project session information.

## 6. Validation

The following checks were performed:

- Python hook scripts syntax validation.
- JSON configuration validation.
- Project file structure verification.
- Git repository initialization.
- Git commit creation.
- GitHub remote configuration.
- Successful push to the main branch.

## 7. ROI Analysis

The ROI report estimates:

- Time before automation: 75 minutes.
- Time after automation: 31 minutes.
- Estimated time saved: 44 minutes per development cycle.
- Estimated improvement: 58.67%.
- Projected annual team savings: $264,000.

These figures are based on the assumptions documented in the ROI report.

## 8. Security and Governance Benefits

The pipeline introduces controls for:

- Limiting unnecessary permissions.
- Preventing dangerous command execution.
- Detecting possible secret exposure.
- Restricting file modifications.
- Recording AI tool activities.
- Maintaining prompt and session records.

## 9. GitHub Repository

**Repository:** https://github.com/patilsanket1381-design/governed-ai-pipeline

**Branch:** main

**Initial Commit:** 1dfb54f

The project files have been committed and pushed successfully to GitHub.

## 10. Conclusion

The Governed AI Pipeline establishes a structured approach to AI-assisted software development.

Permission controls, governance hooks, documentation, and audit logging help improve development safety, transparency, and consistency.

The project demonstrates how governance practices can be integrated into an AI-assisted development workflow.