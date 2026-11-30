# Test Buildkite PR comment triggers

This demo needs one Buildkite agent with Python 3.9 or later. The job names
are placeholders, and both jobs run only `echo`.

1. Connect your existing Buildkite pipeline to `yenuo26/Testcase`. In its Steps
   editor, use the command `buildkite-agent pipeline upload .buildkite/pipeline.yml`
   if it does not already upload that file. The entry step should use a queue
   with an available agent.
2. In the pipeline's GitHub settings, enable PR conversation comments in Code
   trigger mode. Set the command word to `/ci-cuda` and matching to `contains`.
   Have the repository webhook deliver **Issue comments** and **Pull requests**.
   To test multiple comments on the same PR head, turn off duplicate-build
   skipping for the same commit and branch on this test pipeline.
3. Open a PR from a branch that includes this demo after the webhook is active.
   In the PR conversation, post `/ci-cuda first-job` as a trusted commenter.
   Then try `/ci-cuda second-job` in a separate comment.

Each comment build should contain the `Select demo jobs` bootstrap and exactly
one of `first-job` or `second-job`. A regular build should contain both demo
jobs. `/ci-cuda unknown-job` should fail the bootstrap before uploading jobs.

Keep this experiment on the Testcase pipeline. Its test commit statuses can
remain enabled.
