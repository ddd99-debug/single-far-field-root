# Detailed sequential audit

The following 20 records were constructed by reading the markdown in its written order, not by a utility that divides the proof into claims. This audit used only the current input. All recorded mathematical findings have empty critical-error and gap lists.

## 1. First-order construction §1: radii, base field and theorem scope

1. The exact rational brackets isolate positive simple j1 zeros: g(r)=sin r-r cos r, g'(r)=r sin r; derivative has fixed nonzero sign throughout each initial bracket and endpoint signs are opposite.
2. These are the first two positive roots: g is increasing and positive on (0,pi), then strictly decreasing on (pi,2pi), increasing on (2pi,3pi), with one zero in each latter interval. The given brackets lie in these intervals.
3. At a positive g-root, j1'=g'/r^2 is nonzero. Thus kappa_a,kappa_b are real and nonzero.
4. The plane-wave integral differentiated with respect to x_x and x_y gives density (omega_x+i omega_y)/(4 pi i), with the stated j1 Psi normalization.
5. U0 vanishes on both spheres and is entire; zero scattered field satisfies the exterior Dirichlet problem uniquely.
6. The theorem is only equality of first far-field derivatives for small real epsilon; it does not assert exact equality at nonzero epsilon.

Finding: checked; no critical error or gap.

## 2. First-order construction §2: physical boundary derivative

1. At a base sphere, d_epsilon U_epsilon((R+epsilon f_R)theta)=W(Rtheta)+f_R partial_r U0(Rtheta)=0 gives W=-kappa_R f_R Psi.
2. The incident derivative of (1-epsilon)U0+epsilon exp(ix_z) is exp(ix_z)-U0, hence W=exp(ix_z)+V-U0 with outgoing V.
3. Subtracting U0 does not change either boundary trace because j1(a)=j1(b)=0.
4. A single outgoing V satisfying both complete boundary equations is identified with both physical scattered derivatives by exterior Dirichlet uniqueness.
5. Kirsch source checking is separately recorded; the proof's fixed-domain linear right-hand side permits the smooth Herglotz base and linear incident perturbation.

Finding: checked; no critical error or gap.

## 3. First-order construction §3: angular ansatz, identity and two-radius system

1. Q_l e^(2i phi)=(theta_x+i theta_y)^2 P_l''(t) is a global smooth spherical harmonic of degree l, so coordinate poles do not invalidate the ansatz.
2. The Legendre ODE gives Q_l=2tP_l'-l(l+1)P_l. Telescoping P_l' and the tP_j recurrence yield top coefficient -l(l-1) and lower coefficients 2(2j+1) at matching parity.
3. Thus B is the actual multiplication coefficient operator for (1-t^2) sum Y_l P_l'', including j=0,1 outputs.
4. At a, X=conj(BY)-p(a) makes the azimuth-zero trace conjugate to the azimuth-two amplitude.
5. At b, imposing the same equality and conjugating once yields B diag(tau)Y-diag(conj(tau))BY=d(b)-diag(conj(tau))d(a), with no change of phase or conjugation.
6. Only azimuthal orders 0 and 2 are needed to construct a sufficient response; no completeness claim about arbitrary velocities is used.

Finding: checked; no critical error or gap.

## 4. First-order construction §4: tridiagonal reduction and low rows

1. Dividing row j by 2(2j+1) gives the displayed L_j, with d_j*=j(j-1)/(2(2j+1)).
2. For l>j the tail difference L_(j-2)-L_j contributes (conj(tau_j)-conj(tau_(j-2))) S_(j+2). The l=j term contributes e_j Y_j; local diagonal terms contribute d_j* delta_j Y_j-d_(j-2)* delta_(j-2)Y_(j-2).
3. Substituting Y_j=S_j-S_(j+2) collects exactly the displayed three coefficients of e_j H, proving equation (4.5).
4. d_0*=d_1*=0 legitimately removes S_0,S_1; row j=2 recovers the relation between L_0 and L_2, and row j=3 between L_1 and L_3.
5. HS=q alone fixes residuals only up to two parity constants. The later limit L_j -> 0 removes both constants; the proof does not discard the original low-degree equations.

Finding: checked; no critical error or gap.

## 5. First-order construction §5.1–§5.3: Hankel and regular-Bessel estimates

