# C014 half-space helper: resume / handoff

Date: 2026-09-09. Author context: bounded internal Device A mathematical helper. B was not read or operated. Only this new `.runtime/c014_halfspace_test/` directory was written. No Git mutation/publication, goal change, install, upgrade, additional paid API, nested agent, native verifier, or Lean call was made.

Read first: STATEMENT.md and PROOF.md. SOURCES.md records the public identities actually read. RESEARCH_NOTES.md separates the monopole control, completed cap attack, and open bridges.

**Stable deliverable:** exact C_c^infinity compact-source counterexample to the proposed absence of an analytic zero cap above a source-supporting plane. It works for every fixed k>0 and coefficient-one exp(ikz), with the entire source at height <=H-1/(4k) and an analytic cap strictly above H whose vertical normal component exceeds sqrt(3)/2.

**Main construction:** physical sound-soft sphere series about c=(0,0,H-1/(2k)), radius a=1/k; exact spherical-function estimates prove it continues to all r>0; a flat cutoff between radii a/8 and a/4 yields a smooth active source; outgoing uniqueness proves the resulting field is precisely its fundamental-solution convolution. The full sphere crosses H, so this is a cap counterexample only.

**Angular interface:** for any compact finite-order distribution source strictly below H, the scattered tangential amplitude is an L^1 function with integrable inverse-square-root grazing behavior and exponential evanescent decay. The trace need not be L^2. Nonzero source fields cannot have identically absent evanescent spectrum. Physical smooth sound-soft fields admit this representation by their compact surface-source formula.

**Closed-boundary comparison:** full CLOSED is unresolved. Real and imaginary components are independent on every nonempty upper open set, so a closed smooth zero domain must have Dirichlet eigenvalue multiplicity at least two. This obstruction is rederived only as a comparison and is not claimed new. A full spherical zero boundary above H is impossible even at repeated eigenvalues.

**Original problem remains unresolved:** one physical ball and one active compact source are not two physical obstacles. No sound-soft obstacle below H realizing the retracted source field is supplied. The most obvious small ball fails by an exact nonzero l=0 coefficient.

**Verification status:** author-side rigorous proof packet, awaiting controller's fresh independent native verification. No RETHLAS_VERIFIED, COUNTEREXAMPLE_VERIFIED, HORIZON_LEAN_VERIFIED, or original-goal PASS is asserted by this helper.

**Controller review priorities:** inspect the exact positive |h_l|^2 identity and majorants; uniform radiation for the full series; cutoff smoothness/source sign; preservation of exp(ik c_3) phase factor; distributional grazing limit; distinction between source-support height and the actual obstacle height. No further helper work is needed unless those checks expose a gap.
