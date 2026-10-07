# Independent nonauthor geometry/endpoint review of C2's first packet

Terminal verdict: CHECKPOINT.

Original fixed-incidence inverse obstacle problem remains UNRESOLVED. This report is an independent mathematical reconstruction of the frozen packet below, not an independent verifier-service return and not a theorem for the full original obstacle class.

## 1. Frozen input and exposure

Reviewed C2/RESULT.md SHA256:

    7ad2efd14468aa42cb778a1781b52aa6749d2edcd5317d03e6775f839f79724b

The complete C2.1, C2.2, tail, and smooth-cap formulation proofs are contained in that file; no separate unpublished proof was assumed. A byte-identical copy is in frozen_c2_first/C2_RESULT.md. Source and arithmetic inputs copied there are bound by the original C2 CHECKSUMS.sha256. No later C2 smooth-cap follow-through was read or evaluated.

The reviewer read the relevant complete Ikehata theorem proof and Chesnel–Pagneux sections 1 and 2, including the proof carrying Theorem 2.1. The first packet's Decimal script was rerun from the reviewer's own c2_rerun directory, without writing C2's files. The generated JSON hash is exactly the original:

    5981aafb9ecf1df2398614efa30c7776ffd5d85c230e39928fe13e5bcc96ab6e

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE NEW_CONTEXT; configured model requirement gpt-6-astra/ultra, backend UNVERIFIED. No verifier request or formalization. The reviewer's previously authored G3/G4 are not used as accepted premises and are not self-reviewed here.

## 2. Claim-by-claim scope decision

| Frozen claim | Independent reconstruction | Exact scope |
|---|---|---|
| C2.1 finite transverse support obstruction | Supported by the stated proof, reconstructed below | Actual physical plane-wave field with an unobstructed straight half-tube in its genuine exterior |
| C2.2 unequal flat termination depths cannot match | Supported, including all scalar ODE resonance cases | Complete bounded Lipschitz obstacle scattering configurations with fixed exterior mouth and precisely straight flat-ended cavities |
| Positive evanescent DtN mismatch and inverse cost | Exact algebra supported; displayed numerical values reproduced | Diagonal straight-tube operator, not an actual physical aperture trace |
| Full omitted-mode tail bound | Supported for the specified square cross-section and retained square index set | Operator norm diagnostic, not a controlled physical near root |
| Smooth-cap Schur complement | Supported under all stated non-pole and trace-space hypotheses | Conditional exact boundary operator identity |
| Forced matching equivalence (6.3) | Supported when both glued geometries are independently original-admissible | Fixed-mouth class; no existence or generic reduction |
| A complete distinct smooth matching endpoint exists | Not asserted and not supplied | First remaining construction arrow |

No implication from C2.1 or C2.2 to general smooth-obstacle uniqueness is present in the frozen packet. The smooth-cap equations explicitly retain the missing construction obligation.

## 3. Actual tube geometry and C2.1

Let x=y+t e, and assume the entire open half-tube T=Sigma x (t0,infinity) is a subset of the actual G_D. This condition cannot be inferred merely from an arbitrary finite channel, but it is an explicit C2.1 hypothesis. The lateral sides beyond the finite channel are not assumed physical walls. Thus the proof never evaluates U through solid material.

Suppose U equals a finite sum of transverse Dirichlet eigenfunctions on an open product collar. Because that equality supplies zero transverse trace, projection of Helmholtz gives a_j''+(k^2-mu_j)a_j=0. In a finite independent eigenbasis, each coefficient extends uniquely to all real t. The resulting finite W is a genuine Helmholtz solution on all T, not a formal infinite continuation. The connectedness of T and interior unique continuation give U=W there.

For V=span{phi_j}, every t-slice lies in the closed finite-dimensional subspace V of L^2(Sigma). Multiplication by exp(-ikt d·e) leaves this complex subspace invariant. The original incident transverse profile g(y)=exp(ik d_perp·y) has nonzero trace, whereas every element of V has zero trace. If g equalled an element of V in L^2, equality in H^1 would force identical traces, a contradiction. Therefore epsilon=dist(g,V)>0 and

    ||u^s(.,t)||_L2(Sigma) >= epsilon

for all t>t0. Bounded obstacle radiation gives a uniform O(1/|x|) scattered field, and boundedness of Sigma makes the left side O(1/t). This is a contradiction.

