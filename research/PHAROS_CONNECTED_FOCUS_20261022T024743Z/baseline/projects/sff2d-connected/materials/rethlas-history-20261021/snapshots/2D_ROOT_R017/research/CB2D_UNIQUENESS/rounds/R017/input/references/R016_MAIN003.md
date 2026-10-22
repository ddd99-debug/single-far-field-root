# R016 MAIN003 — full-character obstruction through the retained NN crossings

2026-10-21 UTC. Original native main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; problem cb2d/CB2D-R001-20261016. RH_MODE=RETHLAS_ONLY; TERMINAL_DUAL_TRACK. Requested Astra/ultra, backend weights UNKNOWN. Original deadline 07:27:25Z, no reset.

**CHECKPOINT.** The new theorem below is MAIN author research. R002 supplies one scoped nonauthor reconstruction of earlier C001/MAIN001 only. No whole-problem/Lean result, complete general branch, exact counterpair or near-root is claimed. MAIN002 remains frozen at c80ae9ec814e479844068d37fa1bdf52d8e7108f920114859458346bd7809868.

## 1. Actual inputs, normalization, and the changed question

Full carrying bodies read in this stage:

| Source | SHA256 | Role here |
|---|---|---|
| C002 PERSONAL_CONSTRUCTION_002 | 5d1d3771a1828c53f48a61b3091df4309b9c9f2fa2c60c09ad9a712b86532c4b | New author nonlocal mixed-ground family; source-event discovery and its unpaid enclosure |
| P002 PERSONAL_DERIVATION_002 | 0f2b9f9b3244d7189bc2ee0f07bf36a1519372ac76ede6a725a9c2f46affcb2e | Independent general current/source calculations; full-wall cancellation |
| R002 TARGETED_REVIEW_002 | 628c6908f7cb15da954f35e2aa19e96e56a2514b0c6486d7894d522bf0989861 | One actual scoped nonauthor reconstruction of C001/MAIN001 |
| R002 FIRST_REPORT_002 | 236f22adb5456e52219fd6ff34fab2ac42e13b0b9554405607132d13d0f012f1 | Immutable report before its replay; later execution is separate |

Coordinator notes 007/008 were fully read as AUTHOR_RESEARCH, not acceptance. Note 008's cusp/form-limit/Faber-Krahn extension to 1.64 is not used. The new proof uses C002's quantitatively separated family only on 0<=t<=1.61. I checked its carrying variational argument and replayed its five exact scalar inequalities with only the JSON writer removed; the arithmetic and actual return are preserved. This does not certify its numerical source event or failed shell approximation.

Normalize the original fixed k,d by y=k O^T x, Oe1=d, retaining the coefficient-one p=e^{iy1}. Let b=j_(1,2), and

    R_t(theta)=b-t cos(4theta),  0<=t<=T=161/100,
    Omega_t={r<R_t(theta)},  D_t=B_(A(t)),
    V_t=Omega_t minus closure(D_t).                           (1.1)

A(t) is the EXACT variationally defined radius for which the ND mixed quarter ground eigenvalue is 1. It is not the rejected finite-shell decimal 4.50155656. All actual physical lengths below divide by k; source conormals multiply by k. The two actual responses are U_(D_t)=p+s_(D_t) and U_(Omega_t)=p+s_(Omega_t), with actual sources q_D,q_Omega and full far fields F_D,F_Omega. They are not equated anywhere unless a stated matching hypothesis or a Rellich argument establishes that precise equality.

The question initially posed was full NN isolation near the source event. The calculation pays the ENTIRE diagonal-odd NN sector but does not locate every diagonal-even NN eigenvalue. A stronger original-source consequence nevertheless follows: the rotation-character-2 sector is completely absent, including at any retained NN crossing. This eliminates the entire symmetric family as an equal-data construction, not just its complete-rank-two portions.

## 2. Reconstruction of the finite family used, without the cusp extension

On W_(A,t)={A<r<R_t(theta),0<theta<pi/2}, impose Dirichlet on both material walls, Neumann at theta=0 and Dirichlet at theta=pi/2. Its lowest eigenvalue lambda_ND is simple and has a positive real ground state. The absolute-value variational minimizer, interior maximum principle and ground-state quotient identity give positivity and simplicity. Reflection at the straight sides recovers smooth full-annulus functions; the actual outer graph meets those sides orthogonally.

