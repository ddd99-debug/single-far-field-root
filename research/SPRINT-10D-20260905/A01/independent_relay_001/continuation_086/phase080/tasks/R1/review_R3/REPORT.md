# R1 bounded complementary cross-check of R3 and lead projective repair

CHECKPOINT

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Configured gpt-6-astra/ultra retained; hidden backend UNVERIFIED. This is a separate-author supporting cross-check, not a native verifier result or final root acceptance. No descendants, verifier calls or R3 mutations occurred.

## Exact reviewed versions and exposure

Read the full R3 statement, full current proof, full ring_exact.py, complete JSON and raw result, and full lead projective document. R1 did not author any of these objects.

- R3 STATEMENT: a9c87eb05cf9c2036eb3f61b00f0dbd31f87625192dd591a6558518cd2ff8bca.
- R3 PROOF actually read: e62dc4f9e4d8a9140621373018aec949e561d78275121f789a43a126a7f8a953.
- The assigned earlier proof hash was635b28450d358495770360d8c68eeb947f608987d6d12a11942da0fd28ac71fd. This version mismatch was reported immediately. Root confirmed that the current version adds the complete-trace lower-bound paragraph and directed review of e62dc4 only. This report binds ONLY the actual current bytes saved as R3_PROOF_reviewed.md; no claim to have read the unavailable earlier bytes is made.
- Lead projective repair: 990b7f31873c3b485fe3bc38990952b109976b9433bd43fbcfca0efd3d18969a.

Copies of the reviewed texts and R3 code are preserved in this directory. Independent exact calculation code and output are also saved here. No files in tasks/R3 were run in place or changed.

## Conclusion

No mathematical gap was found in the reviewed R3 scoped statement or its return to the actual far-field exclusion. The exact quartic coefficient, lower-jet uniqueness, critical-normal exception, geometry, kernel convention and full-profile implication were independently checked. The lead projective identity and its auxiliary countertest are algebraically correct with the stated local scope. Neither object proves original all-class uniqueness or constructs an original same-data counterpair.

## 1. Physical geometry and the actual response

For n on S², |n1³-3n1 n2²|<=1, so the proposed radial radius is positive and smooth. Its minimum is at least0.9 and maximum at most2.2. A positive smooth radial graph defines a smooth one-sided boundary; it contains a ball about0 and has connected exterior by outward radial paths. Thus including rho=0 in the set description causes no singularity or non-openness at the origin.

The ring center at direction phi=2pi j/3 has T=1 and equatorial radial boundary2.2, whereas its radial position is1. All three poles are strictly interior. The central pole is interior as well. At the north pole R=1, so P=(0,0,1) is exactly on the physical boundary. Tangential first derivatives vanish there, giving the horizontal tangent plane. The boundary is C-infinity, hence satisfies the C4 graph hypothesis even if the candidate field has critical normal derivative.

The shape is C3 invariant and not continuously axisymmetric: on the equator its radius is2[1+cos(3phi)/10]. The dimensionless-to-physical rotation O and scaling1/k produce exactly the originally fixed direction d and coefficient-one plane. No incident amplitude is changed.

An extra independent check: along y=0 near P the exact radial-wall equation is

    sqrt(z^2+x^2/4)=1+x^3/[10(x^2+z^2)^(3/2)].

Hence its graph begins z=1-x^2/8+x^3/10+O(x^4). The uniquely compatible real quadratic/cubic jet of the four-source field has a=-(2675+1363 sqrt2)/7432, which is not -1/8. Thus this particular physical geometry is already inconsistent with the lower-jet candidate. This optional shorter physical check does not replace the independently verified stronger quartic no-horizontal-graph theorem.

## 2. Kernel and far-field conventions

R3 uses phi(r)=exp(ir)/r in dimensionless coordinates, not the fundamental solution divided by4pi. Its coefficient b is unrestricted, so this is consistent; a factor4pi would merely rescale b. Its full outgoing far-field profile is b exp(-i theta.c), exactly as stated.

