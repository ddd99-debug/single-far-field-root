# Testing the explicit complex inverse on the actual legal source equation

AUTHOR_RESEARCH. This is the requested downstream test of the lead/H-forward inverse-transfer proposal. Its forward hypotheses are not relabeled as a real shape inverse. No new zero-control region is obtained.

## 1. Backward Volterra bound: the actual branch matters

At X_1 let the actual gauged exterior DtN be B_0 and put C_B=B_0+A, A=N+1/2. Assume the independently proved farther-level estimate gives C_B:A_H^p -> A_H^p bounded, p=1/4, for the actual outgoing X_1 exterior. This bound uses its own ordinary physical forward inverse, in addition to the one for X_Q used for forward transfer. These are allowed physical data, not a normalized inverse hypothesis.

Set x=-s, 0<=x<=D=log(1/Q), v(x)=y(-x), and g=y(0). On smooth data the actual equation gives

    v(x)=exp(xA)g-A^-1 sinh(xA)C_B g
         -integral_0^x A^-1 sinh((x-t)A) W_Phi(-t)v(t)dt.    (V1)

Indeed v'(0)=-B_0g=Ag-C_Bg and v''-A²v=-Wv. The width is H-x, exactly; the radial normalization cancels exp(xN). The diagonal kernel satisfies

    sup_l exp(-tau l)sinh((l+1/2)tau)/(l+1/2)
       =sup_l exp(tau/2)(1-exp(-(2l+1)tau))/(2l+1)
       <=exp(tau/2), tau>=0.

If M bounds the actual multiplier W_Phi(-t) on every A_(H-t)^p, Picard's iterated integrals have their factorial bounds. Hence (V1) defines a unique continuous width-varying solution and

    ||v(x)||_(A_(H-x)^p)
       <=exp[x(1/2+M)](1+||C_B||)||g||_(A_H^p).            (V2)

This is not arbitrary backward Cauchy data: g and -B_0g are linked by the actual outgoing exterior solver. Positive sigma=H-D and the differential equation give the required smooth shell interpretation. Gluing at X_1 matches both Cauchy data to that actual exterior; uniqueness identifies the whole solution with the physical inner Dirichlet solution for its recovered datum. With g=Q^N h, (V2) yields

    ||K^-1||_(A_sigma^p) <=exp[D(1/2+M)](1+||C_B||).        (V3)

The same argument applies to the reflected slot. This checks the proposed source of an explicit complex transfer inverse bound, conditional on the actual C_B estimate and all lens geometry. It does not require the old small shape inverse, a physical shell Dirichlet inverse, or a simple shell spectrum.

## 2. Transform the complete two-wall source equation, preserving reality

Use the phase-normalized physical equation at S0

    -E(a h)+b k+M(exp(-i chi)f)=0, h,k real.                (V4)

Apply the actual E^-1 in its precise order:

    E^-1=M_Q^-1/2 Q^-1/2 K^-1 Q^-N M_1^1/2.

Then

    -a h+E^-1(b k)+E^-1 M(exp(-i chi)f)=0.                (V5)

Where the actual inner chart a_R=Ra has a complete nonzero complex margin, put n=a_I/a_R and J_a=S-nR. S0 has this inner reciprocal by the same old normal convergence to gamma used for its chart; it is not supplied globally by (V3). The actual new scalar equation is

    J_a E^-1(b k)=-J_a E^-1 M(exp(-i chi)f),               (V6)

and the real inner velocity is recovered by R of (V5), divided by a_R. Multiplying by a complex inverse does not permit complex h or k. All low/constant/center conditions are still those of the same full physical equation.

For the normalized outer real velocity x=Q^-N k in A_sigma^p, the exact reflected left side in (V6) is

    1/(2iv sqrt(Q)) [
      M_((1+n conjugate(zeta))M_Q^-1/2) (K^+)^-1
                    C_Q(M_1^1/2 b)
      -M_((1+n zeta)M_Q^-1/2) (K^-)^-1
                    C_Q(M_1^1/2 b#)]x.                    (V7)

There is no commutation of actual multipliers through K^-1 or Q^N. If K^-1=Q^-1/2 I+compact, its scalar principal bracket is

    (1/Q) M_Q(mu_sigma)^-1/2 M_1(mu_H)^1/2
            [b_I(mu_H)-n(mu_sigma)b_R(mu_H)].              (V8)

The exact identity

    b_I(mu_H)-n(mu_sigma)b_R(mu_H)
       =-[b_R(mu_H)/a_R(mu_sigma)]
                [a_I(mu_sigma)-m(mu_H)a_R(mu_sigma)]       (V9)

shows the outcome of the test. On the legal two reciprocal charts the multiplier in square brackets before the old bracket is nonzero. Thus this transformation preserves the zeros of the actual two-width phase symbol. It has not furnished a separation estimate, changed the real compatibility count, or removed any finite kernel. Finite high-row shifts multiply symbols by nonzero powers of the circle parameter and do not alter this zero test; no claim about a new exact shifted inverse is made.

## 3. Exact actual source under the inverse

For the legal first source

    f=t_dot(p-q_z)+epsilon(q_z,u u_dot+i q_z chi_dot+z_dot Dq_z),

the source in (V5) is exactly

    E^-1 M f=E^-1 f_B-f_A.                                (V10)

The forward inverse gives an upper bound, with all gauge norms retained,

    ||E^-1 M f||_(A_sigma^p)
       <=Q^-1/2 ||M_Q^-1/2|| ||K^-1||
                         ||M_1^1/2|| ||f_B||_(A_H^p)
          +||f_A||_(A_sigma^p).                           (V11)

At a full zero E^-1 g_B=g_A. Therefore

    E^-1 M(p-q_z)=(E^-1 p_B-p_A)/epsilon
                =-(E^-1 q_z,B-q_z,A)/t                  (V12)

on the respective nonzero-denominator domains. These are identities for the same actual source; they do not make it vanish or yield a useful source/core ratio. Use (V10), not the divided forms, for ordinary upper bounds. The source-center term has the same translation identity as before and supplies a geometry coordinate, not a new compatibility column.

The unchanged C105 S0 has epsilon,t>0 and an old full source-compatible tangent. Equations (V4)–(V12) are equivalent equations for that tangent. The sharper separately geometric complex inverse constant changes one forward factor in an upper estimate, but (V9) leaves the source-dependent real difference intact. It gives no lower bound or source-relative solution cost for that difference, the generalized finite core in file002, or the genuine quadratic residual in file003. No new actual nonlinear step follows from this test.

## Reproduction and first gap

Check (V1) by differentiating twice and checking both initial traces; use the displayed exact scalar bound and the factorial Picard series for (V2). Check (V7) by coefficient reflection of (V5), and (V9) by substituting n=a_I/a_R and m=b_I/b_R at their distinct widths. Finally insert the ACTUAL source in (V10). There is no numerical solve or arbitrary complex source.

Under the completed lens/DtN premise, the first open arrow remains a source-controlled solution of the complete real ordered phase equation and its nonlinear loads on an enlarged legal region. This file proves an equivalence and explains a failed shortcut; it is not a generic range criterion presented as success.
