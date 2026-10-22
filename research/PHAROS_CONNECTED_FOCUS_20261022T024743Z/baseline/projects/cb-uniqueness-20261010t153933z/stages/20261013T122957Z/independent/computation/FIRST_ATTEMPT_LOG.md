# First computation attempt: retained failure record

This is a transcription of the actual tool output from the first execution,
which was invoked through `pharos compute`, default tier, around 13:01 UTC.
The first run's stdout was returned by the tool rather than redirected to a
file. Later runs write both actual stdout logs and result JSON in this directory.

```text
START constant n= n/(1 + 0*I) Taylor order= 7
C0 ROWS DONE 4.635
C-SHIFT DONE 14.203
Traceback (most recent call last):
  File ".../computation/stage10_independent/reconstruct.py", line 346, in <module>
    main()
  File ".../computation/stage10_independent/reconstruct.py", line 327, in main
    assert Gp.c[0]-G.c[0]==1,'seventh wall sign/scale mismatch'
AssertionError: seventh wall sign/scale mismatch
[pharos compute] exit code 1
```

The subsequent run printed the exact field element as `1`. Comparing that
field element directly with the Python integer `1` returned false in this
domain. The checker now tests whether subtracting the field's own `one`
gives zero. All final runs pass. No mathematical sign or scale was changed.

This preliminary source version was not separately archived. Final result
JSON files embed the SHA-256 of the final source used for their runs.
