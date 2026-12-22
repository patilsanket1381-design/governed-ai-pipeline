# Code Review Command

Review all staged Git changes against the project conventions defined in CLAUDE.md.

## Instructions

1. Run `git diff --cached` to inspect staged changes.
2. Check the changes for bugs and logical errors.
3. Verify naming conventions and code quality.
4. Identify security vulnerabilities and exposed secrets.
5. Check error handling and maintainability.
6. Verify that the changes follow CLAUDE.md rules.
7. Classify findings as Critical, High, Medium, or Low.
8. Provide file names and line references for every finding.

## Output Format

### Review Summary
Summarize the overall quality of staged changes.

### Findings
List identified issues with severity and explanations.

### Recommendations
Suggest specific improvements.

### Final Status
Choose one:

- APPROVED
- APPROVED WITH SUGGESTIONS
- CHANGES REQUIRED

Do not modify files automatically. Only review and report findings.