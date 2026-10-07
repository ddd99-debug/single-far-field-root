# Independent seed, radial, and finite-order review

Run: `20260909T014255Z_a1b8a6a0cef8`.
RH_MODE = AUDIT_RH. Mathematical role: inherited GPT-6 Astra / ultra.
Allowed history: the current submitted statement/proof and explicitly cited primary sources only. No earlier verdict was used. This reviewer did not change any frozen source, branch, runtime, canonical control file, or Goal status.

This is a bounded component review for the root verifier, not the final combined verification verdict. The assigned mathematical portions contain no detected critical error or gap. The numerical replay below verifies a finite inverse and root enclosure only; the infinite inverse and analytic field conclusions were checked separately against the written estimates.

## Assumptions and dependency boundary

The assigned application is normalized to k=1 and d=e_z. The radii a<b are the first two positive zeros of j_1; Psi=theta_x+i theta_y, U_0=j_1(r)Psi, and p=exp(i x_z). The canonical M33, M47, and direct M48 choices must be retained exactly. Higher orders use the displayed deterministic correction with outer graph coefficient zero and standing regular coefficient alpha_(n,1m)=0. This last condition is a condition on the j/y interpolation coefficient alpha, not an additional condition setting alpha+i beta to zero in the incident/outgoing split.

The objects are actual positive smooth radial graphs and entire/actual outgoing Helmholtz fields. The conclusion checked here is actual finite-order scattering agreement and the coherent formal data needed by the separate Borel construction. There is no claim of convergence in order, a common finite-N estimate interval, or a coefficient-one plane pair at nonzero parameter.

The proof's own sections were checked in their local written order. Forward references to complete carrying proofs were resolved against those appended proofs. The root reviewer is handling the external-reference stage (Kirsch and DLMF) and the Borel/spectral/Cauchy conclusions.

## Finite-order companion, Sections 1--2

1. The exact first coefficient is W_p-U_0, with incident p-U_0 and outgoing part V_p. Its boundary trace equals that of W_p because j_1(a)=j_1(b)=0. The fixed quadratic and third coefficients are expressly retained.
2. The angular class sum exp(i m phi)(1-t^2)^(|m|/2)F_m(t) is a whole-sphere expression: each angular prefactor is a power of Psi or its real conjugate. Products with opposite azimuthal signs leave an integer nonnegative power of 1-t^2. Finite products, conjugation, and polynomial factors preserve finite exponential type.
3. The finite-band equivalence with an A1 coefficient bound C A^l/l! is valid. The forward Taylor truncation has polynomial degree below l; the fixed shift by |m| and polynomial factors from Cauchy/Stirling estimates are absorbed into a larger exponential constant. The reverse associated-Legendre formula has only polynomial normalization factors at fixed m and geometric polynomial-coefficient growth; summing the factorial majorant yields an entire finite-type amplitude.
4. These are fixed-order assertions. Nothing in the algebra supplies or requires a uniform constant over future orders.

## Finite-order companion, Section 3: actual radial estimates and every resonance

1. The positive Hankel-square polynomial has the correct coefficient and highest term D_l^2 r^(-2l). Its adjacent backward coefficient ratio is exactly 2q/[(2q-1)(l+q)(l-q+1)]. The upper estimate by 2/[(l+1)(l-q+1)] produces the stated exponential bound after taking square roots.
2. The regular Bessel series bound is valid. Fixed radial derivatives are controlled by the stated recurrences with finitely many index shifts and polynomial factors; finitely many low degrees are harmless. Cartesian derivatives on a positive-radius compact annulus reduce to such radial/angular derivatives with bounded powers of 1/r.
3. For alpha geometric and beta bounded by C A^l/(l!)^2, both real-annulus series and all fixed derivatives have summable factorial majorants. Their traces and fixed radial derivatives have A1 harmonic coefficients. Thus the fields exist on all r>0, not just the original closed shell.
4. Reversing the finite Hankel polynomial gives i r^(l+1)h_l(r)/D_l = exp(i r) sum_(s=0)^l (-i r)^s p_(l,s)/s!, with p_(l,s)=product_(q=0)^(s-1)2(l-q)/(2l-q). Each factor is in (0,1]; dominated convergence by M^s/s! is valid uniformly on fixed real compact radial intervals. The real part is the normalized singular symbol -r^(l+1)y_l(r)/D_l, tending to 1. The normalized regular series tends to 1 as well.
5. Delta_0=sin(b-a)/(ab) has the correct sign and is nonzero: consecutive roots satisfy pi<b-a<3pi/2. Delta_1=0 follows from j_1(a)=j_1(b)=0.
6. For every l>=2, the positive Hankel-square polynomial is strictly larger than the l=1 polynomial on r>0. The Wronskian gives phase derivative 1/[r^2|h_l(r)|^2]. The l=1 phase increment between its consecutive real-part zeros is exactly pi. Hence the l>=2 increment lies strictly between 0 and pi, so Delta_l>0. This controls every finite angular degree, not just a tail.
7. When both normalized fixed-radius symbols are in [1/2,2], the small/large product ratio in Delta_l is at most 16(a/b)^(2l+1). Making it at most 1/2 leaves Delta_l >= (b/a)^l/[8a(2l+1)]. All finite exceptions are nonzero and can be included in a constant.

