# Complete independent hostile review: full kernel and second-order range

Date: 2026-09-09, Asia/Shanghai. A-only independent helper, Astra/ultra.
This is a mathematical audit, not a native verdict. No earlier PASS is a proof premise. All author inputs were copied byte-for-byte before this review; `INPUT_SNAPSHOTS.json` identifies their exact bytes.

## 1. Reviewed statements and scope conclusion

The root packet consists of `FULL_FIRST_ORDER_KERNEL.md` (SHA256 `4368aa556f7318432e641d9c0a1786fb2433928e50005ef58455418dbc33ccfd`), `SECOND_ORDER_RESEARCH.md` (`4c304b14ccce0aa16d7e3e1f5e79dd22b3c4265cd219802309e438e221f8f6ec`), and `BASIS_CONVENTION.md` (`61bc5834bc2bd7588e30c7d22bb91a1e34e69eb19c2538c938c899fd4f978603`).

The joint companion packet is `SECOND_ORDER_RANGE_AUDIT.md` (`a91253e626e5fb8b5ba34dfc1d0ab2ccd9bf376bbb3e4fa9349f8c8c6053fd65`) and `HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md` (`b97a5ee872421dd6eb11edc417993307f53ae0ad650017310b975a25ccb58d49`). Both complete files were read, not only their conclusions. The precise conditional dependency is the full m=0/2 commutator injectivity established by the complete first-order proof at `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`, together with its actual finite certificate and all-index analytic estimates. That proof, source program and certificate are copied into this directory. The same proof bytes were fully reviewed, and the frozen arithmetic replayed independently, in the immediately preceding `complex_first_order_hostile_review`; the mathematical arguments there, not its verdict label, close this dependency.

I found no substantive mathematical gap in the stated complete kernel classification, robustness result, shell compatibility analysis, isolated m=1 range criterion, necessary entire-function bound, or hostile-forcing example. No text repair is required in the reviewed snapshots. The notes below explicitly address the delicate steps and include alternative derivations where useful.

The exact full kernel is one-dimensional over R for the specified first two j_1 roots and the outgoing, smooth-up-to-the-inner-sphere class. The actual nonresonant m=1 quadratic defect is independent of this kernel freedom. Neither result proves that this actual defect violates the outgoing range criterion. The finite forcing probes remain exploration. The original coefficient-one fixed-plane-wave obstacle problem remains unresolved.

## 2. Ground-state inequality and strict transfer signs

The root intervals place a in (pi,3pi/2), b in (2pi,5pi/2). Since g'=r sin r, g=sin r-r cos r is strictly negative between these two consecutive zeros. Therefore w=-rj_1=-g/r is positive on (a,b) and solves `-w''+2w/r^2=w`.

For a complex compactly supported z, expand `w^2 |(z/w)'|^2`, take the real cross term, and integrate by parts. The result is exactly the displayed identity for the quadratic form with potential 2/r^2-1. The left side is continuous on H_0^1(a,b); density extends its nonnegativity there. It is not necessary to assert that the quotient expression on the right is pointwise finite for every arbitrary H_0^1 function.

For l>=2, adding `[l(l+1)-2]/r^2` gives strict positivity at least `[l(l+1)-2]/b^2` times the L2 norm. If D_l(a,s)=0 for s in (a,b], the function z=rD_l(a,r) on (a,s), extended by zero beyond s, is in H_0^1(a,b): the value, not its derivative, is zero at the gluing point. A derivative jump does not prevent H1 membership. Integrating its own radial ODE on (a,s) gives zero quadratic form; the zero extension adds no energy on (s,b). No claim that the extension solves the ODE across s is needed. This contradicts the positive form.

The Wronskian gives D_l'(a,a)=1/a^2>0, so the absence of another zero implies D_l(a,b)>0, with the stated sign `Im tau_l=D_l(a,b)/|h_l(a)|^2`. At l=1, tau_1 is real and nonzero.

The companion provides an independent sign check. The exact positive polynomial for |h_l|^2 has coefficients increasing with l, so |h_l(r)|>|h_1(r)| for every l>=2, r>0. A continuous outgoing phase satisfies `alpha_l'=1/(r^2|h_l|^2)>0`. From the explicit h_1 formula, the phase increment between a,b is exactly pi for l=1. It is strictly between zero and pi for l>=2, hence its sine is positive. For l=0, the increment is b-a=pi+atan b-atan a in (pi,3pi/2), yielding the negative sign. These arguments are compatible and apply to every degree.

## 3. Fourier projection, poles and Parseval

