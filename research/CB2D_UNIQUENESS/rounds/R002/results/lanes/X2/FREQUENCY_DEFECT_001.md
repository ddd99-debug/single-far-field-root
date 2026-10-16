# X2: full-cell source pairing and the positive frequency-derivative defect

RH_MODE = RETHLAS_ONLY. Round R002, author X2. This is an exact global diagnostic for the complete nonnested switching system. It is not X2 exclusion, has not received independent audit, and is NOT_COVERED by the whole-problem verifier.

## 1. Statement, hypotheses, and dependencies

Assume exactly the original fixed k>0, d in S1, coefficient-one p=exp(ik d dot x), two original smooth Jordan obstacles D_1,D_2, and equality of their complete complex far fields. Use the R001 complete-cell reduction, including its finite exposed graph, filled Lipschitz Jordan envelope Omega, common unbounded fluid E, and complete active sets Q_j=Omega minus cl(D_j). No equality is assigned to hidden common fluid H=(G_1 intersect G_2) minus E.

Let U_* be the actual field on E, equivalently the sound-soft scattering field of the derived Lipschitz envelope Omega at this k. Write F for its common far field and q_*=partial_nu* U_* on the whole envelope. The original normalization is retained:
s(r theta)=exp(i pi/4) exp(ikr) F(theta)/sqrt(8 pi k r)+O(r^(-3/2)).
The envelope is a derived test object and is not substituted for either original obstacle.

For mathematical differentiation only, keep each of the three geometries fixed and denote its scattering solution at wave number kappa by U_j(kappa), U_*(kappa), with coefficient-one p_kappa=exp(i kappa d dot x). No equality at kappa different from k is assumed or measured. Define
G_j(theta)=partial_kappa(F_j(theta;kappa)-F_*(theta;kappa)) at kappa=k.

Then the exact identity is

G_j(d) - (i/(4 pi)) integral_S1 G_j(theta) conjugate(F(theta)) dtheta
    = 2 k integral_Qj |U_j(x)|^2 dx.                                      (1)

Each right side is strictly positive in the nonnested branch. Every hidden component is included in Q_j with its own actual U_j. Thus G_j is nonzero, but this does not contradict equality F_j(k)=F_*(k).

Dependencies: original exterior uniqueness/regularity, the R001 complete-cell/envelope reduction, the actual source normalization, weak Green identities, and the elementary local parameter-dependence argument supplied in section 2. No retrieved paper theorem is imported. Native theorem-search returns are saved in raw/search_003.json; they did not supply an applicable theorem. This is a direct author derivation, not a novelty claim.

## 2. Parameter differentiation is legitimate and adds no measured data

For any fixed one of the three obstacles K, choose one physical circle C_R(o) strictly enclosing Omega. On A_K=B_R(o) minus cl(K), use X_K={u in H1(A_K): trace_K u=0}. Its outgoing variational operator is

a_kappa(u,v)=integral_AK (grad u dot grad conjugate(v)-kappa^2 u conjugate(v))
             - <Lambda_out(kappa) trace_C u, trace_C v>.

The right side is the actual b(kappa)=(partial_r-Lambda_out(kappa))p_kappa. On all signed Fourier modes,
b_m(kappa)=-2i exp(i kappa d dot o) i^m exp(-im alpha)
          /(pi R H_m^(1)(kappa R)).
Both the recurrence and the amplitude anchor remain present.

The circular DtN eigenvalues are kappa H_m^(1)'(kappa R)/H_m^(1)(kappa R). They are analytic in one complex neighborhood of the chosen positive k as operators H^(1/2) to H^(-1/2): finitely many denominators are nonzero by the real-axis J/Y Wronskian, and the uniform large-|m| expansion gives -|m|/R+O(1/|m|), locally uniformly in kappa. The latter principal part also proves the Garding/Fredholm property. More explicitly, after adding a positive L2 term, the gradient form and positive high-mode boundary form are coercive; the volume L2 and lower-order trace terms are compact by the bounded-domain and boundary compact embeddings. Thus the operator is Fredholm of index zero.

Its nullspace at real k is zero: imaginary part gives zero outgoing flux on C_R, then the outgoing Fourier-Hankel expansion gives a zero exterior field; unique continuation supplies zero on A_K. Consequently A_k:X_K to X_K* has a bounded inverse. For kappa sufficiently close to k, A_kappa inverse is given by the norm-convergent Neumann series based at A_k. Since b(kappa) is analytic, U_K(kappa) is analytic in local H1. Smooth original-wall regularity gives the differentiated traces used below; for the envelope only its H1 trace is needed. The exterior Fourier-Hankel expansion then gives the differentiated far field in C-infinity(S1).

This argument does not remove any interior Dirichlet eigenspace. Invertibility is that of the outgoing exterior problem only. Differentiation is a mathematical diagnostic; the fixed-frequency premise does not determine any G_j.