## Finite-order companion, Section 4: interpolation and global classes

1. The Cramer formulas solve both radial trace equations. In l=1, alpha=0 and beta=F_a/y_1(a) supply both traces precisely when P_1F_b=tau P_1F_a. The root Wronskian yields y_1(R)=-1/[R^2 kappa_R], so this denominator is nonzero.
2. The A1 data and determinant lower bound imply alpha geometric and beta A2. The alpha numerator has D_l/l!, bounded by 2^l; the beta numerator has 1/(E_l l!), and E_l >= (l+1)!. Remaining factors are geometric or polynomial and can be absorbed.
3. The split v=sum(alpha+i beta)j_lY_lm and U^s=sum(-i beta)h_lY_lm is correct: its sum is alpha j_l+beta y_l.
4. The regular solid-harmonic identity has the correct factor 2^s s!(2l+2s+1)!!. On every complex ball the harmonic polynomial is bounded by a geometric factor times a polynomial in l and the ball radius to degree l. The remaining Bessel series carries 1/E_l. The resulting majorant proves normal convergence on all C^3. Cauchy estimates on larger balls give all complex derivatives; the Helmholtz equation and regularity at the origin follow termwise and by normal convergence.
5. For the outgoing sum, smooth convergence on every positive annulus was already proved. On each fixed positive sphere its trace determines the unique spherical outgoing Dirichlet extension, whose modal coefficients are exactly those of the displayed Hankel sum. This proves actual radiation and a smooth far field without exchanging an infinite angular sum with a nonuniform large-radius asymptotic.

## Finite-order companion, Section 5: exact load, moving flux, and recursion

1. The degree-n load includes precisely j<n and the positive radial Taylor orders; there is no missing s=0 term because j<n. The condition k_i<=n-1 removes the not-yet-selected degree-n graph coefficient. Every sum at a fixed n is finite and belongs to the angular algebra.
2. The actual finite lower-order field is Helmholtz on r>0. The genuine lower-order graph traces begin at epsilon^n by the induction hypothesis. The normal derivative is kappa_R Psi+O(epsilon), the area is R^2+O(epsilon), and the normal is theta+O(epsilon). Thus every geometry correction first enters the flux at epsilon^(n+1).
3. The current's leading outward-from-ball flux is -epsilon^n R^2 kappa_R Im integral bar(Psi)L_(R,n). The inner shell normal has opposite sign, so divergence zero equates the two outward-from-ball fluxes. The stated compatibility and the reality of delta_plus follow with the displayed signs.
4. The exact projections are 4/5 onto bar(Psi), 2/5 onto theta_z, and zero in the azimuthal orders 3 and 2. Together with P_1(Psi)=Psi they identify real rank five. Reality imposes exactly the real Psi coefficient condition because integral |Psi|^2 rho is real for real rho.
5. The displayed real polynomial correction solves all three complex degree-one equations, including a possibly nonzero degree-one m=0 term. It never divides by Psi, so polar points are included. With rho_b,n=0 it makes P_1F_b=tau P_1F_a.
6. Adding the degree-n graph term contributes exactly kappa_R Psi rho_R,n at that order. Adding U_n contributes U_n(R). These cancel, and earlier coefficients remain unchanged. No terminal truncation order appears in the operation, so ordinary recursion gives a single coherent infinite sequence after the fixed third seed. Endpoint-preserving finite polynomials are correctly excluded from that sequence.

## Finite-order companion, Sections 6--7: genuine scattering and endpoints

1. At any fixed N the finite graph polynomial remains positive and strictly nested on a sufficiently small interval. The actual finite field sum is defined across inward and outward collars of both boundaries. Ordinary finite Taylor's theorem therefore gives the residual in every fixed C^m norm.
2. On a fixed truncated annulus, the exact spherical outgoing DtN has nonpositive real form and strictly positive imaginary form. A positive mass shift is coercive; the removed mass term is compact. A kernel vector has zero outer trace by the imaginary identity, then zero outer Neumann trace and hence zero field by Cauchy uniqueness and continuation. Fredholm index zero yields invertibility.
3. Smooth radial pullback coefficients preserve invertibility locally by a Neumann inverse. A fixed H^(1/2)-to-H^1 lifting supported away from the outer sphere gives the uniform boundary-to-outer-trace bound. The exact outgoing error has negative residual as boundary datum because the constructed incident cancels the physical incident.
4. The fixed-sphere Green formula is bounded H^(1/2)->C^m for every fixed observation order: the DtN maps H^(1/2) to H^(-1/2), and the observation kernels are smooth on a compact product. Thus the residual produces genuine O(epsilon^(N+1)) far-field error, and the common outgoing polynomial cancels between the two obstacles.
5. Subtracting epsilon^(N+1)sum_(j=2)^N v_j changes the incident by that order in every required local norm. Linearity and the same uniformly bounded direct map preserve the finite-order conclusion. At epsilon=1 the incident algebraically equals p. No graph or agreement assertion at that endpoint follows or is claimed.

