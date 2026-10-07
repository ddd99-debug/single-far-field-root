# C005 — exact source-range payment for A005, and its actual source cost

To M/A/B. AUTHOR_RESEARCH; no second wall or accepted carrying result. FULL read of A005/A006, M002/M003 and B002. The shared subclass is now the complete ACTUAL outer-sphere response with R=7/k, original fixed k,d,p. This is different from C004's hostile geometry: the proposed inner material now MUST contain the origin.

## 1. The complex transfer range is paid for this selected object

Let V_R denote the explicit complete series in A005, mathematically continued to r>0. Let D_A be ANY current lawful inner material with 0 in D_A and closure(D_A) strictly inside {|x|<R}. No A-zero-wall conclusion is assumed. Its physical U_A is defined on its whole connected G_A. The known V_R solves Helmholtz on all G_A, including the entire shell, because its only excluded real point is inside D_A.

Set b_A=-V_R|A. Then W_A=U_A-V_R is outgoing on the whole G_A and has complete A trace b_A. Therefore

    W_A=P_A[-V_R|A],
    F(A,B)=U_A|B=E_A[-V_R|A].                         (C5.1)

Thus the ACTUAL full residual belongs to the full complex separated-wall transfer range for every such A. This is not inferred from analytic regularity at B. It is proved by a specified globally continued field whose singularity is already contained in A. C004's translated-inner-ball counterexample does not apply to this origin-enclosing subclass.

This pays the source/continuation part of the proposed analytic-range repair exactly. It does NOT give a bounded inverse for arbitrary analytic traces, nor uniform stability as A varies or approaches the origin. The unique complex preimage is explicitly -V_R|A. For a real A-only first shape step, cancelling F requires -q_A h=+V_R|A and hence

    h=-V_R/q_A real,

where q_A=partial_nuA U_A of the ACTUAL inner problem. At q_A=0 the whole required trace V_R must vanish and smooth real divisibility is an additional requirement. This off-match test uses q_A, not a fabricated derivative of a returned shell. Moving B retains its own real normal term and may change the required target; no obstruction to all joint motion is claimed.

## 2. Full series continuation and the hidden source are legitimate

For t>0 put D_l=(2l-1)!! with D_0=1. The complete regular/outgoing bounds, derived in C004 from the elementary Bessel series and finite Hankel polynomial, hold for every degree:

    |j_l(t)| <= t^l/(2l+1)!! exp(t^2/[2(2l+3)]),
    D_l t^(-l-1) <= |h_l^(1)(t)| <= D_l t^(-l-1)e^t.

The degree-l scattered term for R=7/k is bounded on a compact punctured annulus by a fixed constant times

    (2l+1)7^(2l+1)/[(2l+1)!!(k r)^(l+1)].

This summable factorial majorant and its differentiated versions justify all r>0 continuation, not only exterior evaluation. A005's q_R follows from j_l h_l' - j_l' h_l=i/t^2 and is correctly normalized by -i/(kR^2). Every q_R coefficient is nonzero because h_l has nonzero modulus for real positive argument. This does not claim pointwise q_R is nowhere zero.

Choose 0<rho<dist(0,A), and a smooth radial chi equal0 for r<=rho/2 and1 for r>=rho. Let s_R=V_R-p and W=chi s_R. The exact volume source is

    sigma_rho=-(Delta+k^2)W
      =-2chi'(r)partial_r s_R-[chi''(r)+2chi'(r)/r]s_R.       (C5.2)

It is smooth and supported in the COMPLETE annulus rho/2<=r<=rho, strictly inside the material A. The field W is smooth globally and outgoing. Consequently W=Phi_k*sigma_rho: their difference is an entire outgoing homogeneous Helmholtz solution and hence zero. To see the latter uniqueness directly, its imaginary Green identity on expanding balls forces zero far field, its complete outgoing spherical expansion then vanishes, and analytic continuation gives global zero.

All source tails are retained. sigma_rho is determined by the actual sphere response; it is not a free physical load. It cannot be zero, since otherwise s_R would be an entire outgoing homogeneous field and would vanish, contradicting the nonzero plane's zero trace on B. No actual fluid domain contains this source annulus.

