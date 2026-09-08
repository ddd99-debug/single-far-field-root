# Actual central defect: an infinite-tail enclosure and a failed sign bridge

Complete bounded author candidate, continuation_007. The computation
concerns the exact full first-order field, not a replacement analytic
forcing. It disproves two specified sign extrapolations and establishes
large necessary second-order coefficients. It does not establish an
asymptotic law, failure of rapid decrease, or an original same-data pair.

## 1. Exact object and complete dependencies

Take k=1, d=e_z, the first two j_1 zeros a,b in
(4493/1000,4494/1000) and (7725/1000,7726/1000), and the exact
infinite first-order solution S,Y of M33. Its complete author proof
is ../../continuation_006/shape_incidence_continuation/
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, SHA256
7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11.
This is a carrying proof dependency, including its finite Arb inverse
certificate and analytic infinite inverse. No verifier verdict is a premise.

Put h_l=j_l+i y_l, τ_l=h_l(b)/h_l(a), κ_R=j_1'(R),
α_a,l=Y_l, α_b,l=τ_lY_l. With B the exact triangular operator

    (Bu)_j=−j(j−1)u_j+2(2j+1)Σ_(l>j,l≡j mod 2)u_l,

define the actual entire functions

    K_R=Σ α_R,lP_l'',
    λ_R,l=h_l'(R)/h_l(R),    L_R=Σ λ_R,lα_R,lP_l'',
    g_R,l=−i(2l+1)i^l/[R²h_l(R)],
    P_R=Σ [λ_R,l(B bar(α_R))_l+g_R,l]P_l.