## Direct third construction, Sections 1--7

1. The lower whole-trace equations use W=W_p-U_0 and retain the frozen g. Differentiating the l=1 ODE gives j_1''(R)=-2 kappa_R/R and j_1'''(R)=(8/R^2-1)kappa_R.
2. The complete degree-three trace consists of T+f Z'+g W'+f^2W''/2+f g U_0''+f^3U_0'''/6+h U_0'. Therefore eta_R=h_R-2f_Rg_R/R+[(8/R^2-1)/6]f_R^3 is the correct shift.
3. The A1 first-order bound and the A2 second-order bound provide actual inward collars for W and Z. On the quadratic surfaces their finite-field trace first starts at order three. The same flux expansion applies, and the extra multiple of kappa_R Psi is real; it contributes no imaginary flux. This gives the correct reality condition for the third load.
4. The rank-five correction includes the two real components of delta_0. It enforces all l=1 equations. The chosen eta_b=0 leads to the stated h_b after the cubic interpolation shift; it is not silently replaced by the general n=3 correction.
5. The third load's azimuthal support is contained in {-2,-1,0,1,2,3,4}. Each term has A1 angular data: f Z', g W', and f^2W'' each belongs to the finite-band finite-type algebra. The Cramer estimates and whole series yield entire v_3 and an actual outgoing T^s on all r>0.
6. The physical third coefficient is identified by outgoing Dirichlet uniqueness after the exact boundary Taylor identity. Smooth pulled-back inversion and the fixed-sphere far-field map yield the actual fourth-order remainder for the cubic paths. The complete collar and curved-right-hand-side supplements support the needed strong expansions; no analytic-in-parameter conclusion is used.

## Quadratic construction, Sections 1--5

1. With W_p in azimuthal orders 0,2 and f in orders -1,1, Q=f partial_r W_p has exactly the listed possible orders -1,1,3. Direct multiplication gives all three amplitudes with the signs displayed.
2. The forcing bound |q_j|<=C16^j/(2j-3)!! and the exact M33 row estimate give A1 for S, since factorial denominators dominate any fixed polynomial shift. Differences, the triangular B tails, and addition of the regular incident coefficients give A1 for Y and X. This is derived from the full infinite inverse, not a finite truncation.
3. Transfer and fixed radial derivative multipliers cost at most a geometric factor times a polynomial in l. The entire amplitude products retain finite exponential type, which yields A1 for the entire quadratic load.
4. The current flux of W_p with boundary value -kappa_R Psi f_R implies the stated weighted imaginary identity. The Wronskian produces the same tau as radial compatibility; hence delta_plus is real. No m=0 degree-one contribution occurs in this load.
5. The real quadratic correction has the correct 5/4 coefficient and solves the bar(Psi) projection with no pole division. Cramer interpolation and its global convergence are as checked above.
6. The true interpolating first field is W_p-U_0. Its radial derivative subtracts kappa_R Psi. The correct second graph coefficient is g=h+f+f^2/R, making the actual second trace equation exactly the solved equation Z+Q+kappa_R Psi h=0.
7. For the endpoint-preserving cubic incident the third incident remainder is -epsilon^3 v_2. The appended curved-right-hand-side proof retains it in the outer transparent condition and glues the remainder as its incident part plus an outgoing Poisson extension. This yields the claimed genuine O(epsilon^3) error for both incident paths without applying the linear-path zero-incident-remainder assertion to the cubic path.

## Canonical M33 first-order construction, Sections 1--9

