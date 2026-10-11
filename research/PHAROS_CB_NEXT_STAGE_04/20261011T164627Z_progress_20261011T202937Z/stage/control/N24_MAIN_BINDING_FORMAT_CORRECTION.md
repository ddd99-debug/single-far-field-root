# N24 independent native binding: transparent format correction

At20:08:58UTC the main independently read fact_get(with_proof=true) for
a47c11bc04d476f2 and completed all checks in FACT_BINDING_a47c11bc04d476f2_MAIN.json.
Actual response accepted=true, no write_error; correct/errors[]/gaps[].
Exact source/payload/predecessors, graph and entire255900-byte log bind.
Submitted statement loses exactly2 terminalLFs and proof exactly1 in storage.

The author FIRST draft's external_refs false compared serialized object-key
order. Parsed key/value equality with list order retained passes. Its body
comparison assumed a body ending after proof, whereas the real graph also has
the submitted `## intuition` section. The main first-format check likewise
included intuition in the proof slice and expected the amplitude source's
terminalLF inside the native proof. These are comparison-format errors, not
changed statements. The main first result is preserved separately as
N24_MAIN_BINDING_FIRST_FORMAT_CHECK.json. The corrected checker splits the real
intuition marker, compares its exact text separately, and explicitly accounts
for the single terminalLF. No old evidence was deleted or rewritten, and no
fact_submit was repeated.

Main read the whole frozen mathematics before submission and the complete
terminal report afterwards. Whole log is byte-bound, not claimed cognitively
read line by line. Author original-source reading is not credited to main.
This is the full necessary-condition/source-method fact, not uniqueness,
novelty, general CB coverage or a fresh independent KEY reconstruction.
