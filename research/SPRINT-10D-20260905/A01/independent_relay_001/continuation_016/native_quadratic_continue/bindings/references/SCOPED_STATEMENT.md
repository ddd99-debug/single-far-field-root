# Complete claims submitted for separate controller verification

RH_MODE=RETHLAS_ONLY. Requested model/effort: gpt-6-astra / ultra. Effective
backend identity unverified. These are author claims; no independent verifier
request or acceptance is asserted. The original alternatives remain open.

Let a,b be the first two positive zeros of the spherical Bessel function j1,
h_l=j_l+i y_l the outgoing spherical Hankel function, and P_l the Legendre
polynomial with P_l(1)=1. Set e0=e1=0. At each r=a,b impose, for every j>=0,

    -j(j-1)e_j h_j(r)
      +2(2j+1)sum_{l>=j+2, l-j even}e_l h_l(r)
    =(2j+1)(-i)^j j_j(r)+conjugate(c_j)conjugate(h_j(r)).

1. This full system has exactly one pair (c_l,e_l) such that for every integer
   M>=0, sum_l (1+l)^M[|e_l h_l(a)|+|c_l h_l(a)|] is finite. Its spherical
   expansions give actual smooth outgoing exterior fields and smooth real
   wall heights for the forced m=0,2 first derivative of the degree-one seed
   toward the plane wave. Proof: PROOF.md, Lemmas 1–5 and Theorem 6.
   The finite inequalities are supported by the exact-integer interval source
   certify_linear.py and immutable linear_certificate.json. Infinite estimates
   and reconstruction are proved analytically. This is not nonlinear existence.

2. For that selected first derivative, any second derivative on the original
   affine incident path must satisfy the exact real-wall equations (N),(N1),
   (N13) in NONLINEAR.md, including smooth polar division. Its scalar degree-one
   compatibility holds identically by the shell flux identity. For l>=2 put
   D_l=y_l(a)j_l(b)-y_l(b)j_l(a), and expand the actual quadratic source as
   g_r=sum g_(r,l) sqrt(1-t^2)P_l'(t). Every D_l is nonzero, and the scalar
   outgoing coefficient is r_l+i s_l with r_l,s_l given by (RS). The real
   coefficient trace r_l h_l(a) is rapid. Smooth outgoing scalar solvability
   is equivalent to (QTAIL), the rapidity of s_l h_l(a). The actual (QTAIL)
   is not proved or refuted. Proof: NONLINEAR.md, Proposition 7 and Lemma 8.

3. Analytic auxiliary scalar wall data plus exact degree-one compatibility
   do not in general imply a smooth outgoing scalar solution. The explicit
   data g_a=0 and g_b=rho[(1/2)(1-t+1/4)^(-3/2)-1/2] have superpolynomially
   growing necessary outgoing traces. These are auxiliary data, not asserted
   to be the actual quadratic source. Proof: NONLINEAR.md, Lemma 8a.

4. Adding the unforced radial first derivative i tau h1 q, with real tau,
   changes only degree one of the scalar second-order source. It cannot
   alter any l>=2 term in (QTAIL). This does not classify all homogeneous
   sectors. Proof: NONLINEAR.md, Proposition 9.

5. The actual quadratic scalar sources from claim 1 have factorial angular
   coefficient bounds. Therefore J=i sum_{l>=2}s_l j_l R_l exp(i phi),
   with s_l from claim 2 and R_l=rho P_l', is an entire Helmholtz field.
   Replacing the auxiliary affine illumination by
   (1-epsilon)U0+epsilon p+epsilon^2(1-epsilon)J/2 gives the same endpoints
   and first derivative but changes its second derivative. The scalar
   second-order block then has total field J+sum r_l h_l R_l exp(i phi),
   whose scattered part is smooth and outgoing. This solves only that block
   on the explicitly changed interpolation. Proof: NONLINEAR.md, Proposition 10.

The rounded second-order tables are diagnostic observations only. Their large
finite coefficients are not a no-go theorem. The coupled second-order block,
nonlinear integration and continuation to epsilon=1 are not claimed solved.
No original obstacle pair is constructed, and no original uniqueness theorem
is asserted. The original statement is reproduced in full at the end of
blueprint.md. Do not label that file verified without the required full proof
and independent verification.
