# Actual retained-head sensitivity and its noncancellation boundary

## Definitions and hypotheses

Use the exact radial functions, bounded forced x, fixed comparison U^0,D^0 (zero spectral heads below 130), actual T formula, S_l, A_r and full Q from AUDIT.md. In this file c0=(a/b)^2 and
C_r=b a^2/[2r^3(1-c0)], gamma_r=b^2/r.
Use u^0_{r,n}=[w^n]F_{U^0_r}, d^0_{r,n}=[w^n]F_{D^0_r}.

Define the real-affine functional R(z) by: transport an input sequence z through
i^l h_l(r)z_l/h_l(a)=U_l(z;r)+iV_l(z;r); compute T(z;r) by the complete exact local/upper-tail formula with unchanged plane term; then form
C_r(z)=[F_{V(z)}''(-w)F_{D^0}(w)+F_{V(z)}''(w)F_{D^0}(-w)
 -F_{U^0}''(-w)F_{T(z)}(w)-F_{U^0}''(w)F_{T(z)}(-w)]/A_r,
R(z)=C_b(z)-Q C_a(z).
The comparison factors do not vary. These operations are affine over the real numbers because the only non-linear-looking steps here are real/imaginary projection and multiplication by fixed functions. In particular R(x)=Psi^0.

For any fixed delta>0 and large output N, let L=floor(delta N^{1/3})>=260.
The given approximant is R(x^[N,delta]) where x^[N,delta]_l=x_l for l<L and
x^[N,delta]_l=P_{floor(l/4)}(l) otherwise. Precisely, P_m(l) is the sum over paths of lengths t=0,...,m-1, with j_0=l, j_h=l+2 sum_{v<=h}epsilon_v and epsilon_v in {-1,+1}, of
prod_{h=0}^{t-1} c(j_h,epsilon_{h+1}) times F_{j_t}/D_{j_t},
where D_j=1-t_{j-2}+p_j, c(j,-1)=p_{j-2}/D_j and c(j,+1)=-t_j/D_j.
No part of this construction changes the actual head or forcing.

A finite perturbation below is a sensitivity test of this exact functional, not a new bounded solution of the forced recurrence. Write e_2 for the coordinate sequence supported at l=2. Define the entire response
H(w)=R(x+i e_2)-R(x).
By affinity H is independent of the base sequence x. It is exactly the derivative with respect to a real parameter epsilon in R(x+i epsilon e_2). Because 2<L, it is also the exact response of every retained-head approximant to that same head-parameter variation while its actual p,t,F and high path values are held fixed.

# lemma hs:comparison-leading

## statement

For r=a,b, as n ranges through all sufficiently large integers,
n!u^0_{r,n}=2 C_r gamma_r^{-2} n gamma_r^n(1+O(n^-1)),
and n!|d^0_{r,n}|<=C(n+1)gamma_r^n.
Constants depend only on a,b.

## proof

The integer radial bounds with remainders in AUDIT.md imply
Q_l=alpha^{l+1}(1+O(l^-1)),
Q_{l+2}/Q_l=c0(1+O(l^-2)),
j_l(r)=r^l/(2l+1)!!(1+O(l^-1)).
In H_l=j_l(b)-Q_l j_l(a) the subtracted term is smaller by O(alpha^{2l+1}), so
f_l^0=-(-i)^l C_a beta^l/(2l+1)!!(1+O(l^-1)).
The phase at l-2 is minus the phase at l, and f_l^0/f_{l-2}^0=O(l^-2). Restoring transport therefore gives
U_l^0(r)=C_r gamma_r^{l-2}/(2l-3)!!(1+O(l^-1)).
This is an estimate for the exactly defined comparison sequence, not a replacement of the actual radiation data.

Uniformly in s>=1 and sufficiently large n,
|U^0_{n+2s}/U^0_n|<=C (gamma_r^2/4)^s/(n-1/2)_{2s}.
Insert this in the exact angular conversion. Since
(n+1/2)_s/(n-1/2)_{2s}
=1/[(n-1/2)(n+s+1/2)_{s-1}] <=(n-1/2)^-s,
the sum over every s>=1 is O(1/n). Consequently
u^0_n=(B_n/n!)U^0_n(1+O(1/n)).
As B_n/(2n-3)!!=2n-1, this proves the leading assertion.

