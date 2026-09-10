# A nonzero candidate amplitude from the actual forced source

INDEPENDENT AUTHOR RESULT, NOT FRESH VERIFIED. This statement concerns the
actual V,T of the fixed M02 forcing, using the complete actual-source lemmas
bound with this packet. It does not assert that the function below is already
the effective amplitude of the complete signed source.

Let a<b be the first two positive zeros of j_1, A_r=j_1'(r), alpha=a/b,
c=alpha^2, beta=b^2/a and C_r=b a^2/[2r^3(1-c)]. Thus A_a<0<A_b.
Use the unique bounded forced M02 sequence x, not a free head perturbation,
and its actual rotated radial coefficients U_l,V_l,D_l,T_l. Put

 S_l(w)=i^(-l)P_l(iw), L_l=(2l-1)!!/l!,
 F_(V_r)=sum_l V_l(r)S_l, F_(T_r)=sum_l T_l(r)S_l.

Define exactly the function proposed in the root exploration:

 H(w)=-2 F_(V_b)''(-w)/A_b
       -2 C_b b F_(T_b)(-w)/A_b
       +2 C_a beta alpha^3 F_(T_a)(-alpha w)/A_a.       (1)

This definition retains all modes and both radii. Let h_n=[w^n]H and

 Lambda=2[b/A_b-b^4/(a^3 A_a)]>0,
 D=4 Lambda/[b(1-c)]
   =8/(1-c)[1/A_b-alpha^(-3)/A_a]>0.                  (2)

Then, as n runs through all sufficiently large integers,

 h_n=(-1)^(n+1) D n L_n V_(n+2)(b)[1+O(n^(-1))].      (3)

The remainder is bounded uniformly in n. Thus every sufficiently high
Taylor coefficient is nonzero with the stated alternating sign; H is a
nonzero nonpolynomial entire function. Its complete coefficients obey
|h_n|<=C K^n/(n!)^3, hence log max(1,M_H(R))<=C'(1+R^(1/3)). In particular
it satisfies the good-radius growth hypothesis for any fixed1/3<=p<1/2.

The exact leading n^2 terms in the first two summands of (1) cancel.
Their remaining coefficient is -8n/[(1-c)A_b]+O(1), after normalization
by (-1)^n L_n V_(n+2)(b). The third summand contributes
8n/[alpha^3(1-c)A_a]+O(1). Their sum is strictly negative, not zero.

No lower for the complete Psi=C_b-QC_a is asserted. To conclude such a
lower from (3), one still needs a complete exact endpoint decomposition
and a remainder estimate relative to w exp(bw)H(w) on usable radii, or
another independently sufficient signed argument. Separate F_3 bounds
or one fewer explicit power of w do not supply that relative estimate.
