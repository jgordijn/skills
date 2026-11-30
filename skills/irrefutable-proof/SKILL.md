---
name: irrefutable-proof
description: "Use when verifying a change, demonstrating that a feature works, or preparing or updating a pull request. Gather direct, inspectable evidence of real outcomes and write a PR description with little text and the proof visible: claims, screenshots, videos and the proving lines in view, only raw data collapsed."
---

# Proof on pull requests

Give the reviewer irrefutable proof that the change works now: direct, inspectable evidence of the claimed outcome, not an assertion that the implementation is correct. The reviewer should not need to retest the feature to discover whether it works.

The reviewer reads the description before the code. The proof is the most important part of it, so the proof stays visible. Make the description short by cutting text, not by hiding evidence: the reviewer sees each claim and the evidence for it without a click. Only raw data (full requests, responses, logs) is one click away.

## Shape of the description

Keep the text outside the Proof section to about 5 lines: what changed and why, and the ticket link. If the repository has a PR template, put the summary in its description slot and keep its checklist; leave out template sections that the Proof replaces, such as "Before" and "After". When you update an existing PR, replace the summary and Proof in place; do not append to them.

````markdown
<What changed and why, 1-2 sentences. Ticket link.>

<Optional: up to 3 bullets for decisions or dependencies a reviewer would question, one line each.>

## Proof

Tested at `<short sha>` on <local / CI / tst>, <setup: booted service, real Postgres, ...>.
Not verified: <limits, or "nothing material">.

| Scenario | Expected | Observed |
|---|---|---|
| Create rule with 2 stores | `stores` has 2 IDs | ✅ 2 IDs returned |
| Stale store ID | browse still returns | ✅ entry is `null`, rest intact |

<video URL of the whole flow>

### Create rule with 2 stores

<Steps, one line.> `createRule(storeIds: [s1, s2])` → `"stores": [{"id": "s1"}, {"id": "s2"}]`

![Rule form with two stores](./rule-form.png)

<details><summary>Full request and response</summary>

`POST /graphql`

```json
<request, exactly as sent>
```

HTTP 200

```json
<response, trimmed to the fields that prove the claim>
```

</details>

### Stale store ID

<same structure>
````

Rules for the visible part:

- Each table row has a visible subsection with the same name: one line of steps, the line of the request or response that proves the claim, and its screenshots.
- Screenshots and videos are visible, next to the claim they prove. Show each screen once.
- The proving line is inline code or a code block of at most about 5 lines. Full requests, responses, logs, and stack traces go in a `<details>` block at the end of the subsection.
- No repeated content and no prose that the table or a screenshot already says.
- Do not explain the implementation. The diff does that. Explain only decisions the diff cannot explain, one line each; put a longer rationale, open questions, and review notes in `<details>`.

Rules for the evidence:

- Each subsection states the exact steps or commands used.
- Leave a blank line after `<summary>` and before `</details>` so fenced code renders.
- Trim evidence to what proves the claim: request the fields that matter, cut unrelated response fields and log lines, and say when you cut something.

## Demonstrate the outcome

Exercise the real application through the interface affected by the change, from the initiating action to the observable result. Verify the result, not just a successful command, response code, or intermediate screen. Mock-ups and mocked behavior do not prove real integration.

- **UI changes:** a screenshot of every changed screen and a short video showing the feature being used from start to finish.
- **API changes:** method, path, parameters, the request and response shapes that changed, an example call, and the response it actually returned. Verify resulting state or side effects where applicable.
- **Other changes:** command output, logs, rendered output, or other direct evidence of the changed behavior.
- **Bug fixes:** reproduce the failure before the fix and show the same scenario succeeding afterward. Explain if reproduction is unavailable.
- **Performance changes:** show before-and-after measurements using the same workload and conditions.
- **Refactors:** compare affected behavior before and after the change.

Scale the evidence to the change's impact and risk. Cover the main outcome, relevant failure or boundary cases, and affected existing behavior, usually 2-5 table rows. Do not add an exhaustive matrix unrelated to the change.

Identify the tested revision and environment, and name fixtures or mocked dependencies. Distinguish local, CI, preview, and production evidence. Passing tests support only the behavior they cover.

Inspect the evidence yourself before attaching it. After changes that affect a demonstrated result, rerun the relevant checks and refresh the evidence.

## State the limits honestly

List failures, blocked checks, and unverified behavior in the visible part. Never fabricate output or present an unrun check as passing. If a material outcome remains unverified, say so rather than claiming the change is proven.

Proof supports code review; it does not replace scrutiny of load-bearing code or authorize merging, deployment, production access, or installation.

## Attach media

Write the body to a file and reference each local file where it belongs, for example `![Rule form](./rule-form.png)` under its scenario. Write a video as `![Flow video](./flow.mp4)` on its own line; `gh` turns it into a bare asset URL, which GitHub plays inline. Then run `gh pr edit <pr> --body-file body.md --attach ./rule-form.png --attach ./flow.mp4`; `gh` uploads the files and rewrites the references. Without a body flag, `--attach` appends the media to the end of the body.

Remove secrets and private customer data before sharing evidence. Never commit PR media or link `raw.githubusercontent.com`; private repository images do not load there.
