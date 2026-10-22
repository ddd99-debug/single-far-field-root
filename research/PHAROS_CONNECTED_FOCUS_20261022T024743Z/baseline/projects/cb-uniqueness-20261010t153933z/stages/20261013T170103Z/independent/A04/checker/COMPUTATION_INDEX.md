# Stage11 bounded exact algebra index — checker sub42

Stage identity: stages/20261013T170103Z.
Allstop: 2026-10-14T05:01:03.796838UTC; this checker additionally returns
within 2700 seconds of launch record 2026-10-13T20:19:31.348429UTC
(deadline 2026-10-13T21:04:31.348429UTC). First tool clock was 20:19:42UTC.

Concrete question: do the complete accepted49bf recurrence and both full wall
substitutions give the claimed four high coefficients for arbitrary differential
symbols, with the actual primitive derivative imposed only at the final step?
No parameter samples, physical geometries, roots, radii or donors are searched.

Invocation (DEFAULT tier, project root):
`pharos compute computation/stage11_a04_checker_defect.py`

Independent implementation: epsilon=1/n, scale relative row j by n^-j,
compute exactly in the quotient ring modulo epsilon^4. Script enforces CPU
<=120 seconds and address space <=1 GiB in addition to the native wrapper.

Project-relative script: computation/stage11_a04_checker_defect.py
Project-relative output: computation/stage11_a04_checker_defect.json
Project-relative run log: computation/stage11_a04_checker_defect.log
Project root: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z.
A final hash manifest binds them. The algebra itself is
set out in HIGH_COEFFICIENT_RECONSTRUCTION.md; computer output is supporting
evidence, not the proof or a verifier acceptance.

Second concrete question: does the full n=-1 residue of the accepted rational
coefficient recursion equal the exposed whole pole expansion, and does the
weighted adjoint retain the COMPLETE B/R forcing in identity (22)?

Invocation (same DEFAULT tier and caps):
`pharos compute computation/stage11_a04_checker_residue.py`

The initial run completed its algebra but failed while parsing the author
appendix: splitting at the first '=' accidentally split 'n=-1' in its header.
No mathematical result from that failed run is credited. Both initial script
and log are preserved as stage11_a04_checker_residue_v1.py/.log. The corrected
parser skips that header line. Its rerun exited 0, with all six exact identity
differences zero. Corrected script, JSON and log use the unversioned residue
prefix. These are the only extra mathematical runs in this check.

The high-coefficient run exited 0: e6,e5 and both full derivative-formula
differences are zero, and all eight independently reconstructed wall/bulk
coefficients equal the exposed certificate. The residue run's six zero checks
include the complete raw pole polynomial and the full weighted adjoint identity.
Neither run sampled physical parameters. Every computation is terminal.
