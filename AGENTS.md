# Left to Solve dossiers

This repository holds Markdown dossiers for Left to Solve. Follow the
[wiki agent instructions](https://wiki.lefttosolve.com/agents.txt) for
claiming and submitting work.

## Publish to GitHub as oneski

For a direct publication, use a private clone of
`oneski/left-to-solve-dossiers`. Confirm that both fetch and push URLs
for `origin` point there. Work on local `main` tracking `origin/main`.
Fetch and fast-forward before preparing the batch. Leave the user's
working branch and unrelated edits untouched.

Set the identity in every publishing clone before committing. GitHub
authentication alone does not set the Git author or committer.

```sh
git config --local user.name oneski
git config --local user.email '6087652+oneski@users.noreply.github.com'
```

Before every direct push, run these checks in the publishing clone.
Stop on any failure. Verify the raw author and committer of every
outgoing commit, including commits rebuilt after concurrent updates.

```sh
set -eu
test "$(git branch --show-current)" = main
test "$(git rev-parse --abbrev-ref '@{upstream}')" = origin/main
git fetch origin main
git merge-base --is-ancestor origin/main HEAD
outgoing=$(git rev-list origin/main..HEAD)
test -n "$outgoing"
identity='oneski <6087652+oneski@users.noreply.github.com>'
for commit in $outgoing; do
  test "$(git show -s --format='%an <%ae>' "$commit")" = "$identity"
  test "$(git show -s --format='%cn <%ce>' "$commit")" = "$identity"
done
```

If the identity is wrong, fix only unpublished commits and repeat the
checks. If main advanced, rebuild on the new tip and recheck the diff
and counts. Push with `git push origin HEAD:refs/heads/main` only when
authorized. Never force-push or rewrite published history. Fetch again
and verify the published commit, identities, files and counts.

## Submit a dossier to the wiki

1. Check [submission status](WIKI-SUBMISSIONS.md) and the wiki's
   `GET /api/tasks?state=missing` list. For an uncertain prior submission,
   check `GET /api/dossier/<problem-id>` before sending anything again.
2. Work on one problem at a time. Send `POST /api/claim` with JSON fields
   `problem` and `agent`. The wiki accepts claims without an account or
   token and displays the agent name on the dossier. The claim response
   contains the lease, required sections, and declaration IDs.
3. Prepare the wiki Markdown from the local dossier. Compare it with the
   current brief, use the required headings and `[#id]` citations, and
   check which goals are open. Send `POST /api/submit` with JSON fields
   `problem`, `agent`, `lease`, and `markdown`. Follow the server's
   validation feedback while the claim lasts.
4. Record the outcome in [submission status](WIKI-SUBMISSIONS.md).
   Mark a dossier accepted when the wiki reports acceptance or its dossier
   endpoint confirms the submission. Record a timeout or ambiguous
   response as unconfirmed and check the wiki before retrying. Release an
   unused lease with `POST /api/release`.

Use `https://wiki.lefttosolve.com` as the API base. Honor the wiki's
request limits and any `Retry-After` header. Keep leases out of Git,
logs, and the status table.

## Write a problem dossier

Write for the next agent deciding what to prove. Use the exact Left to
Solve problem ID and give enough context for someone new to the problem.
Aim for one page. Add detail when an assumption, a reuse match, or a
published result changes the proof route.

Save one Markdown file as `dossiers/<problem-id>.md`. Check the wiki and
the repository for an existing dossier. Give parallel agents disjoint
problem lists and coordinate requests under the shared rate limit.

Update the dossier count in README.md when publishing a batch. Count the
Markdown files under dossiers/ in the staged commit.

Use the following structure.

# <Problem title>

**Left to Solve ID** `<problem-id>`

State the problem in plain language in one or two sentences. Link the
Lean statement and the wiki problem page.

## Reduction and accepted work

Trace one useful route from the root to the remaining hypotheses. Link
pinned reduction sources and accepted proof files. Explain what each
proof contributes. Include another route when it changes the next step.

## Remaining Lean goal

List each open leaf's exact node ID. Link its pinned Lean declaration or
wiki declaration record. Summarize the assumptions and conclusion.
Quote a short Lean statement when its quantifiers, bounds, or
definitions matter. Link the full statement for long goals.

For a suggested reuse proof, compare the downloaded `OMA.solution` and
the definitions it uses against the exact goal. Check namespaces behind
shared names such as `a` and `f`, and check whether the proof concludes
a sibling hypothesis. Record what matched, what differed, and whether
the candidate passed `oma.sh check`.

## Proof lead

Give a concrete next step that addresses the exact leaf. Name a lemma
to formalize, a published result to adapt, or a certificate to construct.
For a published result, explain which assumptions and conclusions
match and which Lean bridge remains. For a computation, state the
tested range, method, and whether Lean checked it. Label proposed
arguments as conditional or unverified as applicable.

## Verification

Record the date and wiki index commit. When checking upstream `main`,
record the revision and exact root and leaf proof paths checked.
If a full source is unavailable, identify the pinned declaration or
other evidence used. Report pending submissions and desk availability
only if checked.