Distinct finite pole profiles are linearly independent: zero complete far field makes their outgoing sum zero outside a ball by Rellich; the complement of finitely many points in R³ is connected, so continuation makes it zero away from every pole; each unique1/r singularity then has zero coefficient. This argument is valid for arbitrary complex coefficients and includes the central profile1.

Because the original plane and the complete physical obstacle are invariant under the real C3 rotation, direct uniqueness forces the ACTUAL total field and its full far field to be invariant. If the latter belonged to the four-profile span, profile independence forces the three ring coefficients equal. This uses one actual incident response plus exact geometry symmetry, not an inference from one measured response to equality of arbitrary scattering operators.

Subtracting the corresponding outgoing source field from the actual scattered field gives an outgoing homogeneous field with zero full far field on the true connected exterior. Every source is interior to D, so Rellich and continuation apply throughout that exterior. The explicit source field is analytic near P; taking its exterior trace on the complete physical wall therefore gives a real C-infinity zero graph. This is the necessary physical return step, and it is present.

If span membership is interpreted in L²(S²), equality almost everywhere of the smooth profile functions upgrades to equality everywhere. Finite-dimensionality makes the span closed, so strict positive L² distance follows without computing a numerical gap. The physical far-field scaling is k^-1 f_dimensionless(O-transpose theta), and it transports the profile span exactly to the stated physical source locations.

## 3. Three-ring local obstruction and every graph hypothesis

At an axial value zero, the normalized first normal derivative is D=t/r+i(1-t), with -1<t<1 because R>0. It is nonzero. Since the transverse derivatives vanish, every tangent vector of a real zero surface has zero z component; therefore any embedded real C3 surface germ there is locally a horizontal real graph.

I independently differentiated the radial source at the axis. The transverse quadratic factor is L+(R²/2)M, giving the Q in(3.2). The cubic harmonic carries -R³ for each source displacement; because the summed source value is -exp(iz), this gives +R³N in(3.3), so the sign is correct.

The imaginary numerators of Q/D and N/D reduce to the displayed two equations. Their elimination is

    15(1-t)^2(1+t)+(3t²-1)(6-5t)=3t²-10t+9,

strictly positive for every real t. V_xz=V_yz=0 on the whole axis, so no missing graph-second-derivative cross term can alter the cubic condition. This proves the stated three-ring local exclusion; it does not address off-axis walls.

## 4. Four-source exact reconstruction independent of R3 tensors

I wrote independent_kernel_check.py. It uses the rational basis (1,sqrt2,i,i sqrt2), with multiplication reduced directly by sqrt2²=2 and i²=-1. Inverses are solved by four-by-four rational Gaussian elimination. This differs from R3's nested Q(sqrt2) representation.

The code expands the ORIGINAL exp(i distance)/distance kernels, normalized by each nonzero base value, using coefficient recurrences for square roots, exponentials and reciprocal series. It does not use or import the L,M,N,O differentiated tensors or R3's binomial expansion code.

From tangential fixed-height and axial series it derives D=1+d_c A and the x²,x³ coefficients. The Möbius variable w=A/D reduces their reality conditions to one real linear equation. The independently computed nonzero coefficient proves uniqueness of the regular lower-jet solution, rather than merely confirming a proposed A.

All exact assertions passed. The computation recovered

    A=(-98848-17661 sqrt2+i(11416+13968 sqrt2))/57193,
    a=-(2675+1363 sqrt2)/7432,
    b3=-7981/89184-(3123/29728)sqrt2,

and exactly

    Im Q4=2070681/27617312+(4240421/55234624)sqrt2>0.

The critical case D=0 was independently tested from those kernel series and has a nonzero x² coefficient, equal to half of R3's displayed H as expected. No horizontal zero graph survives that case.

