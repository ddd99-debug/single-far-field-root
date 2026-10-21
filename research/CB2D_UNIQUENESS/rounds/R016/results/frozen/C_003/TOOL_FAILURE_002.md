# Preserved patch-path failure

While adding VISIBLE_ROLE_PROMPT_002.md, one malformed apply_patch request
also contained an unintended extra file path outside the authorized cwd:
G:/CB2D-R001-20261016/research/CB2D-R001-20261016/unused_002.tmp.
That extra action was not authorized by the user and should not have been
included. It was not needed for any mathematical or packaging work.

The actual tool return was:

    Script failed
    Script error: Exit code: 1
    Failed to create parent directories for G:\CB2D-R001-20261016\research\CB2D-R001-20261016\unused_002.tmp

The intended in-results prompt file was written before the failure and was
then checked in place. There was no retry, permission request, escalation,
or outside-workspace inspection. The failed extra path is not used by any
derivation or computation. This record preserves the failure rather than
claiming that every attempted path was inside the workspace. No external
filesystem success is asserted.
