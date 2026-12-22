# Smart Commit Command

Generate a meaningful Git commit message by analyzing staged changes.

## Instructions

1. Run `git status` to inspect repository status.
2. Run `git diff --cached` to understand staged changes.
3. Identify the main purpose of the changes.
4. Categorize the change as feat, fix, docs, test, refactor, chore, or security.
5. Generate a concise commit message using Conventional Commits format.
6. Explain the generated message.
7. Ask for user confirmation before creating the commit.
8. Execute the commit only after approval.
9. Verify the commit using `git log -1`.

## Safety Rules

- Never stage files automatically.
- Never commit unstaged or unrelated changes.
- Never use force push.
- Never include passwords, tokens, or secrets in commit messages.
- Do not create a commit if tests have failed.

## Output Format

### Change Summary
Describe the staged modifications.

### Suggested Commit Message
Provide the Conventional Commit message.

### Reason
Explain why the message accurately describes the changes.

### Commit Status
Report whether the commit was created successfully.