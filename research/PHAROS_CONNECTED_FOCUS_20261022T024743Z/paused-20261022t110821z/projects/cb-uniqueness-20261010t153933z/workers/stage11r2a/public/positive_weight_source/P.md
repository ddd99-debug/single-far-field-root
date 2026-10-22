# Complete proof attempt

execution_backend: PHAROS. stage11r2a, round20. AUTHOR_UNVERIFIED.
All new estimates below are internal to this one proposition. The only
accepted inputs are be009316fe50f7a8 and 0344a2af43a272ae. The R19 author
argument is reconstructed here; its advisory whole reading is not a fact.

## 1. Actual phase point and the fixed complete source regularity

Accepted be009 proves that this g=W|Γ is analytic and axisymmetric and
that Re g, Im g are real-linearly independent. These assertions refer
to the continuation of the actual unit-plane field, not free data.
If Im(conjugate(g)g') were zero everywhere, choose an interval on which
g≠0. Its phase would be constant. For one constant χ the real analytic
function Im(exp(-iχ)g) would vanish on that interval, hence on the
connected parameter circle, contrary to independence. Thus the maximum
used in S is positive, g_*≠0 and ω_*≠0. All selected actual data are fixed
before n. In particular no numerical uniform phase hypothesis is inserted.

We need twelve source derivatives into the whole Y space, rather than
an unquantified analytic strip. Here is their fixed-domain justification.
For a nonnegative integer r the fixed complete outgoing DtN Λ_C obeys

    ||Λ_C h||_H^(r+2)(Γ)≤D_r ||h||_H^(r+3)(Γ),          (1.1)

with a finite constant D_r depending only on the fixed C,k and r.
This is the fixed outgoing inverse and boundary elliptic regularity
used in accepted be009 P§1 (1.3) and 0344 P§5: the complete collar
parametrix has order one, its full smoothing error is corrected by the
fixed outgoing inverse, and the same argument holds at every fixed
Sobolev order. It is not a bound for a changing perforated body. In two
boundary dimensions H^(r+2) embeds continuously into C^r, since r+2>r+1.

In be009's fixed complex 2η observation tube the branch of
Φ_k(z-y)=exp(ik sqrt((z-y)·(z-y)))/(4π sqrt((z-y)·(z-y)))
has Re((z-y)·(z-y)) uniformly positive for real y∈Γ. The tube is bounded
and separated from Γ. Consequently, for every fixed R,

    sup_(z∈Oη)||Φ_k(z-·)|Γ||_H^R(Γ)<∞,
    sup_(z∈Oη)||∂ν Φ_k(z-·)|Γ||_C^12(Γ)<∞.              (1.2)

The first bound follows directly by differentiating the fixed smooth
parameterization: derivatives of the square root and exponential have
bounded denominators on this separated product, and Γ has finite area.
The exact accepted formula is

    P_y(z)=∂ν_y Φ_k(z-y)-Λ_C[Φ_k(z-·)|Γ](y).             (1.3)

Take r=12, R=15 in (1.1)-(1.3). The embedding constant times D_12
times the H^15 bound in (1.2), plus the C^12 bound of its first term,
is a finite explicit type of bound for all source derivatives through
order twelve, uniformly in z. Taking one additional fixed order proves
their uniform continuity in y in the supremum norm. The complex-linear
solver and differentiation preserve holomorphy in z, so these are
derivatives into H∞(Oη), not merely pointwise bounds on real observers.

For the complete far field the same calculation applies to

    P_y^∞(ω)=(4π)^-1{∂ν_y exp(-ikω·y)
                    -Λ_C[exp(-ikω·(·))|Γ](y)}.          (1.4)

It follows either by taking the ordinary far field in (1.3), or by
the accepted outer-sphere representation. The exponential has uniformly
bounded derivatives of every fixed order for all ω∈S² and y∈Γ. Thus
(1.1) bounds the twelve source derivatives uniformly in all directions.
The factor 4π in Y is retained. This proves the needed complete C^12
bound without increasing η or assuming source analyticity on a strip.

Put M(y)=(P_y|Oη,4πP_y^∞). For j=1,2,3 define the Y-valued periodic
functions in source coordinates u,v by

    T_j(u,v)=J(θ_*+u)f_j(θ_*+u,v) M(Y(θ_*+u,v)).

The derivatives of J, Y and the actual real f_j through order twelve
are fixed and bounded. The product rule and (1.1)-(1.4) give

    M_12:=max_j max_(|α|≤12) sup_(u,v)||∂^α T_j(u,v)||_Y<∞. (1.5)

Its dependence is on the fixed solver bound, the explicitly separated
fundamental kernels and fixed profile/metric derivatives. It does not
depend on the frequency N or on n. We never differentiate the weight
to claim a uniform C^12 bound for w_n T_j.

## 2. Positive weights, exact aliasing and the complete deletion reserve

Fix n=4l+1, N=2l and the node set in S. The node p0 has u=v=π.
Since N is even, cos(N(u-π))=cos(Nu), and gcd(N,n)=1. At a node,
w0_n=0 if and only if both cosines equal one. The differences from
π are integer multiples of 2π/n. Coprimality implies each difference
is zero modulo 2π. Hence p0 is the only zero. For every other node
at least one cosine differs from one by at least 1-cos(2π/n), so

    w0_n≥sin²(π/n)>0 away from p0, 0≤w0_n≤2.            (2.1)

The regularized w_n=(w0_n+s^12)/(1+s^12) lies in (0,2]. At p0 it
equals s^12/(1+s^12), giving a_p0 comparable to s^14. All other area
weights are at least c s^4 and at most C s² for large n. The exact
total mass is 4π² bR0: the Fourier frequencies of J are 0,±1, those
of w_n are 0,±N in either coordinate, and none of their nonzero sums
is a multiple of n when n≥5. Their constant coefficient is bR0.
In particular Σ a_p and Σ|v_p| are uniformly bounded.

We prove the quadrature estimate directly. For any one T=T_j, define
its Banach-valued Fourier coefficient by

    T_hat(a,b)=(2π)^-2 ∫_[0,2π]² T(u,v)exp(-i(au+bv))du dv.

Integration by parts twelve times in a coordinate of largest integer
frequency gives

    ||T_hat(a,b)||_Y≤C M_12(1+|a|+|b|)^-12.             (2.2)

The constant term is bounded directly by M_12. These coefficients are
absolutely summable. Their series equals T uniformly: the product
Fejér means are convolutions with nonnegative kernels of total mass one
whose mass outside each fixed neighborhood of zero tends to zero;
uniform continuity of T proves their uniform convergence to T. Absolute
summability makes their limit the displayed Fourier series. Continuous
Banach-valued functions have well-defined integrals here; their compact
range lies in a separable subspace. Thus sampling and summation below
can be interchanged in Y.

Let Q_n(T)=s²Σ_ij T(u_i,v_j). Summing the geometric progressions gives

    Q_n(T)=(2π)²Σ_(q∈Z²)(-1)^(q1+q2) T_hat(nq1,nq2).  (2.3)

Multiplication by exp(±iNu) or exp(±iNv) shifts the sampled Fourier
indices by ∓N in the corresponding coordinate. Since

    w_n=1-[cos(Nu)+cos(Nv)]/[2(1+s^12)],

the difference Q_n(w_n T)-∫T is the nonzero q part of (2.3), minus
four shifted sums, each multiplied by 1/[4(1+s^12)]. For each unit
coordinate vector e_j and sign, N/n∈[2/5,1/2) implies

    |nq±N e_j|_1≥c n(1+|q|_1)  for every q∈Z².         (2.4)

To check it, for |q|_1≥2 use |q±(N/n)e_j|_1≥|q|_1-1/2;
for q=0 and the four |q|_1=1 possibilities use 2/5≤N/n<1/2.
The sums of (1+|q|_1)^-12 are finite. Applying (2.2) term by term
to (2.3)-(2.4), and using n^-12=(s/(2π))^12, proves

    ||H_raw-H^0||_(C³→Y)≤C_alias M_12 s^12.             (2.5)

The same proof with d_n=0 covers the auxiliary rule having exactly
one zero. We use its strictly positive regularization for the initial
admissible list. High-frequency multiplication has introduced no low
alias: all shifted indices are a fixed fraction of n from zero.
No exponential estimate or analytic-source strip was used.

Here are the legal real rows, with every cost charged. Enumerate all
m rows once, let α=s^12/(sqrt(3)m), L=3m+10, and t_j=j/(L+1),
1≤j≤L. At step p try r_p(t)=v_p+α(t,t²,t³). The first coordinate
vanishes for at most one t; the third for at most three. For each
previous nonzero r_q at least one component of r_p(t)×r_q is a
nonzero polynomial of degree ≤3. Otherwise αe1,αe2,αe3 would all
be parallel to r_q. Thus at most 4+3(p-1)<L candidates are excluded.
Choose the first allowed t_j. This specifies nonzero first/third
coordinates, avoidance of both cavity poles and pairwise nonparallel
rows, with

    |r_p^old-v_p|≤s^12/m, Σ|r_p^old-v_p|≤s^12.           (2.6)

The complete Y cost is at most K_P0 s^12, where
K_P0=sup_y||P_y||_Y is the fixed accepted constant. At the designated
p0, both |v_p0|≤C s^14 and s^12/m=s^14/(4π²). Hence

    |r_p0^old|≤C s^14,
    ||H_old-H^0||+||H^--H^0||≤C s^12.                  (2.7)

This accounts for deletion of all three components. The node p0 has
cylindrical azimuth π and stays a fixed distance from y_*; its fixed
local derivative costs are C_j s^14. No endpoint is moved in (2.7).

Use accepted 0344 P§2 only at its exact fixed-neighborhood scope. For
t=||H-H^0||≤1 it gives ||b_load-b_load^0||≤t and
||G-G^0||≤D1 t, with D1=κ_F(2||F^0||+κ_F), κ_F=1/(2sqrt(π)).
Set E0=c0*G^0c0>0 and λ0=λ_minG^0>0. There is one fixed η_fix>0
such that for t<η_fix,

    G≥λ0 I/2, c0*Gc0≥E0/2, 3/4<ρ(H)<5/4,
    |ρ(H)-1|≤Cρ t, |ρ(H)-ρ(H')|≤L_op||H-H'||.           (2.8)

All these finite constants come from the explicit quotient defining ρ
and the positive denominator; they include the complete load and Gram.
Real symmetry of G for real atomic rows follows by approximating their
Diracs by real smooth traces in the separated far-field norm and applying
full DtN reciprocity and radiation flux, as in accepted 0344. Consequently
(2.7)-(2.8) prove the claimed O(s^12) passive pre-feedback bias as well.

There is a deliberate change from a sufficient device in native 0344
(2.5). At the new final reserve O(s^8), we do NOT impose its bound on
the maximum of all old rows: most of our rows have size O(s²). Only
p0 will be deleted. Equations (2.6)-(2.7) directly prove the needed
smallness of this particular row and of H^-. Section 5 will directly
prove the replacement-ball reserve. The accepted physical construction
requires finite admissible nonzero rows, not a bound on every row by
the requested approximation error. No unavailable max-row hypothesis
is being attributed to this list.

## 3. Altered weights in the full frozen-grid source calculation

The arithmetic choice also pays the local source issue. Let t∈Z+1/2
and u=st in a fixed small coordinate interval. Since Ns=π-s/2,

    cos(Nst)=cos(πt-u/2)=sin(πt)sin(u/2).                (3.1)

The cosine is exactly even under t→-t. Therefore w_n(st1,st2) is
even in each lattice coordinate and

    |w_n(st1,st2)-1|≤(|st1|+|st2|)/4, 0<w_n≤2.         (3.2)

The same inequalities hold for w0_n, with nonnegativity in place of
strict positivity. This is a bound at the sampled lattice, which is
exactly where it is needed. It is not a C^r bound on the fast multiplier.

Accepted 0344 P§5 supplies the COMPLETE fixed-housing kernel estimates,
with r=dist_Γ(x,y), through every fixed order needed here:

    Re K_y(x)=1/(2πr³)+R_y(x),
    |d_x^j R_y(x)|≤C_j r^(-2-j),
    |d_x^j d_y^a K_y(x)|≤C_ja r^(-3-j-a).               (3.3)

Its full order-zero curvature symbol and smooth correction are retained.
The imaginary kernel I(x,y)=Im K_y(x) is smooth across the diagonal,
with the exact complete identity

    I(x,y)=k∫_S² conjugate(P_x^∞(ω))P_y^∞(ω)dω.         (3.4)

We need j≤3 and source order at most one in (3.3). The accepted dyadic
full-symbol proof supplies these mixed bounds; (3.4) pays every fixed
derivative of the imaginary part. No real local substitute is used.

Use source coordinates u=(θ-θ_*,φ) near y_*, and put
R_*(u)=sqrt(b²u1²+A_*²u2²). The fixed smooth metric gives

    r(y_*,Y(θ_*+u1,u2))²=R_*(u)²+O(|u|³),
    ∂_(x,θ)r²=-2b²u1+O(|u|²),
    ∂_(x,φ)r²=-2A_*²u2+O(|u|²).

These are observer derivatives. Differentiating r^-3 and using (3.3),
with T=Re K, gives at x=y_*

    T=(2π)^-1R_*(u)^-3+O(|u|^-2),
    ∂θT=3b²u1/(2πR_*(u)^5)+O(|u|^-3),
    ∂φT=3A_*²u2/(2πR_*(u)^5)+O(|u|^-3).                (3.5)

Choose a smooth cutoff χ supported in a fixed small coordinate square,
equal to one near zero and even in each coordinate. In its support the
nodes are exactly s(Z+1/2)² with both signs paired, even though the total
number n is odd. The isolated π representative is outside this square.
All remaining terms lie a fixed distance from y_* and have total weight
bounded independently of n, so their fixed derivatives contribute O(1).

In a shell r≤|u|<2r, r≥c s, the number of nodes is ≤C(r/s)².
Multiplying by s²|u|^-p and summing dyadic shells proves

    s²Σ|u|^-p ≤ C for p<2,
                 C log(2/s) for p=2,
                 C s^(2-p) for p>2.                    (3.6)

The infinite half-lattice tail of a homogeneous degree -3 series is
≤C/R beyond |t|≥R: sum the same shells starting at R. Consequently
replacement of the cutoff leading sums by the full series, after their
factor s^-1, costs O(1). This proves convergence of a_lat,b_lat. Their
terms are positive, and b²t1²<R(t)² for every t∈(Z+1/2)², so
0<b_lat<3a_lat.

Before the legal row perturbation, form the real scalar and the full
error with the designated row omitted:

    A_n(x)=Σ_(p≠p0) a_p T(x,y_p),
    E_n(x)=Σ_(p≠p0) a_p(g_p-g_*)T(x,y_p)
                    +iΣ_(p≠p0) a_p g_p I(x,y_p),
    Σ_(p≠p0) a_p g_p K_y_p(x)=g_* A_n(x)+E_n(x),        (3.7)

where g_p=g(θ_p). These are exact finite sums. The entire last sum in
E_n and all its required derivatives are O(1) by (3.4) and Σa_p≤C.

At y_* the following estimates retain the same leading coefficients:

    A_n=a_lat/s+O(log(2/s)), |dA_n|≤C/s,
    E_n=O(1),
    ∂θE_n=(b_lat/s)g'(θ_*)+O(log(2/s)),
    ∂φE_n=O(log(2/s)).                                  (3.8)

Here are all the cancellations and costs under the new weight.
For A_n insert J(θ_*+u1)=J_*+O(|u|) in (3.5). Replacing the leading
w_n by one costs at most C s²|u|^-2 per node by (3.2); so do the J
and curvature corrections. Their sums are logarithmic by (3.6).
The leading series is a_lat/s, with bounded tail.

For dA_n the constant-J derivative summand is a constant times
s² w_n(u)u_j/R_*(u)^5 times the even cutoff. It is exactly odd in
coordinate j, so cancels BEFORE w_n is replaced by one. Errors from
J-J_* and (3.5) are C s²|u|^-3, giving C/s. In particular there is
no surviving s^-2 real derivative. No derivative of w_n was taken.

For the value of E_n, use g_p-g_*=g'_*u1+O(|u|²). Its leading term
s²J_*w_n g'_*u1/(2πR_*³) cancels exactly. The quadratic g remainder,+J correction and kernel correction are each bounded by C s²|u|^-1,
which sums to O(1). For ∂θE_n the leading summand is
3s²J_*b²g'_*w_n u1²/(2πR_*^5). Replacing w_n by one costs
C s²|u|^-2; the other remainders have that same bound. Its full
leading series is b_lat g'_*/s. For ∂φE_n the leading u1u2/R_*^5
term with w_n cancels in either variable; the remainder is again
logarithmic. These arguments also include the fixed separated tail
and the tiny deleted far row. This proves (3.8) for the whole kernel.

## 4. Row errors, the phase ratio and bounds on a shrinking disk

For a fixed sufficiently small c>0 the disk D_n of radius c s/k about
y_* misses all nodes. In local coordinates its distance to source
s t is at least c1 s(1+|t|), with the fixed physical units in c1.
For the separated sources the distance has a fixed positive lower
bound. From (3.3), a_p≤C s² and the convergent degree -(3+j) sums,

    ||Σ_(p≠p0) a_p g_p K_y_p||_Cj(Dn)≤C_j s^(-1-j),
                                    0≤j≤3.              (4.1)

The first-two-coordinate complex row errors have total norm at most
s^12 by (2.6). At the worst source distance c s/k their costs are

    ||Σ_(p≠p0) δr_p K_y_p||_Cj(Dn)
          ≤C_j s^12 s^(-3-j)=C_j s^(9-j), 0≤j≤3.        (4.2)

This charges every row, including their C² cost O(s^7) and C³ cost
O(s^6). Add these errors to E_n in (3.7); (3.8) is unchanged. The
full reference background is exactly

    β_n=ρ0,n g_* A_n+Q_n^src, Q_n^src=q_C+ρ0,n E_n.     (4.3)

At its center Q_n^src=O(1),
∂θQ_n^src=ρ0,n b_lat g'_*/s+O(log(2/s)), and
∂φQ_n^src=O(log(2/s)). The fixed q_C and its derivatives are included.
Since ρ0,n=1+O(s^12), (3.8) gives
sβ_n=a_lat g_*+O(s log(2/s)), |β_n| comparable to s^-1, and
|dβ_n|≤C/s at y_*. Together with (4.1)-(4.2) it proves the whole-disk
C^j bounds in S. The improved center derivative is not a whole-disk claim.

It is essential to retain the real scalar derivative in the ratio.
At y_* set D=ρ0,n g_*A_n and t=Q_n^src/D=O(s). For either coordinate,

    dβ_n/β_n=[dA_n/A_n+dQ_n^src/D]/(1+t).               (4.4)

The first term is real and bounded because |dA_n|≤C/s and A_n≥c/s.
After division by 1+t its imaginary contribution is O(s). The other
term is (b_lat/(sA_n))(g'_*/g_*) in the θ direction, with error
O(s log(2/s)), and is O(s log(2/s)) in the φ direction. Also
b_lat/(sA_n)=χ_lat+O(s log(2/s)). Thus (S1) follows. In the fixed
metric |dθ|=1/b, proving the asserted positive physical phase limit.

All thresholds can be taken independent of n: for example require
C_val s log(2/s)≤a_lat|g_*|/2 and
C_phase s log(2/s)≤χ_lat|ω_*|/2, in addition to a fixed small s.
The constants in these tests are the fixed kernel, metric and profile
bounds already displayed. This is a proof for the actual atomic source;
β_n is never identified with q_C+Λ_Cg.