For F#(t)=bar(F(bar(t))), the full central load is

    q_R(t)=−[K_RP_R+(1−t²)K_R#L_R
                    −K_R#P_R#−(1−t²)K_RL_R#]/(2iκ_R).

Use its derivative-Legendre coefficients q_R=Σ_(l≥1)q_R,lP_l',
which are real. The exact completed-output defect is

    n_l=Re(τ_l)q_a,l−q_b,l,
    N=Σ_(l≥2)n_lP_l',
    C_l=n_l/Im(τ_l), l≥2.                             (1)

The complete M34 range proof shows Im τ_l>0 for l≥2 and that any
smooth outgoing second-order central field must have inner boundary
coefficients c_l=C_l−i q_a,l. Its positive angular convention is
exp(iφ)sqrt(1−t²)P_l', with squared norm
4πl(l+1)/(2l+1). The interpolation correction −U_0 leaves q_R
unchanged. Every C,J,G contribution in the displayed q is retained.

## 2. Precise conclusions

The authoritative source/run is actual_N_interval_evaluation_v3.py
and actual_N_interval_evaluation_v3.json. Its interval values imply:

* At degree 75, q_a,75>0, q_b,75>0, and Re τ_75>0. Therefore the
  two contributions Re τ_75 q_a,75 and −q_b,75 have opposite signs.
  Their ratio is enclosed near −0.17435325. They partially cancel.
* With m_l=(−1)^floor(l/2)n_l(2l−1)!!/b^l, m_77>0 but m_79<0.
  More concretely, m_77 is near 7.54292995917·10^8 and m_79 is
  near −1.97040727562·10^9, with disjoint signed interval enclosures.
* |C_40|>10^41, |C_60|>10^70, and |C_80|>10^102.

Thus the opposite signs of κ_a,κ_b do not force termwise
reinforcement of the actual two-radius load at every high degree.
The rule m_l>0 for all l≥40, suggested by its finite initial positive
block, is also false for this actual field. These are countertests to
specified proposed bridges, not retractions of a previously proved claim.
The data do not exclude a different eventual sign rule with a later
threshold; they motivate an oscillating endpoint model rather than
using one fixed phase as a premise.

For the canonical first derivative and either specified linear
incidence path (additive plane or plane-minus-base interpolation),
any purely outgoing second-order coefficient Z in the expansion
U_ε=U_0+εW+ε²Z+o(ε²) would satisfy

    ||Z(a·)||_(L²(S²))>10^103.                          (2)

Indeed its l=80,m=1 component has absolute coefficient at least
|C_80| and angular norm sqrt(4π·80·81/161)>10. Orthogonality
prevents other degrees or azimuths from canceling this norm.
There is no a priori upper bound contradicted by (2); a large finite
coefficient does not contradict smoothness or rapid decrease.

## 3. Explicit infinite inverse error

Let F be the 128 indices 2,…,129 in their two parity blocks.
Solve the exact finite principal system H_F S^F=q_F and extend S^F
by zero. The Arb solve encloses this exact finite vector, and verifies
||S^F||∞<M=10^6. Its roots are enclosed by 700 rational bisections
inside the original M33 isolating intervals. The derivative r sin r
has a fixed nonzero sign on each interval, so these are the same roots.

The full M33 proof gives ||H^−1||∞<2000 and, for j≥128,

    |e_j|>ξ^(j−1)/5,
    row_j|H−I|≤30j H*_(j−2),
    H*_l=8^(2l+1)/[(2l−1)!!(2l+1)!!],
    30·130·H*_128<10^−200.                             (3)

For clarity an explicit forcing bound, without an unspecified
constant, is

    |q_j|≤Q_j:=16^j/(2j−3)!!, j≥128.                  (4)

To verify it, write r_j=(−i)^j[j_j(b)−bar(τ_j)j_j(a)]/2.
For j≥126 the all-order M33 bounds give
|τ_j|≤2ξ^(j+1) and |r_j|≤(3/2)8^j/(2j+1)!!.
Use ξ>1/2 in (3), and note that the r_j bound is less than
the r_(j−2) bound because 64/[(2j−1)(2j+1)]<1. Then
|q_j|≤(15/128)16^j/(2j−3)!!<Q_j.

The residual HS^F−q vanishes on F. Outside F, the only additional
finite-vector entries occur in rows 130,131. Equations (3),(4)
and monotonicity of Q_j give

    ||S−S^F||∞≤ε_S:=2000[Q_130+10^−200 M].             (5)

The program evaluates this exact positive bound; it is less than
4.087·10^−96. In particular ||S||∞≤M_s=M+ε_S.

## 4. All angular tails, including the physical G tail

Set Y_l^F=S_l^F−S_(l+2)^F for 2≤l≤129 and zero elsewhere.
For these finite indices |Y_l−Y_l^F|≤2ε_S. For l≥130,
the exact row identity HS=q and (3),(4) give

    |S_l|≤Q_l+30lH*_(l−2)M_s.

Both terms decrease with l here. Consequently
|Y_l|≤2[Q_l+30lH*_(l−2)M_s]. The ratios of the two weighted
sequences (l+2)^5Q_l and (l+2)^5lH*_(l−2), respectively,
are bounded above for all l≥130 by

    (16/259)(133/132)^5 <1/8,
    (131/130)(133/132)^5·64/(257·259) <1/8.

Thus the full weighted difference is bounded by

    E_Y:=Σ_(l≥2)(l+2)^5|Y_l−Y_l^F|
       ≤2·128·131^5 ε_S
          +(16/7)132^5[Q_130+3900H*_128 M_s].          (6)

The positive Hankel-square formula implies |τ_l|≤1 for every l:
each term in its squared modulus acquires at most the factor ξ²
when the radius increases from a to b. The same formula shows
|h_(l−1)(R)/h_l(R)|≤1; its coefficients increase with l.
The radial derivative recurrence therefore gives |λ_R,l|≤l+2,
including l=0 from h_0'/h_0=i−1/R.

On the real interval [-1,1], |P_l|≤1 and
|P_l''|≤(l+2)(l+1)l(l−1)/8. A column l of B, followed by
multiplication by |λ_j|≤j+2 and absolute summation, is bounded
by 5(l+2)^3: the top term is at most (l+2)^3 and the lower
sum is at most 2(l+2)l². It follows that (6) controls all the
K,L,P errors from replacing α_R by its finite counterpart.

The genuine G tail must use the outer bound R<8 at both radii:

    |g_R,l|≤(2l+1)8^l/(2l−1)!!,
    Σ_(l≥130)|g_R,l|
       ≤E_G:=(8/7)261·8^130/(259)!!.                  (7)

The successive ratio is at most (8/261)(263/261)<1/8.
Hence each of K,L,P is uniformly approximated on [-1,1] by
the program's finite polynomial within

    ε:=5E_Y+E_G<2.018·10^−82.                         (8)

The finite P polynomial is constructed as λ B bar(α^F)+G^F
at each radius, using the exact full boundary representation.
It is not inferred by treating a truncated field as if it satisfied
the second sphere's boundary equation exactly.

## 5. Passing the full quadratic load and the completed output

The program checks the real-interval triangle bounds
||K^F||∞,||L^F||∞,||P^F||∞<B_0=10^5 at both radii.
At a j_1 root, κ_R=cos R and |κ_R|=1/sqrt(1+R²)>1/9.
Since |1−t²|≤1, ε<1, and q_R=−Im(K_RP_R+(1−t²)K_R#L_R)/κ_R
on the real interval, direct subtraction of the two complete
products gives

    ||q_R−q_R^F||∞≤100 B_0 ε.                        (9)

All mixed terms, and products of errors, are included in this bound.
There is no transfer of an output multiplier onto an input factor.

The coefficient projection has norm at most (2l+1)/3 for a
uniform error, because |P_l'|≤l(l+1)/2,
∫_(−1)^1(1−t²)dt=4/3, and the weighted squared norm of P_l'
is 2l(l+1)/(2l+1). Thus

    |q_R,l−q_R,l^F|≤(2l+1)100B_0ε/3.                (10)

The code performs the finite polynomial products and the weighted
projection integrals in Acb ball arithmetic, adds (10) to each real
coefficient ball, and only then computes n_l and C_l by (1), using
the actual spherical τ_l. The sign and lower-bound assertions in
Section 2 are verified on those enlarged balls. This is the explicit
bridge from a finite matrix and finite polynomial calculation to the
actual infinite forcing.

## 6. Execution and preserved preliminary versions

The corrected v3 run used the already installed Python/FLINT runtime,
2048-bit precision, and exited zero. Its full JSON records every
root interval, error bound, finite function bound, and requested
coefficient enclosure. No package was installed or native verifier
process started by this worker.

The initial v1 used a deliberately loose function bound 10^30;
v2 tightened it to the directly checked 10^5 and tested the phase
guess over degrees 40–84. During the proof audit an error in both
preliminary G-tail formulas was found: they used 5^l at the outer
radius, where 8^l is required. Their files and logs are preserved
as preliminary calculations, not used as the accepted tail argument.
Version v3 corrects that bound and its ratio test, reproduces all
values, and binds the asserted conclusions to the corrected formula.
The correction is author-side and preceded any native submission.

The generic nonrange conclusion still requires an actual tail or
growth theorem for N. The verified sign changes rule out the stated
simple reinforcement and fixed-phase bridges. They do not rule out
an oscillatory nonzero endpoint contribution or a different proof.