If rho is a globally real smooth function on S2, its azimuthal Fourier modes satisfy rho_{-p}=conjugate(rho_p). Each projected sum rho_p+rho_{-p} is globally real smooth: it is obtained by averaging the smooth rotation action, not by assigning an unrelated value in singular polar coordinates. Multiplication by Psi=s exp(i phi) sends this pair to W modes 1+p and 1-p. Projection commutes with the outgoing radial transfer because that transfer depends on l alone. This justifies preserving the real phase condition at both spheres after each paired projection.

For such a projected pair, `conjugate(W_a) W_b=|Psi|^2 rho_a rho_b` is real pointwise, including the poles. Parseval gives the stated sum of `Im tau_l |c_lm|^2`. The sum is absolutely convergent: the inner trace is smooth, hence in L2, and tau_l is bounded. In fact L2 alone would suffice for this particular summation.

For p>=2 there is no m=0 term and hence no l=0 negative contribution. All l>=2 terms vanish by positivity. For p=2 the only remaining candidate is l=1,m=-1, whose required m=3 phase partner has already vanished. Away from the poles the paired polar amplitudes are complex conjugates, so that remaining amplitude is zero; continuity handles the poles. For p>=3 no l=1 candidate occurs. For p=0 the only survivor is l=1,m=1, and the real phase condition makes its coefficient relative to Psi real. There is no unexplained completeness assumption: a smooth function with every azimuthal projection zero is zero, and the ordinary Fourier expansion recovers the trace.

Equivalently, the companion first removes the 0/2 pair and applies a single nonnegative Parseval sum to all remaining modes. This is a valid alternative that avoids summing infinitely many paired energy identities.

## 4. Why the certified H operator applies to arbitrary smooth traces

The exceptional p=1 pair is exactly m=0/2. Its m=0 basis P_l has squared norm 4pi/(2l+1). The m=2 basis exp(2i phi)(1-t^2)P_l'' has squared norm `4pi(l+2)!/[(2l+1)(l-2)!]`. These differ from normalized harmonics by powers of l, so C-infinity trace regularity implies rapid decrease of both unnormalized coefficient sequences X,Y. This assertion is stronger than mere L2 and is available from the actual hypothesis.

Consequently all B sums converge absolutely, and the parity tails S_j=sum_{l>=j}Y_l are bounded (indeed rapidly decreasing). The inner and outer real phase equations give `X=conjugate(BY)` and the exact homogeneous commutator, respectively. Row subtraction is legitimate for these absolutely convergent sums and gives HS=0. Thus the complete ell-infinity inverse is being used on an element of its actual domain, rather than on a formal sequence or on a weighted space not covered by the proof.

For completeness, the dependency proof's inversion uses finite 64-by-64 even/odd blocks with inverse norm <1000, analytic all-index tail row bound 30jH^*_{j-2}, both finite-to-tail interfaces, and the exact estimate `3900H^*_{128}<10^-200`. The perturbation product is <1/2, so H has a genuine bounded inverse on ell-infinity. Its denominator nonvanishing is covered for all indices. The homogeneous residual subtraction includes the degree-zero and degree-one rows because their missing-tail coefficients vanish. These were directly checked in the previous full proof review of the identical bytes; no finite nonsingularity-to-infinite-invertibility shortcut is used here.

It follows that S=0, Y=0, X=0. Outgoing uniqueness reconstructs the full field from its surviving inner trace. The two kernel normalizations agree: `c h_1(r)Psi/h_1(a)` with c real equals `t_0 i h_1(r)Psi` with real t_0, since h_1(a)=i y_1(a) and y_1(a) is nonzero real.

## 5. Taylor equation and the incident-path distinction

For expansions with epsilon^2 Z and epsilon^2 g (no factorials in their definitions), the second Taylor boundary coefficient is

`Z+f partial_r W+kappa Psi g+(f^2/2)j_1''(R)Psi`.

The radial Bessel equation at a root gives j_1''(R)=-2kappa/R, so this is exactly `Z+f partial_r W+kappa Psi(g-f^2/R)`. There is no angular Taylor term for a fixed-angle radial graph. The real unknown h=g-f^2/R absorbs this real phase contribution for solvability, but g must be reconstructed with that term restored.

An exactly linear incident path has no second incident coefficient, so Z is outgoing. The additive and interpolating paths have first total coefficients W_p and W_p-U_0, respectively. Their equal boundary traces yield the same first shape f. Their second forcing difference is `-kappa Psi f`, which is a real multiple of Psi and hence changes the real second displacement without changing the phase equations. This is explicitly retained; it is not a switch of the prescribed incident derivative.

## 6. Full-kernel robustness of the nonresonant central block

For the same incident derivative, the difference of two first-order solutions is outgoing and has real phase traces, so the kernel theorem applies. Write the homogeneous addition as `t i h_1 Psi`; its real speed is the constant `t y_1(R)/kappa_R` on each sphere. This agrees with the root's alternative c-normalization.

The particular additive W_p has modes 0,2, and f_p has modes -1,1. Expanding the quadratic product after adding the kernel gives the two cross terms

