# Assignment 3 – The Governed AI Pipeline

**Project:** Governed AI Pipeline  
**Course:** Claude Code – AI-Augmented Software Engineering  
**Tool:** Claude Code  
**Platform:** VS Code, Windows 11  
**Version Control:** Git and GitHub

---

# Q1. Why is "map before you automate" important?

Mapping the development workflow before automation is important because it helps identify repetitive tasks, bottlenecks, and areas where AI can provide the most value.

Without understanding the workflow first, we might automate inefficient processes or focus on tasks that do not provide significant benefits.

Workflow mapping helps identify high-value automation targets such as testing, code review, and implementation support.

It also provides a baseline for measuring improvements after automation.

# Q2. How did the /ship pipeline change your development experience compared to manual git add, commit, push, PR creation?

The `/ship` pipeline provides a structured development workflow by combining code review, test generation, commit preparation, and pull request creation.

Compared with manual operations, it offers:

- Better consistency in development activities.
- Reduced repetitive work.
- Improved review and testing discipline.
- Lower cognitive load.
- Reduced chances of skipping important steps.

The pipeline also includes approval checks before committing and pushing changes.

# Q3. Describe a scenario where your validation hooks saved you from a real or simulated mistake.

A simulated scenario is attempting to execute a dangerous command such as:

`rm -rf important-folder`

The `validate-bash.py` hook checks Bash commands before execution.

It identifies dangerous patterns and blocks the operation with an error message.

Without this validation, an accidental recursive deletion could cause permanent data loss.

Other protected operations include:

- DROP TABLE
- git push --force
- git reset --hard
- mkfs commands

This demonstrates how validation hooks provide an additional safety layer.

# Q4. How would you use audit logs in a SOC2 audit? What's missing?

Audit logs can provide evidence of AI-assisted development activities during a SOC2 audit.

They can help auditors understand:

- Which tools were used.
- What actions were performed.
- When actions occurred.
- What tool inputs were supplied.
- Which prompts were submitted.

The project maintains:

- `.claude/audit/audit.jsonl`
- `.claude/audit/prompts.jsonl`

However, additional information would improve compliance evidence:

- Verified user identity.
- Business justification for each action.
- Approval records.
- Complete execution results.
- Centralized and tamper-resistant storage.
- Retention policies.
- Access control for audit records.

These improvements would make the audit trail more suitable for enterprise compliance.

# Q5. What is the single most compelling number in your ROI report?

The most compelling projected number is **$264,000 in annual financial savings** for a team of 10 developers.

This projection is based on:

- 44 minutes saved per development cycle.
- Five development cycles per week.
- 48 working weeks per year.
- $150 hourly rate.
- 10 developers.

The calculation is:

Annual hours saved:

(220 / 60) × 48 × 10 = 1,760 hours.

Projected annual savings:

1,760 × $150 = $264,000.

This is an estimated projection based on the stated assumptions, not a verified financial saving.

# Q6. What's the difference between permission modes and hooks?

Permission modes and hooks are two different governance mechanisms.

**Permission Modes**

Permission configurations provide coarse-grained access control.

They define which tools and operations are allowed or denied.

Examples:
- Read
- Glob
- Grep
- Git status
- Git diff
- npm test

**Hooks**

Hooks provide fine-grained, programmable validation.

They execute checks during specific stages of tool activity.

Examples:
- PreToolUse: Command validation and secret detection.
- PostToolUse: Audit logging.
- UserPromptSubmit: Prompt logging.
- Stop: Session summary generation.

Permissions control access, while hooks inspect and validate activities.

Both mechanisms work together to improve security and governance.

# Q7. How would your governance setup change for a team of 50 vs. a team of 5?

For a team of 5 developers, a simple shared settings configuration and basic audit logging may be sufficient.

For a team of 50 developers, governance would require additional controls:

- Centralized permission policies.
- Standardized hook configurations.
- Role-based access control.
- Centralized audit log storage.
- Automated security monitoring.
- Regular governance reviews.
- Better approval and change management processes.

Some controls, such as secret detection and dangerous command validation, can scale across both team sizes.

However, audit management, policy maintenance, and access management require more structure as the team grows.

# Q8. Show the full content of your /ship command. Explain each step.

**File:** `.claude/commands/ship.md`

Full command content:

```markdown
# Ship Command

Execute the complete development pipeline from code review to pull request creation.

## Pipeline Steps

### Step 1: Code Review

- Execute the `/review` command.
- Review all staged changes.
- Stop the pipeline if critical or high-severity issues are found.
- Resolve required issues before continuing.

### Step 2: Test Generation

- Execute the `/test-gen` command.
- Generate tests for recently changed files.
- Run all relevant tests.
- Stop the pipeline if tests fail.

### Step 3: Commit

- Execute the `/commit` command.
- Generate a Conventional Commit message.
- Ask the user for approval before committing.
- Continue only after successful commit.

### Step 4: Pull Request Creation

- Check the current Git branch.
- Verify that the working tree is clean.
- Push the branch to the remote repository after user approval.
- Create a pull request using the available GitHub CLI.
- Include a summary of changes and test results in the pull request description.

## Safety Rules

- Never bypass code review.
- Never continue with failed tests.
- Never use force push.
- Never push without user approval.
- Never create a pull request without confirming the target branch.

## Final Output

Provide:

1. Code review results.
2. Test execution results.
3. Commit message and commit status.
4. Pull request URL.
5. Overall pipeline status.

The pipeline must report failures clearly and must not claim successful completion when any required step fails.
```

**Why this order?**

1. Code review identifies issues before proceeding.
2. Test generation and execution validate the changes.
3. Commit records approved changes.
4. Pull request creation prepares the reviewed changes for collaboration.

