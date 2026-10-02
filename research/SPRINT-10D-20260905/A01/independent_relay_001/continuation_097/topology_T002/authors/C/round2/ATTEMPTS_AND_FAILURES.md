# Preserved attempts, errors and scope corrections

## Immutable first packet

The original authors/C packet is unchanged. It contains the sphere/ellipsoid application and angle argument, its early wrong endpoint3/sqrt(29) corrected to sqrt(3/8), its exact rational-angle local countermodel, and its original tool failures. ROOT_CONTRIBUTION_CORRECTION establishes that C-angle and E are already C033 scope. This round2 does not relabel them as new rigidity.

The local countermodel remains essential: for n>=2,

    u(x,y,z)=Im((x+i*y)^n)*exp(i*k*z)

is a nonzero entire Helmholtz solution with zero planes at rational angles. Its real and imaginary parts are independent on every nonempty open set. It is not a finite-obstacle p+outgoing field. Thus rational two-wall jets alone do not imply zero or physical matching.

## Initial pi/3 reflected proposal: screened, not main contribution

The proposed rho±=a[1±w/sqrt3+tau*w^2*omega2*omega3] is positive and nonnested with a constant pi/3 normal angle. Reflection preserves p. If equal data held, the actual common-fluid response would be reflection-even. The leading transverse even harmonic term, measured from the outward radial axis, is proportional to cos(n*phi); its common-wedge rays have phi=±pi/3. No integer n has cos(n*pi/3)=0. This is the mixed Dirichlet/Neumann parity screen, with planar public precedent.

An early geometry line omitted epsilon in the spherical gradient. The corrected gradient is ±a*epsilon*e1 and the full normal formula is preserved in GEOMETRY_AND_EQUATIONS.md. This calibration was deliberately replaced by a surviving pi/2 geometry.

## Unshifted pi/2 attempt, preserved verbatim

The first surviving family was rho±=a[1±w+w^2/2+tau*w^2*omega2*omega3]. It admits leading degreesN=2mod4. Its b=tau*cos psi*sin psi changes sign, so the principal coefficient b(1+2b) degenerates at four seam points. A derived arithmetic-scale candidate used finite smooth-jet resonance at those points, followed by opposite energy inequalities. It claimed exclusion for rational tau in[1/16,1/8] and transcendental lambda, and retained all algebraic lambda as a possible remainder. It did not create a matched base.

The then-current STATEMENT.md, PROOF.md and JET_COMPATIBILITY.md were copied unchanged to evidence/unshifted_candidate/ before revision. The original scripts edge_compatibility.js, edge_identity.js, geometry_moments.js and original raw outputs remain. This candidate is superseded by the shifted all-scale theorem; it does not inherit review or acceptance. Its rational-tau/transcendental-lambda hypotheses do not constrain the final theorem.

## General-derivative bug and correction

The unshifted code intentionally used b''=-4b. That is correct only for its unshifted b. Evaluating that specialized potential at a nonzero constant b, or reusing it after adding b0, would be a false substitution. For the final b=-2/5+tau*cos psi*sin psi the correct relation is b''=-4(b+2/5). No shifted exclusion is based on the unshifted formula.

The first generalized source changed v'=b'' to an independent symbol s but retained a stale header saying v'=-4b, and did not yet encode the derivative chain for s. Its exact bytes and first raw output are preserved as evidence/edge_compatibility_general_initial.js and evidence/general_edge_compatibility_initial.json. The output already retained the b'' coefficient; the stale comment and incomplete general derivative engine were author implementation defects, not verification findings.

The corrected general source includes independent b,v=b',s=b'',t=b''',u=b'''' and the chain b->v->s->t->u, with correctly shifted A-derivative indices. At the degree considered, no derivative beyond these is needed. The Cartesian outputs were rerun; the harmonic-basis implementation independently confirms that terms beyond b'' disappear. The complete general coefficient is -(N+1)(1+4b)b''/2. Substituting -4b recovers the old formula, whereas substituting0 gives the true constant-b formula. At b=-2/5, N=2, lambda=0, the true potential is3337/1000, positive. This numerical-looking decimal is an exact rational check, not a floating physical computation.

The exact sign proof then gives V_N>12/5 uniformly for all N>=2 and all allowed shifted tau. The derivative repair, not the old specialized potential, supports this theorem.

## Tool errors preserved

The previous first packet records the unsupported memory channel meta rejection, corrected query, arXiv HTMLv3 404, irrelevant search results, and WindowsApps Python alias giving no output. In round2, the attempted Python launcher remained unavailable (py was not installed); no Python result is claimed. Pure Node exact rational algebra supplied the successful computations.

During final editing one apply_patch tried to match the last sentence of a paragraph as a standalone context line and failed with: 'Failed to find expected lines ... The rational local jet alone cannot resolve it.' No change occurred. A second patch attempted Delete+Add operations on the same file in one patch and failed with: 'invalid patch: multiple operations target ... round2/STATEMENT.md'. No change occurred. The final files were then written using literal PowerShell here-strings. These failures are preserved; no successful result is claimed for a rejected edit.

## Disallowed shortcuts and actual scope

No field is evaluated in its own material. Equal data yield equality only on unbounded common fluid until explicit gluing. The difference lobe in D+ carries U-, not U+. No smooth-CB/SC replacement is inferred from the nonsmooth intersection/union. Every outer-sphere mode, the true nonzero b_p, and all Dirichlet kernels are retained.

The finite eta controls are real and supported away from the seam. They change the actual field and Cauchy relation. The proof is local in wall jets but global in the closed seam and actual original-plane response; it assumes no uniform inverse, perturbative field closeness, convergent Taylor expansion, or simple spectrum.

C077 was read as a statement only and remains related finite-symmetry/circular-contact provenance. Its C3/H/access theorem is not imported. No claim of worldwide novelty is made. No new exploration continued after the user requested packet closure.

## Exactly one first open arrow

Determine whether a noncoercive constant-rational-angle geometry can satisfy both its complete curved-edge compatibility and its actual original-plane affine exterior matching condition. General CB and SC remain unresolved; the shifted controlled family itself has a complete author exclusion pending independent reconstruction.


A final read-only consistency search passed a literal Windows path ending in *.md to rg, producing OS error123 ('filename, directory name, or volume label syntax is incorrect'). No file changed. The corrected search uses rg -g '*.md' with the directory as the path. This was a search invocation error, not a mathematical failure.