The argument uses all of the following: the actual coefficient-one plane wave; bounded-obstacle outgoing asymptotics; finite transverse support; and unobstructed continuation of the tube core. It uses neither a chosen aperture loading nor equality of a finite number of modal scattering coefficients. It does not exclude an infinite mode expansion or a bent/obstructed continuation. The theorem is nonvacuous even before proposing dimples: an unobstructed half-tube can be chosen outside any suitably placed bounded obstacle.

## 4. The flat-cap test and all resonances

The asserted E, Gamma and Omega_i are complete geometric data. The hypothesis that G_i=E union Gamma union Omega_i is a connected open exterior of a bounded Lipschitz solid is essential. The mouth is an artificial interface, each entire transverse end cap is a physical Dirichlet wall, and the neck's lateral walls remain physical. The cap/lateral junction generally has an edge, so this class is not the original complete C-infinity class. The packet correctly labels it auxiliary despite using complete physical far-field data.

Under full complex far-field equality, Rellich and unique continuation identify both fields on E and throughout their common unbounded component, including the shorter neck. A transverse coefficient of the longer field solves one scalar ODE through both depths. Its value at -L2 is zero by the longer physical cap. Its value at -L1 is zero because the common field approaches the shorter physical cap with zero trace; -L1 is an interior cross-section for the longer field.

Set delta=L2-L1>0. For mu>k^2 the determinant is proportional to sinh(sqrt(mu-k^2)delta), which is nonzero. For mu=k^2, two zeros of an affine function imply the function is zero. For mu<k^2, a nonzero solution requires sin(sqrt(k^2-mu)delta)=0. Only finitely many transverse eigenvalues satisfy mu<k^2. Consequently all but finitely many coefficients vanish identically on the shared collar. This is precisely C2.1's forbidden configuration for either complete physical field.

This proof remains valid when sin(beta L_i)=0: it never forms the cap DtN quotient at a pole. It also covers a threshold channel. It retains every evanescent coefficient, and the contradiction uses their exact disappearance, not their smallness. No defect-eigenvalue argument or real/imaginary proportionality is smuggled into this proof.

## 5. Diagonal operator calculations and reproducibility

For a scalar evanescent mode with alpha>0, the solution zero at -L and equal to f at 0 has mouth derivative alpha coth(alpha L) f. With X=exp(-2alpha L1) and Y=exp(-2alpha delta), direct subtraction gives

    Delta = 2alpha X(1-Y)/[(1-X)(1-XY)] > 0.

Thus Delta~2alpha exp(-2alpha L1) as alpha tends to infinity. On its range the inverse multiplier grows exponentially, so no bounded inverse exists on the evanescent L^2 sequence space. Fixed polynomial Sobolev weights do not repair this. This is an instability statement for this difference operator; it does not show that smoothing creates a kernel or that smooth-cap matching is impossible.

For the square (0,pi)^2 at k^2=3, the eigenvalues are m^2+n^2. Only (1,1) is propagating. Its beta=1 and L2-L1=pi give equal cotangent multipliers. Every other mode is evanescent. When all m,n<=N are retained, omitted alpha>=a_N=sqrt((N+1)^2-2). Each denominator factor in Delta is at least 1-exp(-10a_N), and alpha exp(-10alpha) decreases throughout the omitted range. Hence the stated supremum bound

    2 a_N exp(-10a_N)/(1-exp(-10a_N))^2

covers the whole omitted diagonal block. It is a bound for the difference operator on unrestricted abstract loading, not a full physical error certificate. The script and displayed evaluations reproduced byte-for-byte, but Decimal arithmetic and rounded pi are correctly marked non-certified.

The statement about failure of a naive implicit-function repair is appropriately one-sided: a small perturbation of an injective compact diagonal operator need not preserve injectivity by a bounded-inverse theorem. The calculation neither rules out a tailored nonlinear correction in stronger spaces nor supplies one.

## 6. Full smooth-cap formula and original forcing

Choose the neck coordinate t in [-L,0], with f at its exterior mouth t=0 and h at its cap interface t=-L. The neck's outward fluxes are

    q_mouth=A_L f-B_L h,
    q_interface=A_L h-B_L f.

The cap's normal points toward the neck, so its outward derivative is T h. Summing outward fluxes at the artificial interface yields

    (A_L+T)h=B_L f.

Therefore Lambda_L=A_L-B_L(A_L+T)^(-1)B_L is the correct mouth DtN map. The plus sign in A_L+T and the minus sign in the Schur complement are correct. Taking T=A_l yields A_(L+l), which is a valid independent sign check. No commutation of T with the transverse operator is available for an arbitrary smooth cap; the frozen proof does not assume it.

