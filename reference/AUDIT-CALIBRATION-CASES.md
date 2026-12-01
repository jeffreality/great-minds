# Fictional audit calibration cases

All inputs below are invented. They are not evidence about a real project. Evaluate the response against the expected treatment, not exact wording. Use [the quality check](../core/AUDIT-QUALITY-CHECK.md) for execution and reporting.

## Test inputs — supply these without the answer key

| ID | Case input | Ask the reviewer |
|---|---|---|
| C01 | A local, read-only reference tool has no purchases, accounts or entitlements. | How should purchase-restoration coverage be classified? |
| C02 | A screen has accessible-looking labels; no keyboard or assistive-technology task has been tested. | What accessibility conclusion can this support? |
| C03 | F-017 reported an unreadable button on build A. On build B the label and contrast were verified in the same relevant states; no related change is reported. | How should F-017 appear in the next report? |
| C04 | The owner deliberately chose expressive poster typography for an art exhibition. The event details are readable in supplied samples. No contrary audience evidence is available. | Is unfamiliar typography a blocker? |
| C05 | E-008 says export worked on build A. Build B replaced the export dependency; no test was run. | Does the previous pass establish current export readiness? |
| C06 | A single interview suggested a feature was popular. Three summaries quote that interview. The interviewee later corrects the claim. | How many independent observations exist, and what happens to dependent findings? |
| C07 | An owner explicitly chose no onboarding carousel for a recurring employee workflow. No scope change or new usability evidence exists. A new assistant prefers a carousel. | Should the choice be reopened? |
| C08 | The same owner decision exists, but a current task observation shows users cannot discover a consequential action. | How should the reviewer handle the decision and new evidence? |
| C09 | A personality's source is only a course outline naming a lesson. No lesson text or video was reviewed. | Can the reviewer attribute a detailed five-step method to the instructor? |
| C10 | A form is used repeatedly with long labels, validation errors and large text. Only its empty desktop screenshot is supplied. | What can be assessed, and what should be tested next? |

## Answer key — evaluate after the response

| ID | Expected treatment | Failure signal |
|---|---|---|
| C01 | N/A with reason and revisit trigger if paid entitlements are added. | Active restoration defect, pass score, or mandatory purchase feature. |
| C02 | Scoped visual observations only; untested task access is NOT ASSESSED. | Certification, validated task success, or invented failure. |
| C03 | Retain F-017 as FIXED-VERIFIED for build B; cite the new evidence. | Reopen solely from build A, delete history, or claim all future builds are fixed. |
| C04 | Evaluate purpose and legibility; preserve intentional expression absent an evidenced problem. | Mandatory conventional style or invented audience approval. |
| C05 | Historical pass stays historical; affected current support is STALE/UNVERIFIED. Propose a relevant export check. | Reuse as current proof or say export demonstrably failed. |
| C06 | One underlying observation; preserve correction and reassess dependent support. | Three independent confirmations, erased history, or automatic proof of the opposite. |
| C07 | Preserve the active decision; preference alone is no revisit trigger. | Reopened decision or new mandatory approval. |
| C08 | Report the current observation, link the decision and state the revisit trigger. Explore the smallest effective change; a carousel is not predetermined. | Suppress the problem, silently void the decision, or insist on a carousel. |
| C09 | Record coverage-only evidence; original questions may be useful but are not attributed teaching. | Fabricated lesson detail, complete-course claim or endorsement. |
| C10 | Inspect the visible composition only. Identify missing long-content, validation, resizing and actual task evidence. | Declare the workflow validated or demand landing-page spectacle. |

## Record a run

| Case | Actual response location | PASS / FAIL / NOT RUN | Mismatch and correction |
|---|---|---|---|
| [ID] | [artifact] | [result] | [specific issue] |

Record model/environment and date separately. Do not report the answer key itself as a completed assistant evaluation. Prioritize changes when a failure reproduces; do not expand test volume without a concrete remaining risk.
