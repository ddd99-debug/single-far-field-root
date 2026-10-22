# Transparent native readback format note

The native pause succeeded and was read back PAUSED. An archival check initially expected an `id` key absent from thread/goal/get and stopped before writing any delivery/state records. The actual API identifies the existing Goal by threadId plus preserved objective/tokenBudget/createdAt. The check was corrected to that real schema; no second pause, model call, Goal creation or record alteration occurred. Original receipt is preserved byte-exact.
