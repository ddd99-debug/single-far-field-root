# Preserved packaging guard error

Running save_amendments_and_math_aliases.ps1 returned exit1, `Immutable alias exists`, at its line11. The two current root amendment aliases were present and byte-identical to their inputs when inspected; they were not overwritten. The mathematical .jsonl alias was not yet present. The v2 script retains and checks existing exact aliases, copies only the missing mathematical output, and records all hashes. This is a packaging/tool guard outcome, not a mathematical rejection, permission bypass, code certificate or changed proof.