1. Every coefficient in the finite Hankel-square identity is positive for z>0. Its m=l coefficient is D_l^2, giving the lower bound.
2. Writing p=l-m, the successive normalized-term ratio is the displayed rational expression and is bounded by 2z^2/(p(l+1)); summing the exponential majorant and taking square roots gives the upper bound.
3. The integral formula for j_l has factor z^l/(2^(l+1)l!); evaluating the beta weight integral gives 1/(2l+1)!!, so |j_l(z)| <= z^l/E_l for every real z>0.
4. The primary DLMF identity and recurrence checks are assigned to the root auditor; no prior PASS is used.

Finding: checked; no critical error or gap.

## 6. First-order construction §5.4–§5.7: denominator and small imaginary-part bounds

1. From (5.1), |tau_j|/|tau_(j-2)| <= xi^2 exp(b^2/(j+1)+a^2/(j-1)); replacing xi<3/5,b<8,a<5 gives a decreasing upper bound in j>=128.
2. Fresh Arb verifies that upper bound at j=128 is <3/4 and exp(-25/127)>4/5. The reverse triangle inequality therefore gives |e_j| > xi^(j-1)/5.
3. Writing Im(h_b/h_a) explicitly and using |y|<=|h| gives the two terms in (5.6). They are bounded by 2 xi^(l+1) H_l* [1+xi^(2l+1) exp(64/(l+1))] and then 8 xi^(l+1) H_l* for l>=126.
4. Dividing by the e_j bound gives 40 xi^2 H_j* <15 H_j* and 40 H_(j-2)*; the indices exactly cover all needed tails and omitted finite-to-tail entries.

Finding: checked; no critical error or gap.

## 7. First-order construction §5.8–§5.9: all-index tail operator norm

1. The absolute row sum of H-I is bounded by (1+2d_j*)|delta_j/e_j|+2d_(j-2)*|delta_(j-2)/e_j|.
2. Using d_j*<=j/4 gives 15(1+j/2)H_j*+20(j-2)H_(j-2)*. Since H_j*<=H_(j-2)* here, this is <=30j H_(j-2)*.
3. The exact ratio H_(l+1)*/H_l*=64/((2l+1)(2l+3)) implies j H_(j-2)* decreases for every integer j>=130, not only sampled indices.

Finding: checked; no critical error or gap.

## 8. Certificate source: root enclosure and Hankel evaluation

1. The source was extracted only from the current prompt, without modifying supplied originals. Its exact replay used the required installed interpreter and existing flint.
2. fmpq endpoints remain exact through 320 bisections. The initial derivative sign and opposite signs are strict Arb tests; unresolved signs raise an error instead of being accepted.
3. The arb interval constructor encloses midpoint and radius; all exact roots remain inside the propagated root boxes.
4. h0 and h1 agree with outgoing spherical j+i y initial values; the recurrence propagates interval enclosures across the entire root boxes.
5. The e_j nonzero assertions cover every j=2,...,129 through the two parity blocks.

Finding: checked; no critical error or gap.

## 9. Certificate source: finite inverse and elementary bounds

1. The program constructs exactly H_F, two 64x64 principal blocks, including the specified diagonal and off-diagonal signs and scales.
2. Acb matrix inversion returned finite rigorous enclosures; all 128 inverse row sums passed the strict <1000 tests. This is validated interval computation, not a floating residual.
3. All three exponential constants and the exact rational 30*130*H_128* < 10^(-200) passed.
4. The fresh certificate parsed identically to the supplied JSON. Replay exit code was 0; stderr was empty.
5. Replay proves only the finite checks and constants. Infinite invertibility additionally requires the analytic tail norm argument.

Finding: checked; no critical error or gap.

## 10. First-order construction §6: finite-to-infinite inverse bridge

1. H0 is the direct sum of H_F and the infinite identity; therefore it is boundedly invertible on ell-infinity with norm <1000.
2. For rows j>=130, H-H0=H-I has row sum at most 30*130*H_128*. The lower couplings from rows 130/131 to F are already included in those tail rows.
3. For rows 128 and 129, the only omitted entries are upper couplings bounded by 15(1+j/4)H_j*. At j=128 this is 495H_128*<3900H_128*, and at j=129 monotonicity gives a smaller bound.
4. Every other finite row is identical in H and H0, so ||H-H0||<10^(-200) on ell-infinity.
5. H=H0[I+H0^(-1)(H-H0)] and the latter perturbation has norm <10^(-197)<1/2. The convergent Neumann series proves the full inverse norm <2000.

