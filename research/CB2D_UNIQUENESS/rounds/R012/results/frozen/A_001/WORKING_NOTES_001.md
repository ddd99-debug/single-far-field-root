# R012 A001 working record

Activation CB2D-R012-20261019T132542Z-e359a6e3. RH_MODE=RETHLAS_ONLY.
Fresh author A; requested gpt-6-astra/ultra; backend weights UNKNOWN.
History visibility: supplied frozen inputs and references in this sandbox only.
The current bounded user contract overrides generic memory/search and recursive-agent instructions.
No memory/search API, nested model, Git, Goal, service, configuration, or permission operation has been made.

## State recovered

Read the complete problem and R012 packet; R011 REPORT/PROOF_INVENTORY/REVIEW_SCOPE/CONTROL_AND_DELIVERY; MAIN003 in full (a truncated tail was reread); R001 complete-cell, exposed-geometry, boundary-order, full-source, dependency and erratum texts. Read R011 A001 section 3 and sections 5--7 to distinguish its old result. Exact ranges/hashes will be recorded in READ_LEDGER_001.json. A read is not a renewed independent audit.

Full X0/X2/N2/M/original remain open. No new spectral constant is sought.

## Attack A: full-kernel adjoint and a single directional far-field value

For a complete cell C with full boundary A union B, let g be an H^(1/2) trace zero on B (including the required endpoint compatibility). The Fredholm condition for an interior homogeneous Helmholtz solution with trace g is precisely

    <g, partial_n phi> = 0 for every phi in the full Dirichlet kernel E_k(C).

Extend g by zero to the other envelope arcs and let z be the mathematical outgoing exterior Dirichlet solution. With complex bilinear pairing and the original plane p=exp(ik d.x), Green reciprocity gives

    <q_*,g> = F_z(-d)
             = integral_boundaryOmega (g partial_nu p - p partial_nu z).

The normal derivative of z on ALL envelope arcs remains, even where g=0. The second original wall enters through B and the complete kernel. No nonzero value at -d has yet been established. Positivity of the total outgoing radiation does not imply a nonzero value at one prescribed direction.

Pressure test: the admissible adjoint trace space is infinite dimensional (only the finite full kernel is annihilated). Any complex linear functional on that space has nonzero vectors in its kernel. Thus there are nonzero mathematical outgoing adjoints with F_z(-d)=0 and positive total radiation. This is not a physical obstacle-pair counterexample; it invalidates only the proposed energy-to-one-direction inference.

## Attack B: complex characteristic tests and source-support growth

For rho.rho=-k^2, h_rho=exp(rho.x) is a mathematical homogeneous test. The actual complete cell identity is

    integral_A q_* h_rho = integral_B q_j h_rho.

Both sides, every arc and endpoint, and the entire regular source remain. A cutoff eta gives L(eta h_rho)=(Delta eta+2 rho.grad eta)h_rho. The Fredholm obstruction to correcting this cutoff is its projection onto the ENTIRE kernel, not just the actual two phases.

Investigate the unproved implication that a smooth exposed support point and nonzero actual q_* force a boundary-transform growth rate equal to the geometric support function. A single genuine disk under the ORIGINAL unit plane wave gives an exact pressure test: its far-field Fourier coefficients are 4i J_n(ka)/H_n^(1)(ka), which decay with two factorials. On complex characteristic directions their transform grows at most exp(O(exp(t/2))), whereas the naive boundary support scale is exp(c exp(t)). This is a method test using a one-obstacle exact solution, not a matching search or a proposed physical counterexample.

The detailed signs, Bessel bound, all-source identities, and limits are being derived for the final manuscript. No complete branch candidate exists at this point.
