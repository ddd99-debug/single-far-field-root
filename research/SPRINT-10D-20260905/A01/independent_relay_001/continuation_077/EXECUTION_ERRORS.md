# C077 preparation observations

An initial batched read exceeded the orchestration output budget. The affected RESULT was already read in the same original task, and is re-read separately for this stage; truncated text is not claimed as newly read. No old input or evidence changed.

A post-compaction read treated stored C077_P (the phase path) as the publication root and found no AGENTS.md there. The actual publication AGENTS.md was then read at its explicit path. Early optional reads of not-yet-created RESULT and a guessed axial-test filename failed; actual POST_REVIEW_PHYSICAL_LIMIT_TEST and POST_LOCAL_DECISION were then read. These were read-only path/timing errors, not mathematical rejection or missing evidence concealed as read.
