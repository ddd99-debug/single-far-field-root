# C084 nonauthor PHYSICS review of the complete ring arguments

Review completed against the exact V1 byte hashes in RING_INPUT_RECEIPT.json. Exposure: the reviewer first constructed its own independent closed-surface attacks, then read the two supplied author arguments in full. HISTORY_AWARE; RH_MODE=RETHLAS_ONLY; gpt-6-astra/ultra required, effective backend UNVERIFIED. No verifier was called, and no service acceptance is inferred.

## Verdict and scope

No critical error or unproved bearing implication was found in the following two scoped mathematical conclusions:

1. R2 constructs an exact auxiliary pair of bounded analytic solids with connected individual exteriors, equal outgoing full complex far fields under the original unit plane wave, and a bounded common-fluid component with everywhere different fields. Complete nonzero wall residuals are retained; this is NOT a sound-soft counterpair.
2. A unit plane wave plus one nonzero constant multiple of a complex-source field exp(ikR)/R, with any real source translation, any imaginary-source direction and magnitude, and either locally smooth square-root determination, cannot vanish on a nonempty embedded C1 two-dimensional surface patch. The real-source case is also excluded. Consequently no actual smooth sound-soft obstacle can realize that single-source ansatz as its total field.

These conclusions are suitable for a precisely scoped standalone verification packet after the clarifications below. This is a nonauthor mathematical review, not the native service verdict and not root adjudication. The original fixed-incidence inverse obstacle problem remains UNRESOLVED.

## Exact input binding

- tasks/R2/FULL_ARGUMENT_V1.md: D586C5EFC52B8C920A90A6D6524587EC2A9CB878E41E3E5EAD788A569395CEC1.
- LEAD_RING_WALL_TEST.md: F963E4BF7DF4523B497307A44E4016B12669C8E796BE6F27EB44AF653FF2B969.
- Primary-source extracted text: C6B0F0679472FDE3851434102C2A1133D08BFBBEB8896C6F50C2D778BFBC4E86.

Paths are relative to results/c018_original/C018_NATIVE_LEAD_001/phase_078 unless stated otherwise. The full receipt records additional source and script hashes. Any changed proof bytes need a delta review; this review does not silently follow a mutable path.

## Independent reconstruction of R2 geometry and domains

The geometric map T(x_1,x_2,z)=(x_1,x_2,z+4 epsilon(1-rho^2/a^2)) is globally invertible, analytic, and has Jacobian determinant one. T is used only to move the solid and cut, not to pull back a Helmholtz solution. This distinction matters: a general T would not preserve the Helmholtz operator.

The base ellipsoid contains the entire flat cut strictly, because its defining quadratic is at most 1/2 on the cut. Its image contains the deformed cut strictly. Both solids are analytic one-sided topological balls and have connected exteriors. Their common branch circle lies strictly inside both solids. Thus all exterior fields and their whole-wall traces are smooth, despite the auxiliary cut source being singular.

Across the flat disk interior the principal square-root traces are -ib above and +ib below. Flipping the sign only in the bounded region between the two cuts matches these traces and their analytic germs across the old cut. It leaves a jump only across the new cut. Around any point off the new cut the nonvanishing polynomial under the square root admits a local analytic square root, and the piecewise formula chooses one of its two germs consistently. This includes the axis. The second branch is identical to the first near infinity, so the same differentiated outgoing expansion and the same full complex far field follow. No PDE invariance of T is presumed.

For the hidden domain, writing tau=rho^2/a^2 gives gap h-2t=epsilon[4(1-tau)-2 sqrt(1-tau/2)]. Its derivative on [0,1] is -4+1/(2 sqrt(1-tau/2))<0. Squaring its zero equation gives 8 tau^2-15 tau+6=0; only tau_0=(15-sqrt(33))/16 lies in the permitted range and has the correct unsquared sign. The interval fibers of H are nonempty for rho<r_0 and vary continuously, proving connectedness. Every boundary point lies on one of the two closed solids. Therefore H is both open and relatively closed in the common-fluid domain, hence is an entire connected component, not merely a selected subregion. The two boundary faces meet transversely: the radial gap derivative is nonzero at r_0. Consequently H is Lipschitz. There is no finite-face assumption concerning arbitrary original obstacles; this auxiliary domain has its own explicit two-face description.

On H, z>0 and the principal root has positive real and negative imaginary parts. The difference 2c cos(ks)/s is nowhere zero: its imaginary and real parts would otherwise force simultaneously sin(k Re s)=0 and cos(k Re s)=0. This establishes actual hidden disagreement for the auxiliary fields, not an inference from far-field equality.

## Independent reconstruction of Cauchy and source bookkeeping

The displayed same-oriented normal derivatives differentiate the SAME polynomial square root. In particular the derivative of f(-s) is -f'(-s) grad s. The resulting difference

    -2c [ks sin(ks)+cos(ks)] (x-ia d) dot n / s^3