For the regular case the order-four composite trace is D[c4+Q4] after division by the incident value. Terms a XXZ/2 and a² ZZ/2 are necessary and included; b3 produces no omitted order-four term because W_xz=0. C3 plus reflection symmetry gives W_xxx=(W_xxx-3W_xyy)/4, so the factor24 in b3 is correct. The fixed C4 graph has an o(x4) remainder, and all source kernels are analytic at distance at least1 from P. Thus the nonzero exact fourth coefficient yields the stated full-trace lower bound for each fixed graph, with no uniform family threshold claimed.

I also ran a review-local copy of R3's original script. Its JSON was byte-identical to the supplied output, SHA2569a0b6c037e00d01aa04c42e1a3aa5fea98c6721b9a304aee1a54f237a34e4464. That re-execution supplements the distinct reconstruction, not replaces it.

## 5. Independent lead projective algebra and exact test

Work on a true common-fluid component where S=|u|²+|v|²>0, as the lead explicitly requires. Set C_a=conjugate(u)u_a+conjugate(v)v_a. The elementary two-vector determinant identity gives

    S(|u_a|²+|v_a|²)-|C_a|²=|v u_a-u v_a|².

Also grad S=2 Re C and Im C=J. Substitution into

    Delta log S=2(|grad u|²+|grad v|²)/S-2k²-|grad S|²/S²

gives exactly

    Delta log S=2 H_P-2k²+2|J|²/S²-(1/2)|grad log S|².

No sign or factor error was found.

For u=exp(ikt),v=sin(kt), I independently obtain vu'-uv'=-k, S=1+sin²(kt), J=k e_t and H_P=k²/S². The amplitude S, and therefore log S, has period pi/k even though the pair itself changes sign over that interval. Its Laplacian integral over that period is exactly zero. More explicitly,

    integral_0^(pi/k) H_P dt=3pi k/(4sqrt2)>0,
    integral_0^(pi/k) |grad log S|² dt=pi k(3sqrt2-4).

The integrated identity is

    3pi k/sqrt2-2pi k-(pi k/2)(3sqrt2-4)=0.

These values follow by the elementary tangent substitution for integral(1+sin²)^(-1) and its parameter derivative, or direct rational integration. Thus positive projective energy is balanced by the displayed terms; normalization does not itself give a coercive zero-energy conclusion.

At a material face v=0,u!=0, differentiating S gives precisely partial_n log S=2 Re(conjugate(u)partial_n u)/|u|². The v Dirichlet condition does not make it zero. Joint zeros remain excluded from the local formula and require separate estimates; the lead does not silently extend across them.

## 6. Scope and first unsupported terminal implication

R3 proves that one particular actual nonspherical obstacle has no full response in one particular four-pole profile space, and proves the two exact local graph obstructions stated. It does not construct a second wall, force general responses into this profile class, or exclude unrestricted infinite outgoing tails. Extending the finite-source exclusion to original all-class uniqueness would be the first unsupported implication, and the proof expressly avoids it.

The projective calculation is a correct local two-actual-field identity plus an explicitly AUXILIARY local Helmholtz countertest. Its sine field is not a second actual unit-plane sound-soft response, so it is not a physical same-data counterexample. Equality on E gives H_P=0 where S>0 there, but says nothing by continuation through solid material into another common-fluid component. The lead retains that domain distinction and every material-wall flux.

No substantive correction is requested in either reviewed object. The earlier R3 proof hash mismatch is a disclosed version event, not a mathematical rejection. Root acceptance and any native verification remain separate gates.

## Reproduction

Run independent_kernel_check.py using the existing authorized interpreter. It needs only fractions, pathlib and json. Its assertions are all exact rational equalities or nonzero checks. The separately saved R3 code copy may also be run here; it writes only review-local ring_exact.json. Native theorem search for pole-profile independence was actually executed and preserved, but its returned elastic/multifrequency results were inapplicable; no search hit is a proof premise.
