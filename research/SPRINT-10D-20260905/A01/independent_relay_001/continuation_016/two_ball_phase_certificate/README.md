# Reproduction and provenance

Status: CANDIDATE pending a fresh independent verifier. No new verifier or Lean process was started in this branch.

Run the existing Python with `-B phase_certificate.py` in this directory. The only non-standard dependency is the already installed NumPy; its inverse and solve results are untrusted guesses subsequently enclosed by exact 1024-bit dyadic arithmetic. Actual runtime was about 42 seconds. The full actual output is phase_certificate_output.txt, and exact raw endpoints are phase_certificate_exact.json. `-B check_phase_exact.py` rechecks the core acceptance inequalities as exact Fractions and proves three convenient rational corollaries.

Before calculation, second_wall_phase/STATEMENT.md and PROOF.md were read in full. Copies are SECOND_WALL_STATEMENT.md and SECOND_WALL_PROOF.md. The previous frozen whole-system proof is copied as ROOT_CERTIFICATE_PROOF.md. Exact source hashes are SOURCE_SHA256.txt. dyadic_interval.py and root_certificate_library.py are unchanged copies of the corresponding frozen root arithmetic and solver implementation. All new calculations and outputs stay in this directory.

The separate derivative_budget.py calculation preceded the full interval run and used genuine infinite Legendre derivative weights. It is not a differentiation of the undifferentiated q error. The final phase run rechecks the finite inverse and the auxiliary-sphere/full-system scalar bridge, then inflates the finite first/second derivatives by strictly verified rational derivative-error bounds.

No new public sources were needed: the Legendre derivative bounds and higher weighted tails are derived in PROOF.md, while the unchanged parent bridge records its exact DLMF and primary translation sources. No installations, upgrades, environment mutations, Git or Goal operations, B tasks, or new helpers occurred. Frozen source directories were not changed. The existing Python is 3.12.14 and NumPy is 2.3.5; Python was always invoked with -B.

This is a local physical second-wall exclusion at any actual critical-circle root in the certified parameter box. It does not prove global inverse-obstacle uniqueness and is not an equal-far-field pair.