## 3. The derivative difference is outgoing on E

Put z_j=partial_kappa U_j(kappa)|_k and z_*=partial_kappa U_*(kappa)|_k. Differentiating the local PDE gives
L z_j=-2k U_j, L z_*=-2k U_*, L=Delta+k^2.
On E, U_j=U_*, so v_j=z_j-z_* satisfies L v_j=0.

Outside the enclosing circle, write the scattered difference as a full outgoing Hankel series at kappa. Every coefficient of the undifferentiated difference is zero at k. Hence the terms obtained by differentiating the Hankel functions themselves vanish at k, leaving an outgoing series for v_j. The incident derivatives also cancel exactly. Its far field, in the original normalization, is G_j. This justifies outgoingness without incorrectly declaring an individual frequency derivative of a scattered field outgoing.

On every original Gamma_j, z_j=0 because the boundary is fixed. On the envelope, z_*=0.

## 4. Complete-cell Green identity

Let V be any complete component of Q_j and phi=U_j|_V. It has zero Dirichlet trace on its whole boundary and satisfies L phi=0. Its own original-wall boundary has z_j=0. On the remaining envelope arcs, the outward normal of V is nu_*, and partial_nu phi=q_* by actual E-side equality and smooth traces.

Green's identity gives

integral_V (conjugate(phi) L z_j-z_j L conjugate(phi))
 = integral_boundaryV (conjugate(phi) partial_nu z_j
                       -z_j partial_nu conjugate(phi))
 = -2k integral_V |phi|^2.

Since phi=0 on the boundary, this becomes

integral_boundaryV z_j partial_nu conjugate(phi)
      =2k integral_V |phi|^2.

The original-wall contribution vanishes. On the envelope contribution z_j=v_j because z_*=0. Summing all complete components, and observing that v_j=0 on the envelope arcs belonging to Gamma_j, yields

integral_boundaryOmega v_j conjugate(q_*) ds
       =2k integral_Qj |U_j|^2.                                          (2)

Finite switching vertices have measure zero; weak Green identities on the complete Lipschitz cells avoid point sources. Actual fields and their original-wall derivatives are bounded there, so deleting small vertex neighborhoods gives the same limit. Hidden intersections are not boundaries of the Q_j decomposition and require no finiteness assumption.

## 5. Exact exterior source pairing and its normalization

For any outgoing v solving L v=0 on E, with far field G in the original normalization, Green's identity between v and conjugate(U_*) on E intersect B_R gives

integral_boundaryOmega v conjugate(q_*) ds
 = -integral_CR (partial_r v conjugate(U_*)
                -v partial_r conjugate(U_*)) ds.                         (3)

The material-to-fluid normal on boundaryOmega is opposite to the exterior-domain inner normal, which explains this sign.

The circular Wronskians evaluate the outer integral exactly. With circle center zero for notation, write
p=sum_m i^m exp(-im alpha) J_m(kr) exp(im theta),
v=sum_m c_m H_m^(1)(kr) exp(im theta),
s_*=sum_m a_m H_m^(1)(kr) exp(im theta).
The far fields are
G(theta)=-4i sum_m c_m exp(-im pi/2) exp(im theta),
F(theta)=-4i sum_m a_m exp(-im pi/2) exp(im theta).

The J/H Wronskian gives
integral_CR (partial_r v conjugate(p)-v partial_r conjugate(p))=-G(d).
The H^(1)/H^(2) Wronskian gives
integral_CR (partial_r v conjugate(s_*)-v partial_r conjugate(s_*))
    =(i/(4 pi)) integral_S1 G conjugate(F).

These formulas retain all signed integers. For a general physical center o, the incident factor exp(ik d dot o) and the corresponding translated far-field factor cancel at theta=d; the result is unchanged. Therefore

integral_boundaryOmega v conjugate(q_*) ds
      =G(d)-(i/(4 pi)) integral_S1 G conjugate(F).                         (4)

Insert v=v_j and (2) to prove (1). The coefficient of G(d) is exactly one because the incident coefficient is exactly one.

## 6. Hidden-fluid bookkeeping and the first failed implication

Define M_j=integral_Qj |U_j|^2 and G_12=partial_kappa(F_1-F_2)|_k. Subtraction gives

G_12(d)-(i/(4 pi)) integral G_12 conjugate(F)=2k(M_1-M_2).                 (5)

There is no positive sign in (5). In detail,
M_1-M_2=integral_(Q1 minus Q2)|U_1|^2
        -integral_(Q2 minus Q1)|U_2|^2
        +integral_H(|U_1|^2-|U_2|^2).
Neither hidden field is replaced by the other.

If h=W_1-W_2 and a_j=W_j-W_* are the complete-cell zero extensions, then
||h||_2^2=M_1+M_2-2 Re integral_H U_1 conjugate(U_2).
In particular M_1-M_2 is not ||h||_2^2.

