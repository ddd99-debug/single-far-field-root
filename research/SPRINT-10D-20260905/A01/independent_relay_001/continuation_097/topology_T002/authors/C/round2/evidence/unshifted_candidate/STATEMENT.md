# C097 Role C round2 — finite reflected pair excluded by curved-edge compatibility

Complete scoped author candidate. Independent review and verifier: NOT_SUBMITTED by author. RH_MODE=RETHLAS_ONLY; gpt-6-astra/ultra requested, effective backend UNKNOWN. First Role C packet remains immutable and its crossing-angle result is acknowledged as old C033 scope.

## Fixed hypotheses and actual geometry

Fix the original k>0 and d in S2, and keep p(x)=exp(i*k*d.x), coefficient one. Choose an orthonormal frame with e1 perpendicular to d and e3=d. Let R be reflection x1->-x1. For a>0 and rational tau in[1/16,1/8], define

    rho±(omega)=a[1±omega1+(1/2)omega1^2+tau*omega1^2*omega2*omega3],
    D±={r*omega:0<=r<rho±(omega)}.

The notation includes the origin; it defines an ordinary open star-shaped material. Both materials are smooth, finite, nonempty, path connected, simply connected, with connected own exteriors and connected full boundaries. They are reflected, nonnested SC materials, hence also CB. Their only boundary intersection is the circle omega1=0,r=a; it is transverse with constant outward-normal angle pi/2. They have no shared open wall and no hidden common-fluid component. For this finite nonzero tau interval, their centered second moments have three distinct eigenvalues, so neither has a continuous rotation symmetry.

For each sign let U±=p+s± be its actual sound-soft field on its whole own exterior, zero on every actual material wall, with s± alone outgoing and the task's complete complex far-field normalization.

## Scoped conclusion

If the complete far fields of D+ and D- agree for this original p, then lambda=(ka)^2 is algebraic over Q. Consequently they have unequal complete far fields whenever lambda is transcendental.

In particular choose the explicit finite endpoint

    tau=1/8,
    lambda=100+sum_(m=1)^infinity 10^(-m!),
    a=sqrt(lambda)/k.

Then ka>10, both materials satisfy all stated legal hypotheses, and their actual complete far fields differ. No small-body, simple-spectrum, nonresonance, axial symmetry, free incident load, finite angular cutoff, or nearby matched-base assumption is made.

## Dependency and evidence boundary

The finite-boundary-order lemma is imported with its exact full hypotheses from the newly pinned C033 proof (SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c), not from a verdict. Exterior covariance and all-mode Rellich are rederived in PROOF.md. The new carrying calculation is the higher-order compatibility equation around the closed crossing circle, for every possible leading order N=2mod4. Its exact arbitrary-N recurrence, finite-degree identity certificate and raw exact-arithmetic outputs are in JET_COMPATIBILITY.md, edge_identity.js and evidence/edge_identity.json. No physical modes are truncated.

The proposed earlier epsilon1/sqrt3 pair is separately screened out by a standard mixed-angle reflection-parity obstruction. The present pi/2 family passes that leading test and old C033's rational-angle test. Neither earlier exclusion is being re-labelled as the present mechanism.

## Scope and first open arrow

This is a complete exclusion of a precisely defined finite nonnested family at transcendental lambda. It does not construct equal data or decide the full CB/SC targets. It does not assert exclusion at algebraic lambda, at arbitrary irrational tau, or for other crossing angles/geometries.

First open arrow: determine whether the surviving algebraic-lambda cases can satisfy the complete higher-order and original-plane exterior Cauchy conditions. The necessary edge equation is never claimed sufficient for matching.

Reproduce the exact calculations by running node on edge_compatibility.js, edge_identity.js and geometry_moments.js in this round2 directory. PROOF.md supplies the global contradiction and the explicit transcendental scale without invoking a numerical spectrum.