`t f_p i h_1' Psi` and `t [y_1/kappa] partial_r W_p`,

which have modes 0,2 only. The square term is `t^2[y_1/kappa] i h_1' Psi`, entirely degree l=1,m=1. Its imaginary coefficient is exactly t^2 y_1(R), so it automatically obeys the resonant transfer relation. The nonresonant imaginary m=1 coefficients for every l>=2 are unchanged.

For the interpolating path, subtracting U_0 contributes `-kappa Psi f`. Even if f has the constant kernel component, its m=1 coefficient is real. Thus all imaginary central coefficients are unchanged by this path correction, and the same nonresonant invariance holds. The discarded real Taylor term likewise contributes no imaginary phase forcing. No other azimuthal sector can repair a violation of the central range condition, because its projection sees only the real m=0 part of the second speed.

## 7. Complete shell resonance and Green compatibility

The same ground-state form excludes every l>=2 annular Dirichlet resonance. At l=1, the radial solution with zero left endpoint is one-dimensional by ODE uniqueness, so it is the span of j_1. For l=0 a resonance would require b-a an integer multiple of pi; the root brackets leave only pi, which contradicts tan a=a and tan b=b. Thus the complex shell kernel is precisely the three j_1(r)theta_j modes. This uses the first two consecutive roots and is not a theorem for arbitrary pairs of j_1 roots.

Green's identity against those real modes gives the C3 compatibility vector with weights b^2 kappa_b and a^2 kappa_a and the correct inward sign at the inner sphere. Conversely, smooth lifting and the compact-resolvent self-adjoint Dirichlet operator solve the bounded-annulus problem exactly under those orthogonality conditions; smooth boundary regularity gives a smooth shell solution. This does not guarantee an outgoing extension through the outer sphere.

For Q in modes -1,1,3 and real h in modes 0,2,-2, the theta_z component vanishes. The real moment image in C2 is exactly `Im v_x-Re v_y=0`. Its dimension and surjectivity follow from the positive definite Gram matrix of theta_x^2, theta_x theta_y, theta_y^2. The remaining single real equation is the imaginary projection against conjugate(Psi). Using W=-kappa Psi f in the conserved imaginary current gives precisely that equation. Hence the resonant scalar condition is automatic for the actual first-order field; it does not close the outgoing range problem.

## 8. Exact isolated m=1 range, including poles

In the positive basis `exp(i phi)T_l=Psi P_l'`, the norm is `N_l=4pi l(l+1)/(2l+1)`. The two imaginary boundary conditions are `Im c_l=-q_a,l` and `Im(tau_l c_l)=-q_b,l`. For l>=2 they uniquely give

`c_l=C_l-i q_a,l`, `C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l)`.

For l=1 the relation is q_b,1=tau_1 q_a,1 and Re c_1 is free. The root Wronskian identity `1/y_1(R)=-R^2 kappa_R` makes this exactly the single Green compatibility already identified.

Under the stated smooth divisibility Q_R=Psi F_R(t), necessity of rapid decrease of C follows from smooth inner-sphere data and the polynomial norm factor. Conversely, rapid decrease gives a smooth inner trace. Its unique outgoing Dirichlet solution has precisely the displayed radial Hankel coefficients. On each [a,L] the Hankel ratios and any fixed number of radial derivatives have polynomial-in-l bounds; repeated angular derivatives are also polynomially controlled. Thus the series is smooth up to r=a. Dividing the central trace by Psi produces a rapidly convergent sum of P_l'(t), with all fixed t derivatives uniformly convergent on [-1,1]. Hence it is a genuinely smooth axisymmetric real function at the poles, not only on the punctured sphere. Taking its negative divided by kappa gives h_R in the Taylor equation. This establishes necessity and sufficiency for this isolated block only.

## 9. Actual forcing, basis signs and weighted current

Direct multiplication of `f=-(Psi K+conjugate(Psi)K^#)/kappa` with `partial_r W_p=A+Psi^2 L` gives all three displayed amplitudes. The central amplitude is `-Psi[K A+(1-t^2)K^# L]/kappa`. The original supergeometric first-order coefficients make K,A,L and their reflected entire functions entire in t. In particular the central quotient is smoothly divisible at the poles and entire in the complex t variable.

Testing Q against Psi P_l' yields `q_R,l=-F_l(R)/(kappa_R N_l)` for the stated weighted current moment F_l. Applying the divergence theorem to P_l'(t)J gives the bulk term involving `P_l''(t)(d-t e_r)/r`. Only l=1 has constant weight and zero derivative. This is a valid identity, not a proof that the higher moments fail the transfer condition or even that any selected bulk integral is nonzero.