Here are the complete endpoint comparisons supporting C002's exact A(t). The inherited exact brackets 7.01558<b<7.01559 and 3.14159<pi<3.14160 are supported by the prior Bessel/root proof and R002's scoped reconstruction.

At A=3/2, the radial/angular test

    r^(-1/2) sin(pi(r-A)/(b-t-A)) cos theta

on A<r<b-t, extended by zero, has Rayleigh quotient at most

    pi^2/(b-t-3/2)^2 + 1/3 < .981 <1.                        (2.1)

For A_+=b-t-epsilon, epsilon=1/200, put v=sqrt(r)u. Integrating the radial cross term, with the TWO Dirichlet traces retained, gives exactly

    Q[u]=int [|v_r|^2+r^(-2)|v_theta|^2-|v|^2/(4r^2)] dr dtheta,
    ||u||^2=int |v|^2 dr dtheta.                             (2.2)

For t<=1.5, radial Poincare alone gives a lower bound >1.08. For 1.5<=t<=1.61, x=theta-pi/4, ell=pi/4 and L_max=2t+epsilon give

    pi^2/(R_t-A_+)^2 >= pi^2/L_max^2 + C x^2,
    C=64t/L_max^3.                                          (2.3)

This uses 1-cos(4x)>=32x^2/pi^2 and (1-y)^(-2)>=1+2y. Extend v by zero beyond its zero outer trace to a fixed radial rectangle. For the angular part use h^2=(b+t)^(-2), relax both angular endpoints to Neumann, and use the strictly positive polynomial

    f=1-(3/2)z+(3/4)z^2,  z=x^2/ell^2,
    f'(+-ell)=0,
    (-h^2 f''+Cx^2 f)/f >= 3h^2/ell^2

when C ell^4(b+t)^2>=36. The direct algebra is legitimate: after subtracting 3-36z from (3-9z)/f, its numerator is z(31.5-56.25z+27z^2)>=0 on [0,1]. The ground-state integration identity has zero endpoint term. The exact scalar checks give the stronger condition >78 and

    lambda_ND(A_+,t)>=pi^2/(2t+epsilon)^2
             -1/(4A_+^2)+48/[pi^2(b+t)^2] >1.005.           (2.4)

The write-free arithmetic replay returned exit 0 and all five rational predicates true, conditional on the stated b/pi brackets. It does not approximate eigenvalues.

Strict domain monotonicity in A follows by zero extension and positivity: equality after removing an open inner collar would make a positive minimizer vanish on that collar. Continuity and (2.1),(2.4) give a unique

    1.5<A(t)<b-t-.005,   lambda_ND(A(t),t)=1.                 (2.5)

A(0)=j_(1,1). Pullback to a fixed separated quarter domain gives analytic form coefficients; the simple eigenprojection and its positive inner-wall Hadamard derivative give local analytic A(t), and uniqueness joins the local branches. No inverse radius is assigned. The positive margins remain those actually proved by C: core >1.5, wall gap >.005, outer support <8.62559 and union-wall reach >=.0025 in normalized coordinates. The chord/Taylor reach bound uses |gamma(theta)-gamma(phi)|>=(2R_min/pi)|theta-phi| and ||gamma''||<47.26559; its exact scalar bound was also replayed. All endpoints remain smooth legal Jordan materials.

The complete real Dirichlet space splits by the two coordinate reflections into NN, ND, DN and DD quarter problems. ND and DN grounds are exactly 1 and simple, their higher spectra exceed 1, the DD ground exceeds 1, and the NN ground is below 1. None of these facts alone excludes excited NN eigenvalues at 1. C's finite exceptional set is not assumed to avoid the proposed source rectangle.

## 3. New full-spectrum lemma: the diagonal-odd NN sector is above 1

### Statement

For EVERY t in [0,T], the complete NN quarter spectrum odd under theta -> pi/2-theta lies strictly above 1. The same is true of the entire DD quarter spectrum. There is a positive, not numerically evaluated, uniform gap on this compact family. Every radial/angular mode in those sectors is included.

