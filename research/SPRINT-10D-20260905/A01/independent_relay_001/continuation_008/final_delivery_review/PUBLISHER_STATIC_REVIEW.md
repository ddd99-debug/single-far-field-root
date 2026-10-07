# Static check of the actual same-comment publisher

Status: PREPUBLICATION PENDING. The full private publisher
.runtime/github_continuation008.py was read, not executed or imported.
No credentials were requested and no API call was made by this review.

The publisher resolves the history-placement question precisely. Its
publish operation PATCHes the existing comment with ID 5585525216.
It first checks that this comment equals the saved old body, that the
Issue body equals the entry input, and that all comment IDs and bodies
still equal the entry input. It then builds the new report and appends
the exact old body string inside a details section. Therefore the
sentence saying the prior report is preserved below is appropriate for
this actual publication method. The earlier conditional recommendation
for a hypothetical new-comment method does not apply and is withdrawn.

The readback operation verifies the whole resulting comment against
the saved rendered report, with exactly the prescribed first CI-marker
replacement. It also checks old-body containment, the complete PR body
and expected title, the Issue body, and all other comment IDs/bodies.
Thus old-body containment alone is not being used in place of equality
of the full assembled report. The old text is appended verbatim as a
string, with only the surrounding details markup added.

A minimal local metadata check, without reading old mathematical
narratives, found the saved old comment ID was 5585525216, its body
had 13900 characters in the local PowerShell string representation,
and it contained zero copies of the new CI pending marker. The entry
input had seven comments, below the publisher's requested page size
of 100. Consequently the first-marker replacement and single comment
page have no ambiguity for the actual input inspected here.

The publisher's gates compare the actual local and remote HEAD and
require the saved final validation and committed-tree records to agree
with that HEAD. The later readback also requires a clean working tree.
These are source-level observations, not claims that the commands have
run or the actual checks have passed. The final generated report bytes,
native M49 outcome, exact published body, remote status and CI results
still require the controller's actual observations and final binding.

No remaining publication-scope objection was found in this same-comment
mechanism. The code does not create a new comment and does not merge
the PR. This review remains a pending static preflight, not a final
publication receipt.
