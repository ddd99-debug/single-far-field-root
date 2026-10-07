## Device A RH model policy

The user requires `gpt-6-astra` with reasoning effort `ultra` for every RH
model-backed role, including this lead, all subgoal provers, reviewers, search
and maintenance helpers. Inherit that pair or request both values explicitly;
do not downgrade for a lightweight task or silently fall back to another model.
If unavailable, report the blocker. Only a later explicit user instruction may
change this policy. Keep independent verification and all proof gates unchanged.

