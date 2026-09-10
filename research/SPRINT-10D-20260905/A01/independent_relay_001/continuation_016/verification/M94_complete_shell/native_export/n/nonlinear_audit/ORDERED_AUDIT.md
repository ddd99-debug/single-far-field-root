# Independent nonlinear and second-order audit

Run: `20260910T114756Z_14f6466eda6f`.
RH_MODE=AUDIT_RH. Requested mathematical model/effort: gpt-6-astra / ultra; effective backend identity UNVERIFIED.
Visibility: complete user-supplied packet and fresh reasoning only. No private lane history was consulted. No package, environment, branch, control file, or author artifact was changed.

This is an ordered sub-audit. The linear Theorem 6 is a conditional dependency whose independent audit and exact certificate reproduction are assigned separately. The statements below do not supply a new acceptance of that dependency. No numerical diagnostic was rerun in this sub-audit, and its stated precision agreement is not represented as independently reproduced.

## Assumptions and normalization

The first two positive zeros a,b of j1, with A_r=j1'(r) nonzero, define the fixed smooth shell. h_l=j_l+i y_l is outgoing. R_l=rho P_l' has no Condon sign. The separate probe uses P_l^1=-R_l. The all-mode nonlinear expansion has epsilon^2 Z/2 and epsilon^2 K/2; the probe has epsilon^2 V and epsilon^2 K_probe. Thus Z=2V and K=2K_probe for the same family. Both require sufficiently smooth parameter dependence to differentiate boundary traces. The affine illumination gives an outgoing second derivative; Proposition 10 explicitly changes that illumination and its second derivative.

## Ordered audit of all_mode/NONLINEAR.md

### Proposition 7

Taylor's formula gives Z+2H partial_r W+H^2 j1''q=-AqK. Substituting partial_r W=partial_r F-Aq yields (N) with L=K-2H. The radial ODE gives j1''=-2A/r on each root sphere.

For H=h exp(-i phi)+conjugate(h)exp(i phi), the coefficients of 2H partial_r F in modes -1,1,3 are 2hU, 2(conjugate(h)U+hV), 2conjugate(h)V. Reality after division by q requires B3=conjugate(B_minus1) and Im B1=0. The real j1''H^2q term cancels from those phase equations. This gives exactly (N13), and h=-u/(A rho), conjugate(h)=-v/(A rho) gives exactly (N1), with its factor two and sign.

At a wall u,v have factors rho^2, h has factor rho, and V has factor rho^2. Hence B3 has factor rho^3. (N13) forces the same extra vanishing of B_minus1. The quotients of these two modes by q are smooth multiples of rho^2 exp(plus/minus 2i phi). The mode-one quotient is smooth and real by (N1). This verifies the asserted sufficiency for smooth real L in the stated three-mode ansatz, including the poles.

Finding: no local critical error or gap.

### Lemma 8

For real r, Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l. Direct inversion gives the displayed (RS) with D_l=y_l(a)j_l(b)-y_l(b)j_l(a). The Wronskian at j1=0 gives -A_r y1(r)=1/r^2, hence (COMP1) and the stated real part of a1; its imaginary part remains free.

The ground-state identity for z=r j1 on (a,b), followed by the strict increase [l(l+1)-2]/b^2 of the quadratic form, excludes D_l=0 for every l>=2. This uses only the no-interior-zero property of the consecutive roots and H1_0 density.

For F=-AqH, Im(conjugate(F)partial_r F)=-A Im(conjugate(q)H partial_r F). Its azimuthal average equals A rho g_r/2. The shell flux identity and integral rho R_l=0 for l!=1 give (COMP1), with the inner-boundary orientation as printed.

For sufficiently large l, the stated j bounds and y/h comparability imply |D_l|>=(1/4)|h_l(a)j_l(b)|. Therefore |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l|g_(b,l)|. Smooth scalar data have rapid R_l coefficients because their harmonic normalization differs only polynomially from an orthonormal basis. Since r_l,s_l are real, |(r_l+i s_l)h_l(a)|^2=(r_l^2+s_l^2)|h_l(a)|^2. Thus there can be no cancellation between the two parts, and the outgoing trace is rapid exactly when (QTAIL) holds. The usual outgoing reconstruction is the one already established in the linear proof.

Finding: no local critical error or gap, conditional on the stated smooth first derivative and its reconstruction.

### Lemma 8a