has the stated sign and denominator. Both individual systems retain ik(n dot d)p. Only their difference cancels the original unit plane wave.

Both fields are analytic in a neighborhood of the entire closure of H. Green's identity therefore applies on the whole Lipschitz domain. Its two material faces are both included. The joining circle has no standalone edge term for this first-divergence identity; an excised tube has vanishing area and bounded traces/gradients. This argument would fail at the branch ring, but the joining circle of H is separated from that ring. No single-valued interior DtN map is introduced.

For zero extension from the true exterior, the exterior-domain normal equals minus the solid-outward normal. Green's formula therefore gives exactly

    <L W_j,phi> = integral_(Gamma_j) (q_j phi-r_j partial_(nu_j) phi).

The negative sign on the value/double-layer term is correct. All material components enter through the complete boundary, and no hidden-field value inside the corresponding solid is needed. Equality outside a large ball makes W_1-W_2 compactly supported, but neither this fact nor its source moments forces r_j=0. The author's north/south pole test correctly rules out r_1 identically zero: the two required coefficient moduli differ by exp(2ka)>1. The failure of just this first wall is already enough to exclude a sound-soft pair for the explicit construction.

The phrase "nonzero wall values" should mean that the whole residual is not identically zero, not that the trace is nowhere zero. Particular choices of c may yield isolated zeros or nodal curves. The lead's independently reviewed no-surface theorem also rules out an identically zero residual on the second complete wall.

## Closed spheroids, rim regularization and hostile tests

I independently derived the jump data at z=0:

    [f]=2i cosh(kb)/b,
    [partial_z f]=2a[cosh(kb)-kb sinh(kb)]/b^3.

The second density is not integrable near b=0. Its divergent integral cannot be used without a rim subtraction.

For s=u-iv, the orthogonal scale factors give

    dS/h_u=(u^2+a^2)/a dtheta dv,

which supplies the coefficient in equation (5) for BOTH terms. Since f=O(distance_to_ring^(-1/2)), it is locally integrable, and truncation outside the spheroid converges in L1_loc. Distributional continuity then proves the whole-source weak limit.

The integration-by-parts step f'=i partial_v f is correct. The two axial endpoints yield -4pi cosh(ka)phi(0). For the remainder, partial_u phi+i partial_v phi=O(u+|v|) near the rim while f=O((u^2+v^2)^(-1/2)), so the product is bounded. At the coordinate poles the circular average has radial derivative O(rho), giving a smooth Cartesian endpoint limit; alternatively the unaveraged coordinate derivative has an integrable square-root bound. Thus the limiting formula (6) is justified on all parts of the complete spheroid.

The finite-part formula (7) is also correct. The identity

    d_rho[cosh(kb)/b]=rho[cosh(kb)-kb sinh(kb)]/b^3

integrates the normal layer by parts. Its outer boundary term is removed by exactly (2a/b_0) times the full ring integral; the remaining difference is O(b_0), because rho_0-a=O(b_0^2) and cosh(kb_0)-1=O(b_0^2). The origin term and the radial-flow integral agree with (6). The value layer supplies its independent axial derivative term and must remain.

For exp(-ikz), the origin/radial part contributes -4pi cosh(ka), and the value layer contributes -4pi sinh(ka), giving -4pi exp(ka). Reversing the sign of the axial test changes only the second contribution and yields -4pi exp(-ka). These signs match the outgoing field normalization. The author does not discard a cap, rim, or second source channel.

As an additional independent hostile test, check_ring_review.py evaluates the complete spheroid formula and the regularized disk formula at mu=-1,-0.6,0,0.4,1 and three positive spheroid radii. All executed diagnostics agree with -4pi exp(ka mu), including nonaxial tests. These floating results are NOT certificates; the exact distributional derivation is the proof. The raw execution output is check_ring_review_raw.json and its actual exit code was zero.

## Independent reconstruction of the no-zero-surface theorem

Use an imaginary-source axis n, translate its real center to the coordinate origin, and write R=s+it. Off the axis, |t|<a and

    z=-st/a,   rho^2=(s^2+a^2)(1-t^2/a^2).

The Jacobian of (s,t) to (rho,z) equals -(s^2+t^2)/(a rho), so these are valid local coordinates away from the zero root. For s!=0 the amplitude equation A=0 is regular because A_s=s/(s^2+t^2)!=0.

A C1 embedded two-surface contained in this regular amplitude two-surface is locally open in it: in an amplitude-surface chart the inclusion has derivative rank two, and the inverse function theorem applies. Thus both free amplitude coordinates t and phi vary on intervals. This rules out the possible error of inferring a surface from a nodal circle or a stationary point.