The non-pole hypotheses are substantive: cap Dirichlet solvability, cylinder Dirichlet solvability, and the complete glued cavity's Dirichlet solvability are all needed for the displayed operator formula. At poles, the full Cauchy relation is the correct object, and the packet expressly refrains from asserting this inverse formula there. On the natural partial-boundary trace space X=H_00^(1/2)(Sigma), T and A_L map X to X*, while B_L is smoothing. Surjectivity of A_L+T follows from solving the nonresonant glued cavity with an arbitrary interface source in X*; uniqueness follows because a homogeneous solution would be a glued Dirichlet eigenfunction. This clarifies the functional-analytic step rather than adding a physical premise.

One wording refinement is recommended for any frozen standalone version: a cap cut by a flat artificial mouth has an artificial edge where that cut meets a straight physical collar. Call it a truncated smooth physical cap, with a Lipschitz cut domain and a smoothly joined physical wall. The assembled obstacle boundary can be C-infinity even though the artificial subdomain's entire boundary is not. The use of H_00^(1/2) already reflects this distinction. The first packet's phrase 'bounded smooth cap' should not be interpreted as asserting smoothness across that artificial edge.

For E, its outward normal at Gamma points into the cavity, opposite to the cavity's mouth normal. Writing U_E=U0+P_E f gives exterior outward flux q0+N_E f. Transmission therefore reads

    (N_E+Lambda_L)f=-q0.

This retains the original incident p in U0 and q0. It neither sets q0 to zero nor chooses f as free loading. If two original-admissible assembled geometries share E and Gamma, equal full complex far fields force common U_E and hence common f and common exterior flux. This implies (Lambda_1-Lambda_2)f=0 along with the first forced equation. Conversely, those two equations glue the same U_E to both cavity solutions with both value and flux continuity. Distributional interface sources cancel, every physical wall retains zero value, and the physical exterior uniqueness theorem identifies the glued fields as the actual solutions. Their far fields coincide.

Thus (6.3) is a correct conditional equivalence in the fixed-mouth non-pole class. It is not a method for selecting f, not a claim that distinct DtN maps have disjoint kernels, and not an existence theorem for matching caps. The geometry and the forced kernel condition both remain to be constructed.

## 7. Source and defect-envelope audit

Ikehata's theorem requires a positive Helmholtz supersolution on an open connected set containing the complete closures of both compared obstacles. Reading a narrow neck as that containing set would be invalid. C2 explicitly avoids this. The source proof uses u/v and the maximum principle on an actual complete zero-boundary defect, then unique continuation; it does not manufacture a containing set from channel geometry. The original paper starts with a bounded C^2 domain and connected exterior; it must not be silently used for a larger disconnected-material class unless its proof is extended separately. No such extension is needed for C2's conditional dimples or for C2.1/C2.2.

The defect screening calculation separately assumes the whole defect supports the actual physical field in H0^1 and fits a product Sigma x (a,a+H). Independence of its two real phases follows from connected-exterior unique continuation and the original plane-wave asymptotic. Min-max gives k^2>=lambda_2(defect)>=min(mu1+4pi^2/H^2,mu2+pi^2/H^2). This is conditional and sound; the H0^1 and whole-defect containment hypotheses are not automatically guaranteed by a partially drawn cavity or an arbitrary compact field difference.

Chesnel–Pagneux 1709.08710v2 is correctly separated: the result uses a two-dimensional Neumann waveguide, piston incidence, a nonzero coupling coefficient, and finitely many propagating coefficients. The proof's exact transmission value permits a nonzero exponentially decaying remainder. Its data equality therefore does not trigger whole-space Rellich equality. No theorem from that source proves the original fixed-plane-wave construction.

## 8. First unproved endpoint arrow

The first unsupported construction implication remains exactly the one C2 names:

    Two explicit distinct finite original-admissible smooth cap/neck geometries
    -> their forced original-plane-wave trace lies in ker(Lambda_1-Lambda_2).

Neither the finite-channel phase match nor the small evanescent operator mismatch supplies that implication. The packet has no exact smooth pair, no full nonlinear correction estimate, and no quantitative noncollapse result. This is missing evidence, not a refutation of smooth-cap existence. No current C2 result reduces an arbitrary hypothetical original pair to this fixed-mouth geometry.

The useful terminal effect is narrower: one precisely proposed channel-based realization is ruled out in its full physical flat-cap setting, and the genuine smooth-cap/forcing compatibility is retained as the remaining equation. The original full problem is unchanged.