Finding: checked; no critical error or gap.

## 11. First-order construction §7.1–§7.2: forcing and solution decay

1. Cancellation of 2j+1 in R_j is exact. The Bessel and denominator bounds imply |q_j|<=C*16^j/(2j-3)!!; b/xi<16 and the remaining terms are smaller.
2. The finite forcing entries are finite because e_j !=0. Thus q belongs to ell-infinity.
3. S=H^(-1)q is the unique bounded solution. Each tail row gives |S_j-q_j|<=30j H_(j-2)*||S||_infinity.
4. Both terms in |S_j|<=|q_j|+30jH_(j-2)*||S|| decrease faster than every geometric sequence. Hence S and Y=S-shift_2(S) do too.
5. Absolute telescoping of Y reconstructs S; polynomial factors and geometric-tail bounds preserve this decay for BY and for X=conj(BY)-p(a).

Finding: checked; no critical error or gap.

## 12. First-order construction §7.3: convergence, radiation and residuals

1. The finite coefficient formula for P_l and each fixed derivative has at most geometric growth on each compact complex t-set. Supergeometric coefficients therefore make K_a,K_b entire, with termwise derivatives.
2. The tau_l bound is geometrically decreasing for large l. For a<=r<=M, (5.1) gives a geometric bound for h_l(r)/h_l(a), and the derivative recurrence adds polynomial degree factors at each fixed derivative order.
3. Thus the V series converges with all spatial derivatives to r=a and solves Helmholtz there and outside.
4. The smooth boundary trace has a unique outgoing spherical Poisson solution. Its modal coefficients are exactly those in V, identifying V and proving radiation without a nonuniform large-r interchange.
5. The established coefficient decay forces every L_j ->0; (4.5) makes L_j constant along each parity, so all original rows, including j=0,1, vanish.

Finding: checked; no critical error or gap.

## 13. First-order construction §8: real analytic velocities and both poles

1. Using W0=conj(W2), the trace equals |Psi|^2 conj(K)+Psi^2 K=2 Psi Re(Psi K).
2. f_R=-2 Re(Psi K_R)/kappa_R is real-valued and real analytic in global Cartesian angular coordinates.
3. At each polar zero of Psi, f_R=0. The complete trace identity remains valid there and vanishes quadratically, so no division by a zero base derivative is used.
4. Multiplying the formula for f_R by -kappa_R Psi gives the exact boundary condition on the entire sphere.

Finding: checked; no critical error or gap.

## 14. First-order construction §9–§11: legitimate shape path, scaling and scope

1. Bounded analytic velocities and the fixed positive gap b-a imply positive radii and strict nesting for all sufficiently small real |epsilon|; radial graphs have smooth boundaries and connected exteriors.
2. W=exp(ix_z)+V-U0 has the correct incident derivative, both full boundary conditions and the same outgoing correction.
3. Shape differentiability plus exterior uniqueness identifies V with each scattered derivative. Applying the construction to -f gives the negative-epsilon side as well.
4. Rotation and x->kx scale physical radii and velocities by 1/k and preserve the theorem for k>0 and d in S2.
5. For additive incidence the derivative is W_p, while interpolation subtracts U0 and its radial derivative kappa_R Psi. The proof explicitly retains this difference for second-order use.
6. Claims of an exact nonlinear pair, continuation to epsilon=1, or original inverse-obstacle resolution are expressly excluded.

Finding: checked; no critical error or gap.

## 15. Far-field topology addendum: fixed collar and incident perturbation

1. A smooth radial velocity admits a compactly supported real C2 ambient extension. Choosing the observation sphere beyond the support makes the pullback identity on a whole fixed collar.
2. Pulled-back H1 derivative convergence therefore gives ordinary H1 convergence of the scattered remainder on that collar.
3. The fixed-domain variational operator is invertible and varies continuously under small deformations; its incident right-hand side is linear. This proves continuity for the scattering response to the added incident direction and justifies its addition to the shape derivative.
4. No normal derivative convergence is inferred on a moving boundary.

Finding: checked; no critical error or gap.

## 16. Far-field topology addendum: trace, DtN and C^m far field