Differentiating the Legendre generating function and subtracting its l=1 term gives g_b=sum_(l>=2)s^l R_l and g_a=0. The singularity in t is outside [-1,1], so the data times exp(i phi) are real analytic on the sphere. Both degree-one coefficients vanish. Formula (RS) gives a_l=-s^l conjugate(h_l(a))/D_l, hence the exact real trace a_l h_l(a)=-s^l|h_l(a)|^2/D_l. The determinant upper bound and Hankel lower bound yield the displayed product of two double factorials divided by a fixed exponential. It grows faster than every polynomial, so even a distributional angular trace is impossible. These data are explicitly auxiliary and are not identified with the actual source.

Finding: no local critical error or gap.

### Actual nonlinear countertest

The text consistently labels the finite Decimal tables diagnostic, does not infer failure of (QTAIL), and does not claim a nonlinear no-go theorem. The numerical output files and precision agreement were not independently rerun by this sub-audit; none is used in the exact implications above or below.

Finding: no mathematical inference from finite diagnostics to an infinite claim was made.

### Proposition 9

At j1=0, i tau h1 q=-tau y1 q=-Aq H_rad with H_rad=tau y1/A. The cross products of the radial height (mode 0) and forced fields (modes 0,2), or forced heights (modes -1,1) and radial field (mode 1), have modes 0 or 2. They cannot contribute to the scalar mode 1 source. The pure radial contribution is -2 Im[(tau y1/A)i tau h1']rho=-2tau^2 y1 rho, since j1'=A. The quadratic radial Hessian term divided by q is real. Thus only degree one changes, as claimed; other homogeneous sectors are not classified.

Finding: no local critical error or gap.

### Proposition 10

The linear forcing estimate C R^l/(2l-3)!! implies a bound C K^l/l! after absorbing a polynomial in K. The explicit off-diagonal E_l bounds are smaller than such a factorial bound. The bounded solution's own recurrence therefore yields |x_l|<=C K^l/l!. The parity tail in formula (C) preserves this bound, as do a fixed number of polynomial factors and radial derivatives. The outer trace multiplies by a bounded, eventually geometrically decreasing q_l.

The bound |P_l(z)|<=[2(1+|z|)]^l, its fixed-order Cauchy derivative bounds, and factorial trace coefficients give entire functions of t with finite exponential type for u,v,U,V and v/(1-t^2). The wall identity u=(1-t^2)conjugate(psi) on the real interval extends analytically when conjugation means conjugating Taylor coefficients. This justifies cancellation of rho^2 in g_r/rho; no pole has been left in that analytic source.

For an entire antiderivative B of g_r/rho, a Cauchy circle of radius l/max(T,1) gives |B^(l)|<=C K^l on [-1,1]. Rodrigues integration by parts yields |b_l|<=C(2l+1)K^l/(2^l l!). Termwise differentiation of the factorially convergent Legendre expansion gives g_(r,l)=b_l. Thus the asserted factorial source estimate follows.

The determinant lower bound and j_l(b) lower bound give |s_l|<=C K1^l, since (2l+1)!!/l!<=(2l+1)2^l. The regular j_l expansion then converges with all derivatives on bounded spatial sets. The factor r^l R_l exp(i phi) is a homogeneous harmonic polynomial, and j_l(r)/r^l is an entire power series in r^2, proving removability at the origin. Therefore J is an entire Helmholtz field. The outgoing part in (ZR) is smooth because r_l h_l(a) is rapid. Its imaginary boundary coefficients are exactly r_l y_l+s_l j_l, so it solves precisely the scalar equation.

The added incident term epsilon^2(1-epsilon)J/2 has zero endpoint values and zero first derivative at zero, and second derivative J at zero. Thus the claimed repair changes the auxiliary path as stated. It does not address the coupled modes or nonlinear integration.

Finding: no local critical error or gap, conditional on the linear recurrence and its exact bounds.

### Remaining coupled block: L13 and M13

Differentiate (1-t^2)P_l''=-l(l-1)P_l+2 sum(2j+1)P_j. Differentiating tP_l'=lP_l+sum(2j+1)P_j gives tP_l''=(l-1)P_l'+sum(2j+1)P_j'. Combining yields (1-t^2)P_l'''=-(l-1)(l-2)P_l'+4 sum(2j+1)P_j'. Multiplication by rho is exactly (L13); P0'=0 removes degree zero. Substitution into (N13) gives the printed (M13), including its conjugation and coefficient four. The J repair lies solely in mode 1 and does not change this block at second order.

Finding: no local critical error or gap. Solvability of this block is explicitly not claimed.

## Ordered audit of second_order_shell_probe/PROOF.md

### Section 1

With the epsilon^2 convention, the second boundary coefficient is V+H partial_r W+K_probe partial_r U0+(H^2/2)partial_r^2 U0. Substitution of partial_r^2 U0=-2q_i s exp(i phi)/r_i gives the printed G_i. Averaging the imaginary part after multiplication by exp(-i phi) gives Im V1=-Im G1. The norm N_l=2l(l+1)/(2l+1) of P_l^1=-sP_l' gives the real matrix y_l Re v_l+j_l Im v_l=b_(i,l). All signs and factors agree with the all-mode conventions after Z=2V and R_l=-P_l^1.

Finding: no local critical error or gap.

### Section 2

The Wronskian and ground-state proof give exactly the same resonance compatibility and D_l nonvanishing as in Lemma 8, with the probe's signs retained. No rounded determinant at l=1 is inverted.

Finding: no local critical error or gap.

### Section 3

The current Im(conjugate(W)grad W) is divergence free for real Helmholtz coefficients. Substituting W=-q_i s exp(i phi)H_i gives Im(conjugate(W)W_r)=-q_i s Im(exp(-i phi)G_i). Since b_(i,1)=(3/4) integral s Im G_(i,1), the flux equals -8pi q_i b_(i,1)/3. With the inward radial normal at alpha, this yields the exact printed compatibility for every actual smooth first derivative. Outgoing radiation is not used in this shell identity.

Finding: no local critical error or gap.

### Section 4

H_-= -s conjugate(E)/q_i gives a smooth real height when E has the stated convergence. The central H W_r coefficient is -s[q_i^-1][s^2 conjugate(E)E_rad+E W_r0]. The H^2 term contributes a real central coefficient, so F and its negative-sign P_l^1 projection are correct. For delta=W0-s^2 conjugate(E), the current is C_i=q_i integral s^2 F_i+integral Im(conjugate(delta_i)W_r0)=-(4/3)q_i b_(i,1)+D_i. A finite modal approximation plus the full plane wave still solves Helmholtz on the fixed shell; its mode-one standing-wave part has zero current. The shell identity therefore gives the printed defect formula with factor 3/4 and the correct orientation.

Finding: no local critical error or gap.

### Section 5

Direct inversion and multiplication by h_a yield Re(v_l h_l(a))=-|h_l(a)|^2[b_beta-R_l b_alpha]/D_l. Smoothness implies the stated rapidity because the associated-Legendre norms differ only polynomially from orthonormal harmonic norms. The conditional lower bound is exactly the triangle inequality. Weighted Cauchy-Schwarz gives epsilon_(i,l)<=e_i sqrt[2(2l+1)/(3l(l+1))]. Subtracting the two quadratic products in F gives the uniform error bound [a_E(M_R+M_0)+(M_E+a_E)(a_R+a_0)]/|q_i|. This requires actual uniform errors, including normal derivatives; the proof does not substitute a boundary residual for them.

Finding: no local critical error or gap. Neither those infinite errors nor a nonsmoothness conclusion is claimed established.

### Section 6

The identity (1-t^2)P_l'=l(l+1)(P_(l-1)-P_(l+1))/(2l+1), the parity-restricted monomial moments, the uniformly absolutely convergent exponential-moment series, its integration-by-parts recurrence, and the h_l' recurrences are correct. They support a finite diagnostic implementation, not an interval certificate. The quoted 640-digit numerical comparison was not rerun here.

Finding: no local critical error or gap in the exact formulas.

### Section 7 and scope

The text distinguishes finite first-order matching, small trace residuals, precision agreement, and missing infinite normal-derivative/tail control. It does not promote the large coefficients to a no-go result or exclude other first derivatives. The original fixed-plane-wave full-class target remains unresolved.

## Sub-audit conclusion

No local critical error or reasoning gap was found in the assigned exact nonlinear and conditional second-order arguments. This conclusion is conditional on the separately audited all-degree linear Theorem 6 and its exact certificate. It does not independently reproduce the Decimal diagnostics, certify the nonlinear coupled block, establish the actual QTAIL condition, integrate zero walls, or resolve the original obstacle problem.
