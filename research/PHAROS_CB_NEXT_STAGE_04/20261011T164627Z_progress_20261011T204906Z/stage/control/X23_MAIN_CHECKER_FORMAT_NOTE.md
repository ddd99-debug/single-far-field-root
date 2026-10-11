# X23 independent checker input-format correction

The first main checker invocation stopped with KeyError: content while reading
the author's predecessor FACT_<id>.json files. Those files contain the structured
fact object directly, whereas the fresh main readback is a full MCP envelope.
The unwrap function now accepts both actual formats. This was a checker input
format exception, not a native fact failure or a mathematical discrepancy.
No submission, accepted source, graph record or verifier log was changed.
The original error is retained in the main transcript and recorded here.