1. The fixed smooth trace map sends the H1-small collar remainder to an H^(1/2)-small sphere trace.
2. The outgoing spherical DtN has multipliers h_l'(R)/h_l(R)=O(l), hence is bounded H^(1/2)->H^(-1/2). Real positive h_l has no zero by the j,y Wronskian, so no interior-eigenvalue restriction enters.
3. Each remainder is actually outgoing exterior to the fixed sphere; its Neumann trace is therefore the DtN of its Dirichlet trace.
4. Green's formula has the displayed sign for the outward normal of the enclosed ball and normalization 1/(4pi).
5. Observation-direction derivatives of every fixed finite order produce smooth kernels with uniformly bounded Sobolev dual norms on compact S2. The displayed bound follows by duality, giving convergence in each C^m norm.
6. Subtracting the two derivatives, whose outgoing V is identical and whose base scattered fields vanish, gives o(|epsilon|) in every fixed C^m norm. Uniform constants over all m are not asserted.

Finding: checked; no critical error or gap.

## 17. Higher-order asymptotic note: fixed-argument radial asymptotics

1. The j_l integral gives its positive leading coefficient times 1+O(1/l), for fixed z, uniformly on [a,b].
2. The Hankel-square estimate gives |h_l(z)|=D_l z^(-l-1)(1+O(1/l)). The ratio |j_l(z)|/leading-Hankel tends uniformly to zero on 0<z<=b, so y_l cannot cross zero there for large l.
3. The small-z sign of y_l is negative. Thus h_l(z)=-i D_l z^(-l-1)(1+O(1/l)) with a controlled sign, not merely a magnitude estimate.
4. Taking the ratios at a,b gives tau_j=xi^(j+1)(1+O(1/j)) and e_j=xi^(j-1)(xi^2-1)(1+O(1/j)).

Finding: checked; no critical error or gap.

## 18. Higher-order asymptotic note: forcing phase and exact leading constant

1. The term conj(tau_j)j_j(a) in R_j is exponentially smaller than j_j(b) by O(xi^(2j+1)).
2. R_(j-2)=(-i)^(j-2)b^(j-2)/(2(2j-3)!!)(1+O(1/j)), and R_j/R_(j-2)=O(1/j^2).
3. Since (-i)^(j-2)=-(-i)^j and xi^2-1=-(1-xi^2), the two signs cancel in q_j.
4. b^(j-2) xi^(-j+1)=xi beta^j/b^2. Thus q_j=C(-i)^j beta^j/(2j-3)!!(1+O(1/j)) with C=xi/[2b^2(1-xi^2)]>0.

Finding: checked; no critical error or gap.

## 19. Higher-order asymptotic note: actual infinite S and Y

1. The exact tail-row bound for |S_j-q_j| divided by the nonzero leading |q_j| is bounded by a fixed exponential times a polynomial divided by (2j-5)!!.
2. This ratio is smaller than every geometric sequence, so the correction is negligible compared with 1/j.
3. Consequently S_j/q_j=1+o(1/j) and S_(j+2)/S_j=O(1/j^2), through either parity.
4. Y_j=S_j-S_(j+2) has exactly the displayed asymptotic (1). Multiplying the leading fixed-argument j_j(beta) by (2j+1)(2j-1) gives the equivalent formula (2).
5. These are coefficients of the actual unique infinite solution, not finite-probe values or a ray-growth conclusion.

Finding: checked; no critical error or gap.

## 20. Higher-order asymptotic note: exact radial residual and quadratic central load

1. At R the azimuth-zero boundary value is (1-t^2)conj(K_R), and the azimuth-two value is Psi^2 K_R. Differentiation of outgoing modes gives L_R and the outgoing DtN contribution to P_R.
2. The Wronskian j_l h_l'-j_l' h_l=i/R^2 gives j_l'-lambda_l j_l=-i/(R^2 h_l). Multiplication by (2l+1)i^l yields the stated g_R,l and P_R formula, including all plane modes.
3. Multiplying f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R by P_R+Psi^2L_R yields exactly the three terms in (4). In particular conj(Psi)Psi^2=(1-t^2)Psi.
4. The central m=1 coefficient divided by Psi is -(K_R P_R+(1-t^2)conj(K_R)L_R)/kappa_R; taking its imaginary part yields formula (5).
5. Interpolation contributes -kappa_R f_R Psi to f_R partial_r W_p, a real multiple of Psi after sector reduction, so it is absorbed by a real second-order displacement and does not change (5).
6. All factors are entire in t and expressed globally in Cartesian angular variables; this single central-sector identity does not assert full second-order solvability or noncancellation.

Finding: checked; no critical error or gap.