### Proof

Let H_t be the half-quarter 0<theta<pi/4 with the same two radial walls. Its mixed form has Neumann condition at theta=0 and Dirichlet at theta=pi/4 and on both walls. Let lambda_H(t) be its ground eigenvalue. For every admissible H_t function, zero extension into pi/4<theta<pi/2 is admissible for the FULL quarter ND form: its diagonal trace is zero, its theta=pi/2 trace is zero, and the Neumann side imposes no essential trace condition. The extension preserves both energy and mass. Hence

    lambda_H(t) >= lambda_ND(W_t)=1.                        (3.1)

Equality is impossible. A half-quarter minimizing function extended by zero would attain the full quarter ground Rayleigh quotient, so it would be a full ND ground eigenfunction. It vanishes on the nonempty open upper half-quarter, contradicting positivity (or interior unique continuation). Compact variational attainment on the separated Lipschitz domains pays strictness:

    lambda_H(t)>1.                                         (3.2)

An NN function odd across the diagonal has zero trace on that diagonal. Restriction to H_t and odd reflection give exactly the complete half-quarter mixed form; the energy and mass each double. Thus EVERY NN diagonal-odd eigenvalue is at least lambda_H(t)>1. This is not a claim about only its first angular harmonic.

Similarly the DD form is a subspace of the quarter ND form. Equality of the ground levels would give a positive ND ground with both zero value and zero normal derivative on the former Neumann side, impossible by reflection and continuation. Therefore lambda_DD(t)>1. Both ground levels are continuous under the explicit smooth separated domain pullback. Define

    delta_2=min_(0<=t<=T) min(lambda_H(t)-1,lambda_DD(t)-1)>0. (3.3)

This is an existence bound, not a computed numerical gap. It uses the exact variational family, never the failed finite shell radius or a presumed avoidance of exceptional parameters.

### What remains of NN

The diagonal-even NN subspace is NOT controlled by (3.2). It has the NN ground below 1 and may have other eigenvalues equal to 1. C's analytic-Fredholm finite exceptional set remains for this subspace. No full complementary inverse at the numerical event is certified; no claim that the complete kernel is exactly two there has been proved. The following source argument is deliberately arranged not to need it.

I tested the tempting remaining implication rather than assuming it: 'the half-quarter ND ground is above 1, so the second half-quarter NN eigenvalue is above 1.' Changing a side from Neumann to Dirichlet is not a codimension-one form constraint in two dimensions. A precise nonphysical test is the rectangle (0,4) times (0,1), with Dirichlet on the first-coordinate endpoints. Its NN angular problem has first and second eigenvalues pi^2/16 and pi^2/4; its ND angular ground is 5pi^2/16. Scaling both lengths to make the latter 1 leaves the NN second eigenvalue 4/5. Thus the asserted interlacing is false without another geometric estimate. This is only a test of that variational inference, not the annular family or a scattering example. In the actual NN-even sector, restriction to the half-quarter has Neumann, not zero, diagonal trace. Zero extension used in (3.1) is therefore unavailable; imposing a cutoff would have to pay its full diagonal trace energy. No such bound has been established here.

## 4. New original-source consequence: a missing C4 character through all crossings

Let O be rotation by pi/2 and define the orthogonal character projector on fields and covariantly on wall data by

    Pi_2 w(x)=(1/4)sum_(j=0)^3 (-1)^j w(O^(-j)x).           (4.1)

Thus (Pi_2 w)(O^(-1)x)=-Pi_2 w(x). Both walls and the original domains in (1.1) are O-invariant; the projector commutes with Helmholtz, trace and normal derivative. It preserves every source regular part and outgoing tail; it is not angular truncation.

### Complete kernel statement

If a full Dirichlet function has character 2, rotation by pi acts as +1. Its two axial parities must therefore be both even (NN) or both odd (DD); the ND/DN mixed sectors have pi-rotation -1 and contribute nothing. On an NN function the pi/2 rotation equals diagonal reflection, because the difference is an axial reflection under which that function is even. Character 2 therefore means diagonal-odd NN. Section 3 excludes this entire sector at energy 1. DD is already excluded. Consequently

    Pi_2 K(V_t,1)={0},    for every t in [0,T],              (4.2)