For incidence not parallel to n, the phase derivative with respect to phi is k d_perp rho sin(phi). It cannot vanish on any such open chart. For incidence parallel or antiparallel, the stated derivatives of A and B are correct. Independent exact expansion gives

    Q(A_s B_t-A_t B_s)
      =Q(sigma k/a-k^2-sigma k^2 t/a)-2sigma k t^2/a-2kt-1,
      Q=s^2+t^2, sigma=+1 or -1.

The independent script clears the denominators and verifies this as an exact polynomial identity for BOTH signs. On A=0, Q=|c|^2 exp(-2kt). An open zero patch forces the resulting entire real-analytic scalar H(t) to vanish on a nontrivial interval. Therefore it vanishes on all real t. Its exponential term tends to zero as t tends to positive infinity, while its quadratic coefficient -2sigma k/a is nonzero. This contradiction is valid. It is analytic continuation of an explicit scalar identity, not continuation of a physical field through a solid.

For s=0 away from the axis and ring, a two-surface lying in that exceptional set is locally an open planar patch. The modulus equation log|t|+kt=log|c| cannot hold there: t=plus/minus sqrt(a^2-rho^2) varies on a radial interval and its derivative 1/t+k cannot vanish on an interval. Axis and ring are one-dimensional and cannot contain the whole embedded patch. At the ring, |c exp(ikR)/R| diverges as R tends to zero, whereas |p|=1. Hence a physical finite Dirichlet trace cannot hide the singularity.

For a=0, use R=epsilon_r r, epsilon_r=+1 or -1, on any local branch away from the real source. Modulus imposes r=|c|. On that sphere the phase varies by -k d dot x, so no open zero patch exists. This explicitly fills the negative-root case, which the draft's displayed a=0 phase formula only writes for the positive root. The physical outgoing real-source branch is the positive one in any event.

For a general real source center b, write x=b+y and divide the equality W=0 by exp(ik d dot b). The new coefficient is c exp(-ik d dot b); it is arbitrary and nonzero, and the unit coefficient of exp(ik d dot y) is preserved. For a general nonzero imaginary displacement use a=|Im center| and its unit direction as n. Both incidence orientations and the nonaligned case have already been covered. This is a coordinate proof, not a change of the original physical amplitude.

## Why the local result excludes every physical obstacle in this family

At a smooth material wall point off the ring, the polynomial defining R is nonzero. A local analytic square root exists on an entire small ball. The branch used by a putative physical field in the connected exterior half-neighborhood must equal one of these local roots, so its trace extends analytically to the wall. The no-patch theorem applies even if the chosen global cut happens to touch that wall point. If the ring itself touches the wall, the divergence just proved contradicts a finite smooth physical trace. Since a smooth two-dimensional boundary cannot be contained in the ring, every nonempty candidate obstacle is excluded. This establishes the stated global application without assuming a third obstacle or continuation across an arbitrary physical solid.

## Primary-source audit and clarifications

I read the supplied Kaiser extracted text in section 3, the relevant definitions in section 5, Theorems 1 and 2 and Corollary 1 in section 6, and their complete proofs in Appendix 10. The paper has wave operator Delta-partial_t^2, complex distance p-iq, and source S=-Box W. Its theorems assume a timelike spacetime displacement. To apply the harmonic specialization literally, choose the temporal imaginary component u>a and k>0; then g(t-iu)=exp(-ik(t-iu)) is nonzero. Dividing W and S by this common harmonic factor gives S/g=-(Delta+k^2)f/(4pi), exactly the sign and normalization used in R2. The paper is contextual here: the author has independently supplied every source calculation used above.

Required clarifications for a polished integrated packet are small and do not change the established mathematics:

1. Write c in the complex numbers explicitly; the letter C is already used for the branch circle.
2. Say wall residual "not identically zero", avoiding a nowhere-zero reading.
3. State an embedded regular C1 two-dimensional surface patch in the no-wall theorem.
4. Include both R=plus/minus r in the a=0 line if arbitrary local branches are in the signature.
5. If the Kaiser theorem is included as an imported dependency, include its timelike assumption and the temporal-factor division; otherwise label it as contextual, since the proof is self-contained.

No failed bearing implication was found after reconstructing the arguments. The checks above are not based on author summaries, author numerical residuals or multi-agent consensus.

## Original terminal effect and first open arrow

The result gives a real auxiliary compact-cut realization, then closes the wall-obstruction question for that entire ONE-complex-source family. It rules out using this particular family to create an original counterpair. It gives no exclusion of sums, arbitrary outgoing responses, arbitrary original same-data fields, or all smooth obstacles in the original uniqueness problem.

First open arrow: a general same-far-field continuation mechanism => simultaneous complete smooth zero walls for two distinct original admissible obstacles, or a proof that such simultaneous walls are impossible.

Terminal verdict for the original-task review lane: CHECKPOINT.