This sequence helps maintain quality and prevents unsafe changes from being shipped.

# Q9. Show your validate-bash.py hook code.

**File:** `.claude/hooks/validate-bash.py`

Full Python code:

```python
import json
import re
import sys

def main():
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        print("Invalid JSON input.", file=sys.stderr)
        sys.exit(1)

    tool_input = data.get("tool_input", {})
    command = tool_input.get("command", "")

    blocked_patterns = [
        r"rm\s+-rf",
        r"DROP\s+TABLE",
        r"git\s+push\s+.*--force",
        r"git\s+reset\s+--hard",
        r"mkfs(?:\.\w+)?"
    ]

    for pattern in blocked_patterns:
        if re.search(pattern, command, re.IGNORECASE):
            print("Blocked: Dangerous command detected.", file=sys.stderr)
            sys.exit(2)

    print("Allowed: Command passed validation.")
    sys.exit(0)

if __name__ == "__main__":
    main()
```

**How does it read tool input?**

The hook reads JSON input from standard input using:

`json.load(sys.stdin)`

It extracts the command from:

`data.get("tool_input", {}).get("command", "")`

It then checks the command against the blocked regular expression patterns.

**Patterns blocked:**

- Recursive deletion using rm -rf.
- SQL DROP TABLE.
- Git force push.
- Git hard reset.
- Filesystem formatting commands using mkfs.

**Sample blocked test:**

```powershell
'{"tool_input":{"command":"rm -rf important-folder"}}' | python .claude/hooks/validate-bash.py
```

Expected result:

`Blocked: Dangerous command detected.`

**Sample allowed test:**

```powershell
'{"tool_input":{"command":"git status"}}' | python .claude/hooks/validate-bash.py
```

Expected result:

`Allowed: Command passed validation.`

# Q10. Show a sample entry from audit.jsonl. What fields are captured?

The audit logging hook is located at:

`.claude/hooks/audit-log.sh`

It records the following fields:

- timestamp
- tool_name
- tool_input

**Illustrative sample JSON entry:**

```json
{
  "timestamp": "2026-12-22T09:00:00Z",
  "tool_name": "Bash",
  "tool_input": {
    "command": "git status"
  }
}
```

This is an illustrative example of the log format, not an actual captured audit event.

**Query for all file edits today:**

```bash
jq --arg today "$(date -u +%Y-%m-%d)" \
'select(.timestamp | startswith($today))
 | select(.tool_name == "Edit" or .tool_name == "Write")' \
.claude/audit/audit.jsonl
```

This query filters entries by the current UTC date and file-edit tool names.

# Q11. Show your before/after time measurements. What was the actual speedup?

The ROI report contains the following estimated comparison:

| Development Activity | Before (Minutes) | After (Minutes) |
|---|---:|---:|
| Code Review | 20 | 8 |
| Test Generation and Execution | 30 | 12 |
| Commit Preparation | 10 | 4 |
| Pull Request Preparation | 15 | 7 |
| **Total** | **75** | **31** |

Estimated time saved:

75 - 31 = 44 minutes.

Estimated improvement:

(44 / 75) × 100 = 58.67%.

These figures are planning estimates. Actual stopwatch measurements for a matched baseline task and an end-to-end `/ship` task are not yet available.

Therefore, an actual measured speedup cannot yet be claimed.

The actual speedup should be calculated after recording both task durations under comparable conditions.

# Q12. Show your .claude/settings.json permissions configuration. Explain each allow and deny rule.

**File:** `.claude/settings.json`

Full configuration:

```json
{
  "permissions": {
    "defaultMode": "default",
    "allow": [
      "Read",
      "Glob",
      "Grep",
      "Bash(git status)",
      "Bash(git diff)",
      "Bash(npm test)"
    ],
    "deny": [
      "Bash(rm -rf *)",
      "Bash(git push --force*)",
      "Bash(git reset --hard*)",
      "Bash(DROP TABLE*)"
    ]
  },
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python .claude/hooks/log-prompt.py"
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python .claude/hooks/validate-bash.py"
          }
        ]
      },
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python .claude/hooks/check-secrets.py"
          },
          {
            "type": "command",
            "command": "bash .claude/hooks/scope-guard.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/audit-log.sh"
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python .claude/hooks/session-summary.py"
          }
        ]
      }
    ]
  }
}
```

**Allow Rules:**

- `Read`: Allows reading project files.
- `Glob`: Allows searching files by patterns.
- `Grep`: Allows searching file contents.
- `Bash(git status)`: Allows checking Git repository status.
- `Bash(git diff)`: Allows inspecting code changes.
- `Bash(npm test)`: Allows running project tests.

**Deny Rules:**

- `Bash(rm -rf *)`: Restricts dangerous recursive deletion.
- `Bash(git push --force*)`: Prevents force pushing.
- `Bash(git reset --hard*)`: Prevents destructive hard resets.
- `Bash(DROP TABLE*)`: Restricts destructive database operations.

**Hook Configuration:**

- UserPromptSubmit records submitted prompts.
- PreToolUse validates Bash commands and checks file changes for secrets and scope.
- PostToolUse records tool activity.
- Stop generates a session summary.

The default permission mode is `default`. This configuration follows the principle of least privilege by allowing necessary development operations while restricting potentially destructive activities.

---

# Conclusion

The Governed AI Pipeline demonstrates a structured approach to AI-assisted software development.

It combines custom slash commands, validation hooks, permission controls, audit logging, and ROI analysis.

These mechanisms help improve development consistency, security, transparency, and productivity.

The project is maintained in a separate GitHub repository:

https://github.com/patilsanket1381-design/governed-ai-pipeline

**Branch:** main

**Latest Commit:** 6c4b391