including every excited NN resonance. Such extra resonant NN functions, if present, are diagonal-even and hence rotation-character 0. The full kernel may be larger than two; it still has no character 2. Equation (4.2) is stronger for this family than a dimension lower bound. It does not assert a finite global kernel bound or a general absence of NN crossings.

In particular, this proof does NOT require energy 1 to remain the second eigenvalue of the complete annulus. Diagonal-even NN crossings can change its global spectral index. Only the exact GROUND value in the mixed ND/DN sectors is used. The original problem's high-index and arbitrary-kernel possibilities have not been removed by a hidden full-index assumption.

### Where the ORIGINAL unit plane enters

Project the SAME actual inner total field, not a new scattering experiment. Its incident part is exactly

    Pi_2 p(x,y)=[cos x-cos y]/2.                            (4.3)

It is nonzero and cannot be canceled at infinity by the rotated sum of the actual outgoing scattered field. Along (r,0), the average squared modulus of (4.3) on [L,2L] tends to 3/8, whereas the scattered part is uniformly O(L^(-1/2)). This is the specific original coefficient-one incoming constraint. No L2 substitute for its atomic incoming datum is used.

Suppose the actual complete far fields of D_t and Omega_t agreed. Rellich plus continuation identifies their total fields outside Omega_t. The restriction of U_(D_t) to V_t is then a full Dirichlet kernel vector, since the outer field is zero on its entire wall. Applying Pi_2 and (4.2) gives Pi_2 U_(D_t)=0 on the annulus. Continuation in the connected own exterior of D_t gives zero everywhere there, contradicting (4.3) and outgoing decay. Therefore

    F_(D_t) != F_(Omega_t),  for EVERY t in [0,T].            (4.4)

This proof retains complete NN crossings, all actual q zeros, both phases, both full walls and every outgoing mode. It does not use nonvanishing of q or a winding integer. In particular, a certified source zero in C's rectangle would not invalidate (4.4).

This is a NEW AUTHOR strengthening of the family exclusion: C002 previously excluded the rank-two portions (or portions with a one-dimensional relevant even kernel). The present proof also covers its retained arbitrary-multiplicity NN crossings. It is not independent acceptance of C002 or of this new argument, not a general N2/X2/X0 theorem, and not a claim of literature priority.

## 5. Full source and physical output, not just a symmetry count

Let q_t be the ACTUAL original outer source and N_t the normal image of the COMPLETE complexified kernel, with any extra NN modes included. By (4.2) and equivariance,

    Pi_2 N_t=0,
    inf_(n in N_t) ||q_t-n||L2(Sigma_t) >= ||Pi_2 q_t||L2(Sigma_t)>0. (5.1)

The last inequality is genuinely source-specific. If Pi_2 q_t vanished identically, Pi_2 U_(Omega_t) would have both zero value and zero normal derivative on the entire original wall. Weak zero extension across a smooth patch, regularity and interior continuation make it zero in the connected exterior. Its incident part is again (4.3), while its scattered part decays. This contradiction proves Pi_2 q_t is not zero. No pointwise division or source nonvanishing assumption is used. A zero q(theta_*) at one or two boundary points says nothing about the nonlocal four-point function

    (Pi_2 q)(theta)=[q(theta)-q(theta-pi/2)+q(theta-pi)-q(theta-3pi/2)]/4. (5.2)

The normal vector transformation in this formula is exact because physical rotation carries nu(theta) to nu(theta+pi/2); the arclength speed is pi/2-periodic. Thus the unitary pullback sqrt(speed/b) also commutes with Pi_2. This is the full physical wall norm, not a probe norm or old disk angular measure.

There is a direct full-output statement, stronger than merely refusing an inverse estimate from source size. Define R_t=F_(D_t)-F_(Omega_t). Then

    Pi_2 R_t !=0.                                          (5.3)

