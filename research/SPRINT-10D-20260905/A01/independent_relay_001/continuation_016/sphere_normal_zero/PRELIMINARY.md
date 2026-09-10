# Fresh preliminary — sphere normal derivative

Read only the supplied exact ORIGINAL_PROBLEM.md and rh-workflow SKILL.md. No old mathematical artifacts read.

Mechanism selected: a sound-soft ball with coefficient-one incident plane wave. At radius a, use the usual outgoing spherical Hankel partial-wave solution. A simultaneous real/imaginary zero of its boundary normal derivative at a real interior latitude would be a whole critical circle by axial symmetry. Such a circle would disprove a universal isolated-critical-points assertion, but would not yield two same-data obstacles.

Expected independent derivation: U(r,mu)=sum (2l+1)i^l [j_l(kr)-j_l(ka)h_l(kr)/h_l(ka)]P_l(mu). Differentiation and j_l h_l' - j_l' h_l=i/x^2 give q=-i/(ka^2) sum (2l+1)i^l P_l(mu)/h_l(ka). Need independently check the Wronskian sign and all roots/tails.

Plan: use scipy high-degree Hankel stable enough for initial dimensionless root search, then mpmath independent precision and analytic infinite-tail estimates plus an interval root certificate if viable. Floating residuals and finite truncation roots remain diagnostic only. No claim on root absence from sampling. No mathematical verifier or Lean run is claimed in this lane.

Scope: fixed k and arbitrary radius a=x/k transfers any dimensionless root, with coefficient one preserved. Root in mu∈(-1,1) gives nondegenerate latitude circle.