For D^0, the plane term (2n+1)/(r^2y_n) is bounded by C gamma_r^n n/B_n because r<=gamma_r. Its parity tail, using |lambda^0_j|<=C(j+1), is bounded by C U^0_n/n: the first possible entry is U^0_{n+2}=O(U^0_n/n^2), the outer factor is O(n), and all subsequent terms form a uniformly summable series. The coarser bound |D^0_n|<=C(n+1)gamma_r^n/B_n follows. The exact angular identity and the same double-factorial ratios preserve the polynomial factor n+1. Thus n!|d^0_n|<=C(n+1)gamma_r^n. Finite heads affect neither assertion. All remainders are uniform beyond a fixed threshold.

# theorem hs:degree-two-response

## statement

For the response H defined above, H is even and for sufficiently large even N,
N![w^N]H=K N^3 b^N(1+O(N^-1)),
where
K=24 C_b sigma_2(b) Im(q_2)/(A_b b^2)>0.
In particular [w^N]H is positive for every sufficiently large even N, and H has exact exponential type b.

This statement includes both reflected mixed products, actual complex radial transport at both radii, every angular shell of the comparison factors, and the complete infinite Q action. It is uniform in the output cutoff N and in any fixed delta for which the retained head contains index 2.

## proof

The perturbation is delta x_2=i. Since i^2=-1, at a it gives
delta U_2(a)=0, delta V_2(a)=-1.
At b it gives
delta U_2(b)=Im(q_2), delta V_2(b)=-Re(q_2).
Every other U,V coefficient perturbation is zero.

Apply the ACTUAL T operator. Only its degrees 0 and 2 can change:
delta T_2(r)=-4 sigma_2(r) delta U_2(r),
delta T_0(r)=-2[(zeta_2(r)-zeta_0(r))delta V_2(r)
 +(sigma_2(r)+sigma_0(r))delta U_2(r)].
The plane contribution cancels exactly. No upper-tail term has been suppressed: the sole nonzero upper-tail entry is the displayed n=0,l=2 entry.
Since S_2=(3w^2+1)/2, the Taylor perturbations are
delta F_V=delta V_2 S_2,
delta F_T=delta T_0+delta T_2 S_2.
Let t_c=delta T_0+delta T_2/2. In even degrees N the full product identity gives exactly
[w^N]delta C_r =
(2/A_r)[3 delta V_2 d^0_{r,N}
 -t_c(N+2)(N+1)u^0_{r,N+2}
 -(3/2)delta T_2 N(N-1)u^0_{r,N}].                         (HS1)
Odd coefficients vanish. This finite formula still uses the full infinite comparison functions.

At b, the last term in (HS1), multiplied by N!, equals
(12 sigma_2(b) Im(q_2)/A_b)N(N-1)N!u^0_{b,N}
=K N^3 b^N(1+O(N^-1)).
By the comparison lemma, the other two terms are O(N b^N).
At a, delta U_2=0, so delta T_2=0. Both remaining terms are O(N beta^N) in N! coefficients.

The full inner radial contribution is therefore O(N b^N), not merely its top term. Explicitly, for a suitable constant,
|N![w^N]Q(delta C_a)|
<= C M alpha^{N+2} beta^N
 sum_{j>=0}(N+2j+1)
 [beta^2(1+alpha^2)/(4N+10)]^j/j!
=O((N+1)b^N).
Here alpha beta=b, and the last sum is (N+1+2t)e^t with t=O(1/N).
This includes every j and proves the asserted asymptotic for H.