Indeed Pi_2 R_t=0 would make the outgoing difference of the two projected fields zero outside Omega_t by Rellich. Its inner total field would again have zero values on both annular walls and character 2, yielding exactly the contradiction in Section 4. This does not assume that a general lower bound on a wall norm controls far field from below.

One can also see the entire source/trace remainder. Let T_2 be the outer trace of Pi_2 U_(D_t). The character-2 annular Dirichlet problem is invertible by (3.3); let Lambda_A,2 map T_2 (zero inner trace) to its outer conormal. Let Lambda_out,2 be the actual outgoing exterior DtN with normal pointing out of Omega. The difference Pi_2(U_D-U_Omega) is outgoing, so normal continuity of the actual inner field gives

    (Lambda_A,2-Lambda_out,2) T_2 = Pi_2 q_t.                (5.4)

Every operator here acts on the full character subspace, with all radial/angular modes. These are mathematical forward maps on the declared geometry, not additional measured DtN data or new physical incident fields. The right side is the original outer source, not a load chosen to close a kernel. Its nonzero value proves T_2!=0; if desired the bounded-operator inequality gives

    ||T_2||H^(1/2) >= ||Pi_2 q_t||H^(-1/2)
                     /||Lambda_A,2-Lambda_out,2||.          (5.5)

No numerical denominator is enclosed. The forward far-field map applied to T_2 gives (5.3); no ill-posed inverse is silently bounded. Equation (5.4) is a standard Green/Cauchy interface, not itself a new exclusion. Its new decisive premise is (4.2), paid from the actual mixed-ground geometry, together with the nonzero actual original source.