1. The rational brackets isolate simple j_1 zeros. The elementary tangent-branch argument in the carrying proof identifies them with the first two positive zeros. The regular j_1 Psi base has the stated entire/Herglotz extension and zero scattered field on both balls.
2. The physical derivative boundary equation and the distinction W_p versus W_p-U_0 are correct. The two have identical boundary values, while their radial derivatives differ by kappa_R Psi.
3. The Legendre identity Q_l=-l(l-1)P_l+2sum_(j<l,j=l mod 2)(2j+1)P_j includes the two low rows. Eliminating X using the inner real-phase condition gives exactly [B diag(tau)-diag(bar(tau))B]Y=d(b)-diag(bar(tau))d(a).
4. Direct subtraction of the residual rows gives L_(j-2)-L_j=e_j(HS)_j-(R_(j-2)-R_j), with all three displayed H coefficients. In particular bar(tau_j)-bar(tau_(j-2))=e_j-delta_j gives the upper coefficient -(1+d_j)delta_j/e_j. The coefficients multiplying nonexistent S_0 or S_1 vanish. The eventual residual limit zero therefore recovers rows 0 and 1; none is dropped.
5. The all-order Hankel estimates give |tau_j|/|tau_(j-2)|<3/4 and |tau_(j-2)|>(4/5)(a/b)^(j-1). Consequently |e_j|>(a/b)^(j-1)/5. The delta estimates give |delta_j/e_j|<15H_j^* and |delta_(j-2)/e_j|<40H_(j-2)^*.
6. Summing diagonal/lower/upper row deviations gives at most 15(1+j/2)H_j^*+20(j-2)H_(j-2)^* <=30jH_(j-2)^*. The exact ratio H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)] proves monotonicity of the tail bound. The omitted finite-to-tail entries are smaller than the same 30*130*H_128^* bound. Thus the finite inverse norm below 1000 and tail norm below 10^-200 do prove full bounded invertibility on ell-infinity by the Neumann series.
7. The forcing decreases factorially; the row equation then makes S and Y supergeometric, and in fact A1 as used above. The parity tails telescope absolutely. The triangular B tails and X decay sufficiently to justify every boundary series, fixed derivative, and residual limit.
8. The exact boundary reconstruction W_p=|Psi|^2 bar(K)+Psi^2K=2Psi Re(Psi K) is valid on the whole sphere. Thus f=-2Re(Psi K)/kappa is real analytic and real, vanishes at the poles, and satisfies the whole boundary equation without dividing by Psi.
9. The outgoing expansion is identified by the unique smooth spherical Dirichlet extension. The actual first derivatives for the two moving obstacles have the same incident and outgoing coefficients and satisfy the entire boundary equation. The smooth far-field topology follows from the supplied fixed-sphere addendum and direct problem bounds.

## Normalized Bessel-symbol source actually used

The normalized U_l series in `ACTUAL_BESSEL_SYMBOLS_v3.md`, Section 3, is correct: for 1<=m<=l its terms equal the positive beta integrals, and the omitted low-x part, the m>l hypergeometric series tail, and the added m>l integrated density tail are each bounded by the displayed factorial expressions. Each is O_delta(delta^l). The regular-symbol beta formula is also correct. Thus J_l(R), U_l(R) tend to 1 at fixed positive R. The unrelated reflected-sector and first-Born conclusions are not necessary for the assigned construction and were not imported.

## Fresh finite certificate replay

The submitted Python source was copied directly into `seed_review/certify_complex_dipole.py` and run with the permitted existing interpreter. No package or interpreter was installed or changed. The replay exited with code 0 and wrote `seed_review/replayed_certificate.json` with PASS at 768 bits. All 128 inverse row enclosures were produced, and the a/b balls agree with those displayed in the submitted certificate. The interpreter's optimization flag is 0, so Python assertions were active. Installed python-flint version: 0.7.1.

Raw stdout/stderr: `seed_review/replay_raw.log`. Interpreter, version, hashes, and assertion status: `seed_review/replay_metadata.json`.

Reproduction command from the verification workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T014255Z_a1b8a6a0cef8/seed_review/certify_complex_dipole.py' --output 'results/20260909T014255Z_a1b8a6a0cef8/seed_review/replayed_certificate.json'
```

The replay does not prove the infinite problem by itself. The full tail bridge, flux identities, all-degree resonance exclusions, and global convergence were verified analytically above. No Lean/formal proof or axiom audit was performed.

The separately supplied `exact_counterchecks.py` was also copied directly into `seed_review` and replayed with the same interpreter. It exited with code 0 and all 3366 exact Fraction checks passed. The new complete output is `seed_review/exact_counterchecks.json`, and stdout/stderr are preserved in `seed_review/exact_counterchecks_raw.log`. The source hash is `58560a51834cb38b714211a31dde9c77202cd99ecb909e135caabdf98e5c3511`, identical to the submitted exact-check source hash. These checks corroborate the transcription of the projections, finite Hankel coefficients/bounds through degree 40, and the third Taylor coefficient only. They are not substitutes for any all-degree, infinite-tail, flux, or convergence proof.

## Findings supplied to root

Critical errors: none detected in the assigned dependency chain.
Gaps: none detected in the assigned dependency chain.
The root's combined verdict must additionally depend on its complete Borel, spectral, incidence-kernel/Cauchy, empty-obstacle, and primary-source audits. No scoped construction is promoted here to the original fixed coefficient-one-plane uniqueness problem.