It remains to prove K>0 using the actual radii. At a j_1 root, j_0=A_r=cos r and j_2=-A_r. Also
y_2=-A_r z_r, z_r=3/r^3+2/r.
Hence h_2=-A_r(1+i z_r) and
Im(q_2)=(A_b/A_a)(z_b-z_a)/(1+z_a^2)>0:
A_b/A_a<0, whereas z_b<z_a because r->3/r^3+2/r is strictly decreasing. All other factors in K are positive. This is an exact sign proof. Fresh integer intervals in new_exact_tests.json independently enclose Im(q_2), K and p_2 away from zero; they are finite checks of these constants, not the proof of the all-N asymptotic.

The coefficient lower implies limsup_even |N![w^N]H|^{1/N}=b. Taylor majorants and Cauchy's estimate show that this limsup equals exponential type: for any T above the limsup the coefficient series is bounded by C exp(T|w|); conversely a type bound below T and Cauchy on radius N/T give the reverse bound after taking Nth roots. No Pólya theorem is required.

# corollary hs:at-most-one-exception

## statement

For real epsilon define
R_epsilon=R(x+i epsilon e_2)=Psi^0+epsilon H.
Every R_epsilon has exponential type at most b. At most one real epsilon can have exponential type strictly below b. Every other value has type exactly b.

For the corresponding output-dependent approximants
A_N(epsilon)=N![w^N]R(x^[N,delta]+i epsilon e_2),
one has the exact relation A_N(epsilon)=A_N(0)+epsilon N![w^N]H.

## proof

The fixed head perturbation adds polynomials to the V,T Taylor functions. Their mixed products have type at most gamma_r; Q contracts type by alpha. Therefore all R_epsilon have type <=b. If epsilon_1!=epsilon_2 both had type below b, their difference would have type at most the larger of those two strictly smaller types. But their difference is (epsilon_1-epsilon_2)H, which has type b by the theorem. This is a contradiction. The approximant formula is exact affinity and 2<L.

This is a sharp generic result along the displayed free-head line. It DOES NOT identify the possible exceptional value, and epsilon=0 is the only value representing the prescribed actual forced x in this line.

# lemma hs:response-borel-singularity

## statement

Let BH(zeta)=sum_{N even}N![w^N]H/zeta^{N+1}. As real zeta decreases to b from above,
BH(zeta)=3K b^3/(zeta-b)^4+O((zeta-b)^-3).
Thus BH has a nonremovable singularity at the actual point b.

## proof

The coefficient error in the preceding theorem is O(N^2 b^N). Its series is O((zeta-b)^-3). Put t=b/zeta. The even part of sum N^3 t^N is
(1/2)[t(1+4t+t^2)/(1-t)^4
 +(-t)(1-4t+t^2)/(1+t)^4].
As t->1 the second summand remains bounded and the first is
3/(1-t)^4+O((1-t)^-3).
Multiplication by K/zeta gives the asserted leading term. This proves nonremovability from an actual convergent exterior expression, without presuming a continuation to the other side.

## Adverse test and the first unsupported application

The perturbation satisfies x_0=x_1=0, retains all high entries, preserves factorial bounds, uses the original complex transports, keeps the plane term, and uses the full T and Q operators. But it fails the unchanged recurrence at l=4: its residual there is -i p_2. Since kappa_2=1/5, delta_2=2i Im(q_2)!=0 and d_2!=0, p_2!=0. The fresh interval test verifies this independently. Thus epsilon!=0 is not another admissible actual first field, much less a physical obstacle counterexample.

The first unsupported application would be:
"At most one free-head value is exceptional; therefore the forced value epsilon=0 is not exceptional."
No probabilistic or genericity argument justifies that line. The actual tail can contribute precisely the negative of the response singularity. The theorem prohibits deleting a low head contribution but does not prohibit cancellation by the complete actual tail.

It is also invalid to treat a small fixed delta as making index 2 disappear: every allowed cutoff eventually contains it, and its response already has size K N^3 b^N.

## Reproduction and scope

AUDIT.md proves the exact actual input, comparison and Q dependencies. new_exact_tests_v2.py checks the constant sign by integer intervals and the finite algebra; its failed predecessor and both logs are retained. Neither these finite tests nor the response asymptotic computes the value of Psi^0 at the forced head. No claimed lower for Psi^[N,delta] itself, QTAIL verdict, or physical endpoint follows.