On the compact exact family the actual outer solutions and both far fields vary continuously after the smooth fixed-wall pullback. This follows, for example, from the complete invertible combined equation (.5I+K'-iV)q=partial_nu p-ip: its pulled-back operators vary continuously and local inverse continuity patches over the compact family. C002 reconstructs injectivity through the interior impedance identity and exterior uniqueness; no interior Dirichlet resonance is omitted. It follows qualitatively that

    min_[0,T] ||Pi_2 q_t||L2(Sigma_t)>0,
    min_[0,T] ||Pi_2 R_t||L2(S1)>0.                         (5.6)

These constants are NOT evaluated. The first remains valid even though the FULL kernel projection may jump at NN crossings. The second follows from actual forward continuity and pointwise nonzero (5.3), not a source-to-far-field inverse. This also supplies a qualitative open neighborhood of the compact symmetric family that has no equal-data pairs. It provides no explicit neighborhood radius and in particular does NOT certify that eta=.05 lies in it.

Here 'neighborhood' can be taken in the C^4 radial-graph topology for the two walls, restricted throughout to C-infinity legal endpoints. The uniform positive gap in (2.5) keeps such sufficiently small charts separated. The pulled-back logarithmic kernels and regular kernels of the combined equation vary in operator norm on continuous densities under these changes; local inversion at each actual exterior problem and a finite cover of the compact parameter interval justify the asserted forward continuity. No numerical inverse bound or finite eta radius is extracted, and no merely C^4 endpoint is promoted to an original legal material.

At an exact kernel projection f=0 and e_aug=-e_red; the full response relation R=-R_D,surf^infinity e_red remains. At the failed finite-shell fits the boundary lift contributes f=-L ell and a changed conormal, and the full relation is R=-Rvol f+Rsurf e_aug. Neither the .2004 nor 5.356 wall error is erased by (4.2). Off-root changes still retain the differentiated/moved surface operator and the body response. No reported full physical norm near 26 or 27 is accepted without its missing complete forward enclosure.

## 6. What this pays, and does not pay, at the candidate event

1. The selected mixed-ground normal pair in C002 is nonzero with degree one on the WHOLE symmetric family. Its positivity/Hopf proof concerns the selected pair. At an NN crossing it is not the complete normal space. MAIN002's conditional common-conormal crossing is therefore not instantiated by that selected pair here and remains independently unreviewed.
2. The complete NN diagonal-even complement is still unpaid at the numerical event. A finite exceptional set is not a license to avoid it. Its possible resonant functions now have a specified character, so no such crossing repairs the original missing character on this symmetric family.
3. The uniform 2e-7 actual-source estimate in C002 Section 7 is still absent. Nyström agreement, point samples, and numerical winding do not pay it. If C003 proves an actual q zero, that is a genuine event but not matching, by (5.1) and (5.3).
4. The eta=.05 walls break the symmetries used in (4.2). They are legal outer geometries, but no corresponding full exact locked inner material or finite inner-control cost is certified. They cannot be rejected by simply applying (4.2), nor promoted by leaving C001's winding hypotheses.
5. Coordinator007's inner-control onto proof is sound at its stated rank-two base: a nonzero real quadratic annihilating the inner normal pair factors or is definite/semidefinite, giving zero Cauchy data for a nonzero combination on a subarc. Three real controls then give a local full-Schur inverse. This does not supply the missing complete NN-even gap, a numerical inverse norm, or eta=.05. It is author-level and local only.
6. Coordinator008 was not substituted for C's proof. No assertion past t=1.61, no cusp endpoint and no new Faber-Krahn application is a premise of (4.4).

## 7. A different actual-source cross-test: P's phase-shear tensor

Because full NN-even isolation remains open, I tested whether P's independent original-source identity can supply a further obstruction or missing quantitative estimate. This is not a reassignment of P into a seed reviewer.

For a complete actual original wall let nu point from material into fluid, tau=Jnu, q=partial_nu U and omega=Im(conjugate(q)partial_tau q). The derived mathematical field v_e=(e.grad-ik e.d)U=(e.grad-ik e.d)s is outgoing because it annihilates the ORIGINAL plane; it is not new physical illumination. Its exact traces are

    f_e=(e.nu)q,
    g_e=(e.tau)q_s-kappa(e.nu)q-ik(e.d)q.                   (7.1)

The imaginary outgoing Green flux is ||F_e||^2/(8pi), with F_e=ik[e.(theta-d)]F. Thus the full wall identity is

    int (e.nu)(e.tau)omega -k(e.d)e.Q
       = k^2/(8pi) int [e.(theta-d)]^2 |F|^2,
    Q=int nu|q|^2 = k/(4pi)int(theta-d)|F|^2.                (7.2)

The last force formula and constants are reconstructed in P's full body using the actual plane evaluation F_v(d) and the outgoing cross coefficient i/(4pi). Substitution uses (a-b)^2+2b(a-b)=a^2-b^2 and gives

    S_D=int sym(nu tensor tau)omega
       =k^2/(8pi)int(theta theta^T-d d^T)|F_D|^2.           (7.3)

The trace is zero and the transverse entry is strictly positive for one nonempty actual obstacle. The curvature term in (7.1) disappears only because its imaginary part is zero; no positive curvature or positive integrand is assumed. All q zeros remain allowed.

For TWO actual obstacles, put R=F_D-F_Omega and w(theta)=(e.theta)^2, e perpendicular d. Their difference is exactly

    (8pi/k^2)e.(S_D-S_Omega)e
       =2 Re int w conjugate(F_Omega) R + int w |R|^2.      (7.4)

The positive term is paired with the complete original cross term. At a hypothetical zero-wall annulus the bounded-cell calculation yields S_outer-S_inner=0: reversing both normal and tangent reverses omega once. This is exactly the equality of the two original radiation moments, not an unpaired positive wall flux. Away from a matching, the outer trace of U_D is nonzero and the zero-wall cell identity cannot be applied there.

Our new nonzero character-2 component does not give the missing sign in (7.4). Multiplication by sin^2 theta=(1-cos2theta)/2 couples characters j and j+2. Thus it does not orthogonalize the cross term against Pi_2 R. To test the precise inference, in the purely algebraic output space take F_Omega=epsilon/2 and R=epsilon cos2theta with real nonzero epsilon. Then int sin^2theta cos2theta=-pi/2 and int sin^2theta cos^2(2theta)=pi/2, so the right side of (7.4) is zero although Pi_2 R=R!=0. The other tensor entries also agree by evenness and trace zero. This is NOT a physical far-field realization or an alternative source: it refutes only a deduction from this finite tensor alone. No physical q is replaced in the actual identities.

Likewise omega vanishes at a point where q=0, but a single vanishing point does not contradict the positive whole-wall integral in (7.3). The signed geometric weight and all other wall points remain. P's regularized-current identity also retains the entire zero-wall boundary concentration; its explicit square-field diagnostic prevents replacing that contribution with an interior-only vortex index sum. I do not claim those local eigenfields are original plane scatterers.

The attempted new closure from P is therefore blocked at a precise line: a nonzero missing-character actual response does NOT give a sign to the retained mixed term 2 Re int w conjugate(F_Omega)R. No original two-wall relation currently supplies that sign. The source-character proof in Sections 3–5 succeeds without that false closure, but only for its symmetric family.

## 8. Scoped review adjudication, provenance, and status

After reading R002's complete reconstruction, first report, scope, replay and postcheck receipts, I retain its one-nonauthor support for C001's exact conditional winding theorem and circular nonvanishing certificate, C's specified outer source/physical signs, and MAIN001's inner source derivative and stated symmetry argument. Its actual unmodified Node replay returned exit 0 and the reported bytes agree; its later instrumentation is supplementary reviewer-authored evidence. This is not RETHLAS_VERIFIED, Lean or two fresh complete-branch reviews. It does not cover MAIN002, C002, P002, this MAIN003, coordinator stronger orbit counts or nonlinear sample endpoints.

R002 has a provenance sentence about missing old raw logs. Its supplied INPUT_HASH_CHECK has 39 entries, all marked present/matching; my present recheck against the current exact C001 and own MAIN001 files finds 39/39 present/matching. The source proofs are unchanged. This observation does not rewrite the report, invent historical reading, or enlarge its review. The separately planned R003 clarification is not presumed received.

Strongest NEW paid author relation: the complete spectral character absence (4.2), yielding the original full-source lower obstruction (5.1) and actual physical character mismatch (5.3) for the WHOLE exact symmetric family, even at all retained NN crossings. The remaining NN-even spectrum is not isolated. No claim is made that C's numerical event occurs or misses it.

U unresolved; B not constructed; certified near-root absent. General N2/X2/X0/M and original CB2D remain open. The original same-S/original-mu R005 C scope is unchanged. This work uses actual wall/source and far-field norms, not that angular measure. Hidden fluid is not identified in any general X2 setting. The new result is a scoped author family exclusion, not a complete branch or terminal theorem.

**First unpaid terminal arrow:** leave the excluded symmetric family through a quantitatively controlled, genuinely symmetry-broken legal geometry with its COMPLETE spectral/source response, and pay the nonzero character-2 response rather than merely a pointwise source event. At present eta=.05 supplies no such locked geometry or response contraction; the full NN-even gap at its intended base and all inverse/radius/cumulative costs remain unpaid.

**Single next decision:** keep C003's already specified uniform source-event enclosure only as a bounded escape-event test; drop the symmetric family, including all its NN crossings, as a terminal root lead. A successful event alone must not trigger further spectrum/inverse spending without a concrete finite symmetry-breaking full-response mechanism. This is a stage allocation boundary, not a round stop or a claim that all possible nonlinear/general methods fail. P remains an independent general researcher.

## 9. Reproducibility and limits

INPUT_BINDING_003.json records 133/133 current packet checksum matches and the separate 39-entry provenance check. READ_LEDGER_003.json separates full mathematical reading, metadata checks and exact reuse. C_FAMILY_SCALAR_CHECK_003.js is a clearly labeled write-free version of C's exact scalar arithmetic; only its sibling JSON writer was removed, so it cannot alter the frozen input. Its actual return is saved separately. No numerical event solver, source discretization, node-count sweep, finite shell solver or changed-geometry forward computation was run here.

To reconstruct the new theorem, verify the half-quarter zero-extension comparison (3.1)–(3.2), the full reflection/rotation decomposition leading to (4.2), and the original incoming mean-square contradiction (4.3). Then check source/normal equivariance and actual projected Rellich for (5.1),(5.3). These arguments retain every mode. Quantitative source-event and NN-even estimates are explicitly absent. New proof and old review boundaries remain distinct; no whole verifier or formalization is invoked.
