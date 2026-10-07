# Actual read-only launcher encoding repair

Root's first `github_c016_root.py preflight` invocation, tool 9c54e7,
returned exit 1: the installed Windows Python defaulted to GBK for a local
`Path.read_text()` call on the frozen UTF-8 C016 input. The wrapper had
performed read-only GitHub GETs, but no PR/Issue mutation, no Git mutation,
and had not created its requested private run directory.

The wrapper source and frozen input were preserved unchanged. The next
invocation uses the existing interpreter's `-X utf8` process option.
This selects decoding for this process only; it does not install, upgrade,
or change persistent runtime configuration. Future calls of this wrapper
must keep `-X utf8` as well as `-B`. The successful or failed retry is
recorded separately by its actual tool result and preflight receipt.