The first false inference would be:
F_j(k)=F_*(k), therefore G_j=0.
Equality at one frequency gives no such derivative equality. The positive cell mass instead proves that equality with the envelope separates to first order in this particular source pairing.

The ordinary optical theorem is Im F(d)=||F||_2^2/(8 pi). Differentiating its two sides for the two fixed geometries and subtracting at their common value gives
Im G_j(d)=(1/(4 pi)) Re integral G_j conjugate(F).
This is exactly the statement that the left side of (1) is real. Thus (1) is compatible with, rather than contradictory to, the optical theorem.

## 7. Scope, next attack, and reproduction

This is a whole-graph formula, with all complete cells, all original walls, all hidden fields and resonant kernels retained. It does not exclude any nonnested graph. It identifies where a natural positive source-specific quantity lives: an unmeasured derivative, not the measured value F(k).

The next concrete attack is to seek a fixed-k Cauchy compatibility that constrains this derivative pairing using the simultaneous two-wall gluing. A derivative sign by itself is insufficient. Any attempted closure must either derive that additional constraint from the original one-frequency source or abandon the derivative route.

Reproduction: check the finite-circle Wronskians, differentiate the fixed-geometry outgoing problem without treating individual derivatives as outgoing, apply Green on complete Q_j, and retain the hidden overlap terms in (5). No numerical certificate, physical same-data optimization, auxiliary measured illumination, independent audit, or whole-problem verification is claimed.

## 8. Fixed-k dilation realization and diagnostic closure

The derivative defect in (1) has an equivalent fixed-k formulation. Define
r_K=partial_kappa U_K(kappa)|_k-(x dot grad U_K)/k
for K=D_1,D_2,Omega, using the original fixed coordinate origin. The commutator
L(x dot grad U_K)=-2k^2 U_K
gives L r_K=0. The incident terms cancel because
partial_kappa p_kappa|_k=(x dot grad p)/k.
The leading differentiated outgoing radial term cancels as well; equivalently, the full Hankel series shows r_K is outgoing and has far field partial_kappa F_K|_k. Its Dirichlet trace is
r_K=-(x dot nu_K)q_K/k.

Applying the source pairing (4) for this one geometry gives

partial_kappa F_K(d)|_k
 -(i/(4 pi)) integral partial_kappa F_K|_k conjugate(F_K)
 =-(1/k) integral_GammaK (x dot nu_K)|q_K|^2.                            (6)

At the common F, subtracting (6) for K=D_j and Omega gives exactly
integral_boundaryOmega (x dot nu_*)|q_*|^2
 -integral_Gammaj (x dot nu_j)|q_j|^2
 =2k^2 M_j.                                                            (7)

Equation (7) is the complete-cell Rellich dilation identity. It can also be proved without differentiation: on each V use
div(2 Re((x dot grad conjugate(phi)) grad phi)
     -x(|grad phi|^2-k^2|phi|^2))=2k^2|phi|^2
in dimension two, and use phi=0 on the full cell boundary. The outward normal changes sign on the original-wall portions and agrees with nu_* on envelope portions. Summation gives (7).

Thus the positive frequency derivative formula is a correct source-specific normalization of the dilation stress transfer, not an independent mechanism that closes X2. It reveals no conflict between the two original walls. Applying it to D_1 and D_2 merely produces the signed difference M_1-M_2, with its hidden terms intact. This route would need a new constraint on the actual fixed-k dilation auxiliary fields; radiation and Green identities alone are exhausted here.

## 9. Exact fixed-k stress test of the proposed sign obstruction

The functional in (4), L_F(G)=G(d)-(i/(4 pi)) integral G conjugate(F), is not forced to be zero or nonpositive for outgoing mathematical tests by the coefficient-one source. In fact it takes every complex value.

To see this using the same actual envelope and source, q_* is nonzero: otherwise U_* has zero Cauchy data and hence vanishes on E, contradicting its fixed incident term. On the finite piecewise smooth envelope, q_* is piecewise smooth with bounded one-sided tangential derivatives, and at every switch q_*=0. Thus it is a continuous piecewise H1 function of arclength, hence belongs to H^(1/2)(boundaryOmega). Set N=integral |q_*|^2>0. Given any c in C, solve the standard outgoing exterior Dirichlet problem with boundary data f=c q_*/N. Its unique solution v_c is a mathematical test, and (4) gives

L_F(G_c)=integral f conjugate(q_*)=c.

This construction does not choose any complete-cell field or any actual obstacle density freely and does not realize a same-data pair. It only refutes a would-be intermediate claim that the original fixed source or outgoingness itself forbids the positive value 2k M_j. The actual derivative trace v_j remains constrained by the complete-cell Cauchy problem; a successful proof must use that additional coupling.

Terminal verdict: CHECKPOINT.
