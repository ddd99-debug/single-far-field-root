# C075 actual execution errors

No mathematical rejection, fresh tool failure or native execution failure has occurred at preparation time. New actual failures will be recorded additively with their scope; inherited error records remain unchanged.

C075 root publication text preparation reached an existing local RESUME.md and stopped on its no-overwrite guard. Existing contents were preserved. The helper was changed to allow only byte-identical prepared texts and append the new safe checkpoint to the existing RESUME; no mathematical input, return or old evidence changed. This is a preparation error, not mathematical rejection.
The first safe preparation retry also stopped because its newly generated observed_utc differed from the preserved STATE_DELTA. The helper now reuses that original preparation timestamp; no preexisting file is overwritten.
