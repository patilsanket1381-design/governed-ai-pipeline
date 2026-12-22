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