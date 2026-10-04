# Same-role hostile test of the constructive outgoing inverse

Attack-prior, C109, AUTHOR_RESEARCH. This extends the same bounded author task at the user's request. It is not a new branch or nonauthor acceptance.

## Exact read object and dependencies

H-forward BACKWARD_VOLTERRA_INVERSE_007.md was read FULL at SHA256 691d52abda7b3ef2dba45ae8bf755ce36785a4bba85cae7788474af58528b705. Its used upstream files were also read FULL: GEOMETRY_CONSTANTS_002.md (f11bbf53b94f3aa708f77895f758065cd3395c8f01c9cdc42c02b3bab5c81472), GAUGED_DTN_DERIVATION_004.md (52c76da86e1f6bedb9e15aade2211e52186a8fd1b00392cf5b777a104e3cb16c), TRACE_LIFT_CONSTANTS_005.md (e523a6e8994e2001f9988e8868dfc1461b3d12d876b9b82cd521c0d36d093fd7), together with the already bound complete lead Draft002. Later edits do not inherit this test.

## 1. The analytic outer conormal remainder is derived, not assumed

At the outer level s=0 use a=0, tau=H and ell=b in the same lens theorem. The real exterior of B is a separately defined ordinary outgoing problem; F_phys,B is therefore an additional ordinary physical constant. It does not follow merely from F_phys,A. All real levels [0,b] lie outside B by the declared outward foliation.

Differentiation of the negative DD reference Green function gives G_s(0,t)=-L_0(t). Including BOTH endpoint lifts yields

    (B_gauged(0)+A0)f
      =-2A0/(exp(2A0 b)-1) f
       +A0/sinh(A0 b) h_b
       +integral_0^b L_0(t)W(t)y(t)dt.

The signs in 004 D5 and 007 V2 are correct. The first diagonal is at most 1/b. For epsilon=b-H>0, the second weighted diagonal is at most

    2 c_b exp(-b/2) (l+1)exp(-epsilon l)
      <=2 c_b exp(-b/2)exp(epsilon)/(e epsilon).

For the integral, theta(t)>=H-t because b>H, so the kernel from theta(t) to H has norm at most c_b. The exact lens estimate then gives c_b b M_+ C_lens,B. These reproduce all three terms of c_B. Thus the same-width order-zero C_B bound used for the initial derivative is proved from the far geometry and the ordinary real B-forward bound. No complex-rotated inverse or normalized inverse has been substituted for that input.

The constants in 005 also check directly. Its local trace estimate follows by integrating on a length min(ell,1/(l+1)) interval; its cutoff lifting has energy at most (9/4+2/ell0^2)||g||_H^(1/2)^2. Undoing the gauge uses exactly the reverse real metric bound. Solving the zero-inner-trace correction costs 1+K_B L_B. This is an actual real H1 lifting/resolvent bound with every enclosing-sphere outgoing mode retained.

## 2. Variation of constants and exact scale

Put v(x)=y(-x), so the desired width is H-x, never below sigma. The initial derivative is v_x(0)=A0 f-C_B f. The expression

    exp(A0 x)f - A0^-1 sinh(A0 x)C_B f
       -integral_0^x A0^-1 sinh(A0(x-t))W(-t)v(t)dt

has these two initial values and solves v_xx-A0^2 v=-W(-x)v. Neither multiplier has been commuted through a diagonal operator. In particular the negative sign of both correction terms is correct.

After comparing the input width H-t and output width H-x, the kernel's l-th diagonal is

    exp(d/2)(1-exp(-(2l+1)d))/(2l+1), d=x-t.

It is at most exp(d/2) and at most d exp(d/2), INCLUDING l=0. Therefore it is bounded on the complete sequence space and tends to zero in norm on the diagonal d=0. The apparently unstable backward exponential exp(A0x) becomes exactly exp(x/2) under this weight change. This is where the exact critical width is spent; a fixed unchanging width would not justify the construction.

## 3. Infinite-dimensional existence and regularity

The conjugation J_x=(N+1)^p exp((H-x)N) puts the equation on fixed l2. The full analytic coefficient sum proves norm continuity and boundedness of J_t W(-t)J_t^-1. The kernel above is uniformly bounded and strongly continuous. Inhomogeneous continuity follows from the same explicit diagonal and the bounded map C_B on A_H^p.

Multiplying the norm inequality by exp(-x/2) leaves the constant Volterra majorant M_-. Iterating n times gives M_-^n x^n/n!, so the Picard series converges on the whole finite interval without a small-norm condition. It gives precisely

    ||v(x)||_A_(H-x)^p
       <=(1+c_B)exp(x(1/2+M_-))||f||_A_H^p.

This does not assume an inner analytic continuation already exists. Modewise differentiation is legitimate in two weaker polynomial orders. Positive sigma then converts those losses to uniformly convergent ordinary smooth expansions on the real sphere, including the two regular poles. The resulting shell field solves the actual gauged PDE. No finite angular truncation or freely chosen Riccati branch is used.

## 4. Gluing and normalization

At s=0 the constructed inner shell has gauged traces f and -A0 f+C_B f=B_gauged(0)f. Undoing the gauge gives the same physical trace and material-outward normal as the actual exterior-B field, with factor (r sqrt(J))^-1 r^-1/2 M^-1/2 and subtraction of (1/2+M_s/(2M))y. With area r^2 M sqrt(J)dOmega, the two interface fluxes cancel. The joined field is a weak, hence regular, Helmholtz field throughout the exterior of A and retains actual outgoingness outside B. The old B-field was not evaluated inside B's solid; the shell part was independently constructed.

For z in A_sigma^p set f=Q^N z. The identity ||f||_A_H^p=||z||_A_sigma^p is exact. The resulting g=v(D) satisfies K g=z and the stated bound

    ||K^-1|| <=(1+c_B)exp(D(1/2+M_-)).

Injectivity follows from whole exterior-B uniqueness followed by continuation in the connected exterior of A, so this right inverse is the two-sided pure transfer inverse. The direct operator's boundedness uses the already derived A-forward lens estimate. The inverse estimate itself exposes the separate B-forward cost; it does not assert that either cost is uniformly bounded on an unspecified family.

## Conclusion of this author test and precise limits

No false step was found in 007's Volterra construction or constants, under its complete declared far-domain hypotheses and the separate real F_phys,A/F_phys,B data. This is author reconstruction only. Relative to the complete C037 prior, the prospective difference is replacing certified complex-rotated exterior inversion by these real physical constants plus explicit meridian/far-level geometry, and giving this constructive inverse majorant and the one-order remainder. No inclusion between the respective geometric classes, exhaustive novelty claim, or new original-p state follows.

The first application arrow remains unchanged: certify the longer complex annulus and ALL farther real levels at the specified C105 S0 and its unchanged sigma,delta parameters, now including the required real B-forward constant. After that arrow, this pure outgoing inverse still gives no lower bound for the source-dependent reflected real difference, its finite kernel/core or the actual nonlinear source cost. The old positive auxiliary state remains inside old SECTION.

Reproduction is the displayed exact diagonal calculation, factorial Volterra series, two physical interface traces and Q^N isometry. No executable mathematics, floats or verifier service was used.
