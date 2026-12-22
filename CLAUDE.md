# CLAUDE.md

# Governed AI Pipeline

## 1. Project Overview

This project implements an AI-augmented software development workflow using Claude Code.

The pipeline provides custom slash commands, governance hooks, audit logging, and permission controls to improve development productivity and safety.

## 2. Development Workflow

The development workflow follows these stages:

1. Ticket pickup
2. Requirement understanding
3. Implementation
4. Testing
5. Code review
6. Merge
7. Deployment

## 3. Workflow Rules

- Understand requirements before implementation.
- Follow the existing project architecture.
- Review staged changes before committing.
- Generate and execute relevant tests.
- Never commit code containing secrets.
- Avoid dangerous shell commands.
- Keep changes within approved project directories.
- Record important development activities in audit logs.

## 4. Architecture Conventions

- Keep application code organized into appropriate directories.
- Use reusable and maintainable functions.
- Follow consistent naming conventions.
- Handle errors properly.
- Avoid unnecessary code duplication.
- Document important implementation decisions.

## 5. Testing Standards

- Generate tests for newly changed files.
- Run relevant tests before committing.
- Fix failing tests before proceeding.
- Check test coverage where supported.
- Report test results clearly.

## 6. Code Review Standards

- Review staged Git changes.
- Identify bugs and security issues.
- Check coding standards.
- Verify error handling.
- Provide actionable recommendations.

## 7. Governance and Security

- Block dangerous Bash commands.
- Detect possible API keys, passwords, and tokens.
- Restrict file edits to approved directories.
- Maintain audit logs of tool actions and prompts.
- Follow the configured permission settings.

## 8. Slash Commands

The project provides five custom commands:

- `/review` – Review staged code changes.
- `/test-gen` – Generate and run tests.
- `/commit` – Generate a meaningful commit message.
- `/ship` – Run the complete review, testing, commit, and PR workflow.
- `/onboard` – Explain project architecture and conventions to new team members.

## 9. General Guidelines

All development activities must follow the project's workflow and governance standards.

Security, code quality, testing, and traceability must be maintained throughout the development lifecycle.