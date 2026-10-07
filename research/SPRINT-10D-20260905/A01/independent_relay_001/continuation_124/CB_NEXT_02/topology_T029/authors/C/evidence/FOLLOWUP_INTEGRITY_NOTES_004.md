# Follow-up integrity script lineage

bind_followup004.ps1 was written with a malformed unquoted placeholder key in its ordered hashtable. This was noticed before execution. It was NOT executed and produced no runtime result. Its bytes remain intact under the append-only instruction.

bind_followup004_v2.ps1 is the corrected executable source, written as a separate file. Only v2 is invoked. Its actual returned output is saved separately. The change is artifact-integrity bookkeeping only; it changes no mathematical source, argument or assessment. All original checkpoint files and both ROOT input texts remain unchanged.