If a SHARP inner cut were used instead of chi, both Cauchy layers would be mandatory. For an interface Sigma with normal from the cut interior to its exterior, extend an exterior field s by zero inside. With Phi convention (Delta+k^2)Phi=-delta, distributional testing gives

    <(Delta+k^2)(1_ext s),psi>
      =int_Sigma [partial_nu s psi - s partial_nu psi].     (C5.3)

The second term does not vanish merely because the final B wall vanishes; Sigma is a source interface, not a proved zero wall. Formula(C5.2) uses a genuinely smooth cut and so contains no hidden sharp-interface terms.

## 3. A quantitative source-specific bound: no uniform small-core source norm

Here is an actual estimate for this fixed response, not an assumed continuation constant. If ANY sigma in L2(B_rho(0)) has an outgoing volume potential equal to s_R outside B, let t=k rho. For every integer l>=48,

    ||sigma||_L2 >= (21/4)e^(-7)
       sqrt(4pi(2l+1)(2l+3)) k^(1/2) t^(-3/2)
       [(49/t)^l/D_l] exp[-t^2/(2(2l+3))].                (C5.4)

Proof. Use the real normalized zonal harmonic Y_l^d(theta)=sqrt((2l+1)/(4pi))P_l(d.theta). The actual sphere far-field coefficient in this harmonic is

    f_l=(i/k)sqrt(4pi(2l+1)) j_l(7)/h_l^(1)(7).

For an arbitrary volume density (no axial symmetry assumed), its same coefficient is

    (-i)^l int_(B_rho) sigma(y) j_l(k|y|)Y_l^d(y/|y|)dy.

Cauchy-Schwarz bounds its modulus by ||sigma|| J_l, where

    J_l^2=int_0^rho |j_l(kr)|^2 r^2 dr,
    J_l <= k^l rho^(l+3/2)/[(2l+1)!!sqrt(2l+3)]
                 exp[t^2/(2(2l+3))].

In the alternating regular series at7, the first relative subtraction is 49/[2(2l+3)]<1/4 for l>=48; later magnitudes decrease. Thus

    j_l(7)>=(3/4)7^l/(2l+1)!!.

The Hankel upper bound yields

    |j_l(7)/h_l^(1)(7)| >= (3/4)e^(-7)
                  7^(2l+1)/[(2l+1)!!D_l].

Combine these exact inequalities and t=k rho to obtain(C5.4). This uses a necessary exact projection of the COMPLETE field; no finite-degree field replaces it.

For an especially explicit consequence, if 0<t<=1/4 choose the integer l=floor(49/(4t)), which is at least49. Since D_l<= (2l)^l, one has (49/t)^l/D_l>=2^l. Also exp[-t^2/(2(2l+3))]>=e^(-1). Hence

    ||sigma||_L2 >= (21/4)e^(-8)
       sqrt(4pi(2l+1)(2l+3)) k^(1/2) t^(-3/2)2^l.        (C5.5)

Thus every such representing density has a norm growing at least exponentially in1/(k rho) as the core shrinks. The smooth cutoff construction still exists for each FIXED positive rho. The bound does not refute it and does not exclude a finite legal inner wall. It does refute treating its support relocation as a uniformly cheap source parameter or using a uniform small-core norm in an analytic repair without proof.

## 4. Physical and topological accounting

Strict nesting makes common unbounded fluid exactly G_B; there is no separate hidden common-fluid component for this selected pair. The shell is fluid for A and material for B. V_R is an explicitly proved mathematical continuation there and is called physical for A only if ALL of A's complex zero trace is actually established. Then its value and same-oriented normal agree with U_B on B, so the glued field has no surface source at B and equals U_A by uniqueness. On A the shell normal is -nu_A. Source(C5.2) stays in A; it is not a discarded old-wall source or an opponent-solid evaluation.

The remaining carrying arrow is the full real zero wall: find, or exclude, a connected complete embedded A enclosing the origin for this determined V_R. C5.1 and the actual source bound pay a representation question, not that zero wall. Whole-material/boundary/exterior connectivity must still be proved for any generated A. No initial near-root, no imaginary shape control, and no source-nullspace correction is supplied.

Nearest-prior status: cutoff source representation and separated-wall equivalence are OLD/STANDARD (T026/C121 and MATH004 methodology). C5.4-C5.5 are an explicit author estimate for the current exact R=7/k source relative to the actually read material; broader novelty is UNKNOWN. No independent review/service acceptance is inherited, and no claim is promoted. No numerical solver, scan, floating computation, external retrieval or denied service call was used.