The root probe uses the negative Condon–Shortley basis P_l^1=-sP_l', whereas the range theorem uses the positive basis. Both the forcing coefficient and forced inner coefficient change sign. The formula for C_l retains its form when all coefficients are converted consistently. Norms and growth diagnostics are unchanged. `BASIS_CONVENTION.md` makes this explicit; no sign repair or alteration of raw program outputs is needed.

## 10. Entire defect bound and hostile analytic forcing

For an entire quotient F(t), polynomial approximation on [-1,1] is supergeometric. Orthogonality of P_l' with weight 1-t^2 against polynomials of degree <l-1 bounds the coefficient by that approximation error times a polynomial in l. One can derive this orthogonality by integrating by parts into ordinary Legendre orthogonality; the endpoint term vanishes. This proves that the exact n_l define an entire N(t), including the reflected-conjugate operation implicit in imaginary coefficients.

If a smooth outgoing central solution exists, n_l=(Im tau_l)C_l. The all-order Hankel bounds yield `|Im tau_l|<=C(ab)^l/(D_l E_l)`. Since D_l>=l! and E_l>=(l+1)!, and the Legendre coefficient sum is at most 3^l, one obtains

`|N(t)|<=C sum [3ab(1+|t|)]^l/(l!)^2<=C exp(2 sqrt(3ab(1+|t|)))`.

The last inequality follows coefficientwise from `(2l)!/(l!)^2<=4^l`. Rapid decrease of C provides the bounded l|C_l| factor used for P_l'. Thus the necessary growth condition has order at most one half and finite type. It is only a necessary test, not an equivalent characterization of rapid decrease.

The hostile forcing `Q_a=0`, `Q_b=i Psi sum_{l>=2}P_l'/l!` is globally real analytic and smoothly divisible at both poles. It has no l=1 projection; all shell conditions are therefore satisfiable and every finite central system can be solved. But its forced C_l has magnitude at least `(l+1)!/[C(ab)^l]`, which tends to infinity. This rigorously refutes the broad implication from analytic forcing plus shell compatibility to smooth outgoing phase solvability. It is a different forcing from the actual plane-generated quadratic product and cannot settle that actual product.

## 11. Auxiliary realization of the free direction

The identity

`j_1+C(delta)h_1=e^{i delta}[cos(delta)j_1-sin(delta)y_1]`,

with C(delta)=(e^{2i delta}-1)/2, is exact. Simple radial roots persist by the real implicit function theorem near a,b. The outgoing singularity remains at the origin inside both positive-radius balls; the individual exteriors remain connected. Differentiation gives the displayed free field i h_1 Psi and speeds y_1/kappa. This is a legitimate auxiliary equal-data family for the fixed complex dipole Herglotz incident field. It is not a family for the coefficient-one plane incident field and does not change the original-goal status.

## 12. Program and source checks actually performed

The exact rational `exact_angular_checks.py` was read in full, copied, and run in this review directory with the existing Python 3.12.14 executable. It exited zero. Its output is byte-identical to the author JSON. It checks degrees 3 through 64 for the triangular identity, degrees 1 through 64 for the derivative-Legendre norm, and exact Gram leading minors 3,3,8. The all-degree norm follows by integrating the Legendre equation, and the all-degree triangular identity follows from the displayed differentiated recurrence; the finite run is only a transcription check.

The primary DLMF pages 10.50.1 and 14.7 were actually opened during this review. They confirm the Wronskian orientation and Condon–Shortley derivative formula. The exact positive Hankel-square identity and recurrence were directly read from primary DLMF in the immediately preceding complete first-order review, and their algebraic estimates are reproduced and independently checked here. Precise source links and runtime details are in `SOURCE_AND_REPLAY.md`.

No actual-forcing numerical probe was rerun or promoted. The unchanged first-order ball certificate was not redundantly rerun in this second-order audit; its immediately preceding independent replay and exact byte binding are documented in the prior audit, and the complete dependency inputs are included here. No native request, formalization, publication, B action, installation, or recursive worker was initiated.

## 13. Exact unresolved arrow and publication boundary

What remains unproved is that the actual infinite sequence `C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l)` fails rapid decrease, or that its exact entire defect N grows faster than the necessary order-one-half finite-type bound. Products, reflected conjugates, complete radial derivatives, and transfer between radii can cancel, so neither the first-order tail asymptotic in isolation nor arbitrarily large finitely many coefficients settles it.

The coupled m=-1/3 outgoing system has a different commutator and is not certified by the m=0/2 inverse. Second-order central range solvability alone would not solve that block, ensure nonlinear continuation, or reach coefficient-one plane incidence. Conversely, a rigorously established central obstruction would apply to all smooth first-order solutions for the same linear incident direction by the complete kernel theorem. The present packet proves this implication, not its obstruction premise. There is no original unique-obstacle theorem or exact original admissible counterexample in these results.
