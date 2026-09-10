# Actual failures and retained revisions

1. A combined source read (420127 and c7204e) exceeded the functions
output budget and truncated part of new/PROOF_NEW.md. The missing suffix
was actually read from line 361 in 0b48ff, overlapping the prior prefix.
No missing text is claimed to have been read from its hash.

2. The initial ELABORATIONS draft described analytic continuation on
the full exterior disk. Its real-Laplace estimate is only needed and
proved in a right-hand exterior intersection. I narrowed that sentence
to Re zeta>A0*t_max/2 AND |zeta|>gamma*t_max. This region contains
b+iy and connects to the initial large positive real half-plane.
The complete prior draft is retained as
ELABORATIONS_v1_before_domain_precision.md, and an exact text diff
is written by the sealing script. This is an author-draft precision
correction, not a change to the native candidate.

3. The first patch for that sentence failed because its expected line
break did not match the actual draft. The failed apply_patch made no
change. Actual read 0b28c6 located lines 238--244; copy 06bbed saved
the preceding bytes, and the following patch succeeded.

4. The exact mathematical diagnostics had one run, e06a5a exit0.
No failed arithmetic test or native code rerun is hidden.

The literal finite-pole boundedness issue in the native ADVERSE_CHECKS
item 12 is retained in AUDIT and ELABORATIONS E6. No native file was
rewritten to remove it.

