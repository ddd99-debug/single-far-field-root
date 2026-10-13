# B1 continuation02 — smooth passage through every simple zero

AUTHOR-UNVERIFIED continuation of the whole continuation01 theorem. No native call, descendants, computation or physical construction. The original body is preserved. Same Stage08, original T0 and account/model; the cancelled clock cutoff has no force.

The exact candidate family from continuation01 is

    L_n A=P A''+[P'+2 nu_n F]A'+[C+nu_n F'+g_n H]A=0,
    nu_n=n+3/2,  g_n=(n+1)(n+2)/(3 zeta),  n in 3N.

All coefficients are real smooth and periodic. At an actual simple zero s_j of P set x=s-s_j, p(x)=P(s_j+x)/x, and

    b_n(x)=[P'+2 nu_n F](s_j+x)/p(x),
    c_n(x)=[C+nu_n F'+g_n H](s_j+x)/p(x),
    rho_(n,j)=1-b_n(0)=-2 nu_n F(s_j)/P'(s_j).

Then the exact normalized equation is x A''+b_n(x)A'+c_n(x)A=0. Its smooth Taylor coefficients obey, for EVERY r>=1,

    r(r-rho) a_r
       +sum_(l=1)^(r-1) b_l(r-l)a_(r-l)
       +sum_(l=0)^(r-1) c_l a_(r-1-l)=0.                 (E1)

Here a_r=A^(r)(s_j)/r!, b_l=b_n^(l)(0)/l!, and c_l=c_n^(l)(0)/l!. In particular

    [P'(s_j)+2nu_n F(s_j)]A'(s_j)
       +[C(s_j)+nu_n F'(s_j)+g_n H(s_j)]A(s_j)=0.

If rho=m is a positive integer, the r=m row in (E1) is a genuine compatibility condition; it cannot be used to divide for a_m. The scalar obstruction and smooth realization/uniqueness proof, followed by all-zero cyclic matching, are developed below. Negative, zero, positive noninteger and positive-integer indicial cases will all be retained.

The MAIN_06 nonzero-drift positive-potential consumer is being checked independently in this continuation; it is not a fact.
