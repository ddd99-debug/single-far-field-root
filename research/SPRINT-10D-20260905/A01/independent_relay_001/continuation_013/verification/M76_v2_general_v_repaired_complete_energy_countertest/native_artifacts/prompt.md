Run_id: 20260909T081842Z_9d286852dec5. Statement: # Exact countertest of the imaginary-translation energy bridge

Device A; bounded follow-up. Required preset Astra / ultra, inherited orchestration, backend not independently attested here. No native verifier, Device B, recursive team, Goal, Git, publishing, or installation. The frozen M74 packet was not modified.

## Assigned strict-hemisphere question

Fix k>0. For a nonzero distribution g on S^2 with supp(g) contained in {omega dot v>=a>0}, write

    W(x)=g(exp(i k x dot omega)),
    W_t(x)=W(x+i t v),
    H(t)=integral_Omega |W_t(x)|^2 dx.

In this general assertion v is a real vector with no unit normalization, and partial_v means v dot grad. The support hypothesis forces v!=0. Constants in the estimates may depend on this fixed v.

If W is zero on the whole boundary of a nonempty bounded smooth Omega, then the exact implications below hold:

    H'(0)=0,
    H''(0)=4 integral_Omega |partial_v W|^2 dx >0,
    H(t)<=C(1+k t)^{2m} exp(-2 k a t),   t>=0,

where m is a finite distributional order. The exponential estimate retains the exact a, not a weakened smaller cap parameter. Thus H must have a later maximum. Whether the whole zero-boundary hypothesis yields an additional contradiction remains unresolved here.

## Actual spherical-spectrum Helmholtz field defeating the scalar-energy shortcut

Let e_1,e_2,e_3 be the coordinate unit vectors, and take

    g=6 delta_{e_1}-8 delta_{e_2}+3 delta_{e_3},
    W(x)=6 exp(i k x_1)-8 exp(i k x_2)+3 exp(i k x_3),
    v=(1,2,3)/sqrt(14), beta=k/sqrt(14), gamma=191/192.

This is a finite complex measure with supp(g) in {omega dot v>=1/sqrt(14)}. Let z_0 be the unique solution in (1/5,1/4) of

    3(sin z-z cos z)/z^3 = gamma,

and set Omega=B_{z_0/(k sqrt(2))}(0), V=|Omega|. This gives a nonempty bounded analytic domain at the original fixed k.

For its actual energy H, with y=exp(-beta t),

    H(t)/V = 36 y^2 -(191/2)y^3 +(1597/16)y^4 -(191/4)y^5 +9 y^6,
    H(0)=(25/16)V,
    H'(0)=0,
    integral_Omega |partial_v W|^2 dx=(47/16)beta^2 V,
    H''(0)=(47/4)beta^2 V=4 integral_Omega |partial_v W|^2 dx>0.

Moreover

    H'(t)=(beta V/4)y^2(1-y)Q(y),
    Q(y)=216y^3-739y^2+858y-288.

The polynomial Q is strictly increasing, with exactly one zero y_* in (1/2,3/5). Therefore H strictly increases on 0<t<t_* and strictly decreases on t>t_*, where t_*=beta^{-1} log(1/y_*)>0. At t_* its second derivative is strictly negative, so log H is not convex there. Finally H(t) tends exponentially to zero.

This field satisfies all displayed scalar-energy properties, including the exact second-derivative energy identity. It is not a counterexample to the whole-boundary strict-hemisphere question. In particular at x=R(1,1,1)/sqrt(3) on the sphere, W(x)=exp(i k R/sqrt(3)) is nonzero. More strongly, this field has no bounded complete zero boundary anywhere, since translation in direction (1,1,1) changes it only by a nonzero phase factor.

## Strengthening: the test domain can have a multiple Dirichlet eigenvalue k^2

Let r_1 be the unique root of sin r-r cos r=0 in (pi,3pi/2), set R=r_1/k, delta=z_0/r_1, and define

    b=sqrt(1-delta^2/3),
    h=delta b/(2 sqrt(delta^2+b^2)),
    omega_1=(delta/sqrt(3),0,b),
    omega_2=(-delta/(2sqrt(3)),delta/2,b),
    omega_3=(-delta/(2sqrt(3)),-delta/2,b),
    v=(-sqrt(3)h/delta,-h/delta,2h/b), beta=k h.

Here 0<delta<1/12, all omega_j and v are unit vectors, and omega_j dot v=jh>0. Use the same coefficients (6,-8,3) on these directions, and Omega=B_R(0). Every pairwise direction distance is delta, so its actual ball Gram coefficient remains gamma=191/192. All formulas for H/V, H', H''(0), derivative energy, and the unique positive-time maximum above hold verbatim with this beta and V.

The three entire functions partial_{x_j}[sin(k|x|)/(k|x|)] are independent Dirichlet eigenfunctions on this ball at k^2. Thus that eigenvalue has multiplicity at least three. Nevertheless the test field has W(R e_3)=exp(i k b R) nonzero. Translation along e_3 changes it by a phase, so again it has no bounded complete zero boundary. This strengthens the intermediate countertest without asserting that its own restriction belongs to the Dirichlet eigenspace.

## Precise outcome

The implication

    Helmholtz + strict hemisphere spectrum + initial H identities + decay
    => no later maximum (or log-convexity)

is false, even for three atoms and a smooth ball. Any successful strict-case proof must use additional information from the whole zero boundary; the finite initial identities do not retain that information. The exact all-t identity

    H''(t)=4 integral_Omega |partial_v W_t|^2 dx
            -2 Re integral_{partial Omega} (v dot n) conjugate(W_t) partial_v W_t dS

exhibits the missing boundary term. Its value at t=0 does not control its later sign. The original fixed-plane obstacle problem and its physical entire-extension gap are unchanged by this follow-up.
. Proof:
# Complete derivations for the imaginary-translation follow-up

## 1. Entire fields, differentiation, and exact distributional decay

Distributions act complex-linearly. On compact S^2 every distribution g has finite order m: its action is bounded by a constant times a fixed finite collection of derivatives up to m of the test function. Consequently

    W_t(x)=g(exp(i k x dot omega-k t s(omega))), s(omega)=omega dot v,

is defined for all real x,t and is entire in the complex spatial variables. Differentiation in x or t passes under g. In particular

    partial_t W_t=i partial_v W_t,
    partial_t^2 W_t=-partial_v^2 W_t,
    (Delta+k^2)W_t=0.                                     (1)

Assume supp(g) is contained in {s>=a>0}. Since g is nonzero, its support is nonempty; s(omega)<=|v| on S^2 therefore gives a<=|v| and v!=0. No unit normalization of v is assumed, and partial_v means v dot grad. A fixed cutoff would unnecessarily weaken a in an elementary estimate, so use a t-dependent cutoff. Choose a fixed smooth chi on R, zero on (-infinity,0] and one on [1,infinity), and put

    chi_t(omega)=chi((1+k t)(s(omega)-a)+2), t>=0.

It equals one on an open neighborhood of supp(g), since it is one whenever s>=a-1/(1+k t). It is supported where s>=a-2/(1+k t). Therefore g of the plane exponential equals g of chi_t times that exponential. On this latter support the exponential magnitude is bounded by

    exp(-k t(a-2/(1+k t))) <= e^2 exp(-k a t).

Derivatives of chi_t of order j cost at most C_j(1+k t)^j. On a fixed bounded spatial set, derivatives of the exponential of order ell cost at most C_ell(1+k t)^ell times its magnitude. These constants may depend on the fixed vector v; they are independent of t. Applying the order-m distribution estimate and the Leibniz rule proves

    sup_{x in closure(Omega)} |W_t(x)|
        <= C (1+k t)^m exp(-k a t).                       (2)

The same estimate, with changed C, holds after any fixed number of x derivatives, because their extra angular factors are smooth and bounded with all needed derivatives. Thus

    H(t)<=C (1+k t)^{2m} exp(-2k a t) ->0.                (3)

This proof uses the definition of finite order and an explicit cutoff, rather than assuming a measure estimate for a general distribution or dropping the exact support threshold.

Fourier injectivity for compactly supported distributions implies that a nonzero g gives a nonzero entire W. Multiplication of g by exp(-k t s) is invertible, so W_t is nonzero for every t. By analytic continuation it cannot vanish on all of a nonempty open Omega. Hence H(t)>0 for all real t. All following derivatives under the volume integral are justified by entire smoothness on bounded sets.

## 2. The derivatives under the whole-boundary hypothesis

Define the real current vector J_t=Im(conjugate(W_t) grad W_t). Equation (1) gives

    div J_t=Im(|grad W_t|^2+conjugate(W_t)Delta W_t)=0.

From (1),

    H'(t)=-2 integral_Omega J_t dot v dx
          =-2 integral_{partial Omega} (x dot v) J_t dot n dS.       (4)

The second equality is the divergence theorem applied to (x dot v)J_t. If W_0 is zero on the entire boundary, then J_0 is zero there and (4) gives H'(0)=0. This is not obtained by erroneously identifying the imaginary and real parts of integral conjugate(W)partial_v W.

For completeness, the same conclusion follows from the Dirichlet commutator. Multiplication of W by x dot v preserves zero boundary trace, and

    -Delta((x dot v)W)=k^2(x dot v)W-2partial_v W.

Green's identity against W gives integral_Omega conjugate(W)partial_v W=0. No eigenvalue simplicity is required.

Differentiating H twice, then integrating once by parts in direction v, gives the exact identity for every t:

    H''(t)=2 integral_Omega |partial_v W_t|^2 dx
            -2 Re integral_Omega conjugate(W_t)partial_v^2 W_t dx
           =4 integral_Omega |partial_v W_t|^2 dx
            -2 Re integral_{partial Omega} (v dot n)
                    conjugate(W_t)partial_v W_t dS.         (5)

At t=0 a whole zero boundary removes the boundary term, yielding the specified formula. Its right-hand energy is strictly positive under the nonzero strict-hemisphere assumption. Otherwise partial_v W would vanish in Omega and hence everywhere; Fourier injectivity would give s g=0. Since s>=a>0 on supp(g), multiply by a smooth reciprocal of s near that support to obtain g=0, a contradiction.

Thus the initial properties and decay posited in the follow-up are all valid necessary conditions. They themselves imply that H first increases and has a later maximum: positive H''(0) gives H'>0 for a short interval, while H tends to zero below its positive initial value. A continuous positive H attains a maximum after that interval on a sufficiently large compact time interval. What is absent is a theorem making such a maximum inconsistent with the whole-boundary condition. Formula (5) displays the all-t boundary term which cannot simply be discarded after t=0.

## 3. A smooth ball with an exact common plane-wave Gram coefficient

For a radius R>0 and any vector xi, the normalized Fourier integral of the ball is

    (1/|B_R|) integral_{B_R} exp(i xi dot x) dx = C(R|xi|),
    C(z)=3(sin z-z cos z)/z^3, C(0)=1.                     (6)

One direct derivation aligns xi with the third axis, uses cross-sectional area pi(R^2-x_3^2), and substitutes u=x_3/R. This gives

    C(z)=(3/4) integral_{-1}^1 (1-u^2)cos(z u)du.           (7)

Elementary integration evaluates this as (6). Differentiating (7) shows

    C'(z)=-(3/2) integral_0^1 u(1-u^2)sin(z u)du<0,

for 0<z<1/4. Thus C is strictly decreasing there. Taylor inequalities for cosine on this interval give

    1-z^2/10 <= C(z) <= 1-z^2/10+z^4/280.                 (8)

The constants follow from integrating u^2 and u^4 against the density (3/4)(1-u^2) on [-1,1]. At the endpoints,

    C(1/5)>=249/250>191/192,
    C(1/4)<=1-1/160+1/71680<191/192.                       (9)

Continuity and strict monotonicity give a unique z_0 in (1/5,1/4) with C(z_0)=gamma=191/192. This is an exact definition with rigorous rational brackets, not a floating-point root substituted into a formula.

Set R=z_0/(k sqrt(2)) and Omega=B_R(0). Distinct coordinate directions obey |e_i-e_j|=sqrt(2), so (6) gives

    (1/V) integral_Omega exp(i k(e_i-e_j) dot x)dx
       =1 if i=j, and gamma if i is not j.                (10)

The 3 by 3 Gram matrix is (1-gamma)I+gamma 11^T, which is strictly positive definite. The domain is a nonempty bounded analytic ball with connected exterior.

## 4. The actual finite spherical-spectrum field and its energy

Choose g, W and v as in STATEMENT.md. All three frequencies have magnitude k. Their directional projections are 1/sqrt(14), 2/sqrt(14), 3/sqrt(14), proving strict-hemisphere support. Let beta=k/sqrt(14), y=exp(-beta t), and c=(6,-8,3). Then

    W_t(x)=6y exp(i k x_1)-8y^2 exp(i k x_2)+3y^3 exp(i k x_3).

By the actual volume integrals (10),

    H(t)/V=(1-gamma)(36y^2+64y^4+9y^6)
                   +gamma(6y-8y^2+3y^3)^2                (11)
           =36y^2-(191/2)y^3+(1597/16)y^4-(191/4)y^5+9y^6.

This energy is strictly positive for y>0 and tends to zero as t tends to infinity, with leading term 36V exp(-2beta t).

The coefficient choices are explained by the exact signed moments

    sum c_j=1, sum j c_j=-1, sum j^2 c_j=1,
    sum j c_j^2=191, sum j^2 c_j^2=373.                   (12)

The first three equalities cancel the weighted off-diagonal term in H''(0)-4||partial_v W||^2. The choice gamma=191/192 cancels H'(0). Directly from (10)-(12),

    H(0)/V=(109+191)/192=25/16,
    H'(0)/(-2beta V)=(191-191)/192=0,
    ||partial_v W||_{L2(Omega)}^2/(beta^2 V)
        =(373+191)/192=47/16.                             (13)

Differentiating (11) using dy/dt=-beta y gives

    H'(t)=(beta V/4)y^2(1-y)Q(y),
    Q(y)=216y^3-739y^2+858y-288.                           (14)

Since Q(1)=47, equation (14) gives H''(0)=(47/4)beta^2 V, exactly four times the energy in (13). This verifies the full second-derivative identity, rather than merely a positive second derivative.

## 5. A unique later maximum and failure of the candidate log-convexity shortcut

The derivative Q'(y)=648y^2-1478y+858 has positive leading coefficient and negative discriminant

    1478^2-4*648*858=-39452<0.

Hence Q is strictly increasing on all of R. Moreover

    Q(1/2)=-67/4<0, Q(3/5)=927/125>0.

It has one root y_* in (1/2,3/5). For t>0, y decreases from one to zero and the other factors in (14) are positive. Therefore H' is positive before t_*=beta^{-1}log(1/y_*) and negative after it. This is its unique maximum on t>0. At that maximum,

    H''(t_*)=-(beta^2 V/4)y_*^3(1-y_*)Q'(y_*)<0.           (15)

Since H>0 and H'=0 there, (log H)''(t_*)=H''(t_*)/H(t_*)<0. Thus neither a no-later-maximum rule nor log-convexity holds for this class of actual restricted Helmholtz energies, even when the exact displayed initial energy identities hold.

The later boundary term in (5) can also be tracked exactly. Applying (10) to both sides, or grouping by the three pairwise projection differences, gives

    H''(t)-4||partial_v W_t||_{L2(Omega)}^2
      =-48 gamma beta^2 V y^3(1-y)(2-y).                  (16)

It is zero at t=0 but negative for every t>0. Thus the missing real boundary integral in (5) is positive for all those t and eventually allows the maximum. Vanishing of that boundary integral at t=0 does not mean the boundary trace itself vanishes.

## 6. Precisely which hypothesis is absent

For x=R(1,1,1)/sqrt(3), all three plane-wave phases coincide and their coefficients sum to one. Consequently W(x)=exp(i k R/sqrt(3)) is nonzero at this explicit point of partial Omega. Hence the example does not satisfy the whole-boundary Dirichlet assumption.

In fact with w=(1,1,1)/sqrt(3),

    W(x+r w)=exp(i k r/sqrt(3))W(x).

If this field vanished on the entire boundary of any bounded nonempty open domain, a line through each interior point parallel to w would have finite endpoints on that boundary. The displayed invariance would then force W to be zero at every interior point, contradicting analyticity and the nonzero field. The example therefore cannot be quietly converted to a genuine strict-hemisphere counterexample by changing the test domain.

It refutes precisely the bridge which uses only the Helmholtz equation, strict-hemisphere support, decay, and the displayed finite initial identities. It does not refute an as-yet-unproved additional identity relying on full boundary trace information. Equations (4)-(5) are the stronger all-t identities actually established here; their boundary terms remain uncontrolled by a zero trace only at t=0. The strict-hemisphere whole-boundary problem, and the original physical fixed-incidence inverse problem, remain unresolved by this bounded follow-up.

## 7. Why neither angular log-convexity nor an eigenspace matrix evolution transfers

For comparison, a diagonal angular norm J(t)=sum b_j exp(-2lambda_j t), with b_j>=0, does satisfy log-convexity: writing w_j=b_j exp(-2lambda_j t),

    J''J-(J')^2=4[(sum lambda_j^2 w_j)(sum w_j)-(sum lambda_j w_j)^2]>=0

by Cauchy-Schwarz. This elementary fact is not a theorem about H. The actual ball Gram matrix is G=(1-gamma)I+gamma 11^T, and it does not commute with M=diag(beta,2beta,3beta). Therefore M is not self-adjoint for the spatial Gram inner product, and the diagonal proof does not transfer. Formula (15) refutes that transfer directly.

Nor does the finite dimension of a Dirichlet eigenspace put W_t inside it for t away from zero. A useful elementary obstruction is the following, for the nonzero v forced by the support hypothesis. A nonzero entire Helmholtz solution W cannot have both W=0 and partial_v W=0 on the whole boundary of a nonempty bounded smooth domain. Choose a boundary point at which x dot v attains its maximum over the closure. Its outward unit normal is v/|v|, so v dot n=|v|>0; in a boundary neighborhood, v dot n is therefore nonzero. Since the trace of W is zero, its tangential derivatives there are zero and partial_v W=(v dot n)partial_n W. The second assumed trace then gives zero normal derivative on that open patch as well. Zero Cauchy data force W=0: extending it by zero across this patch gives a distributional Helmholtz solution, since both jump terms vanish; local elliptic regularity and analyticity continue the zero from the exterior side to the interior, and then to the entire field. This contradicts the nonzero assumption.

Consequently, if imaginary translation kept W_t in the original Dirichlet eigenspace for an interval around zero, differentiating the boundary trace at zero would produce precisely the impossible pair of zero traces above. The zero compression of momentum at t=0 cannot be exponentiated as though the translated fields remained in that eigenspace. This argument uses only the smooth boundary, boundedness and standard local elliptic analyticity; it is a domain-of-operator check, not an additional solution of the strict-hemisphere question.

## 8. The same countertest on a genuinely multiple-eigenvalue ball

This final strengthening changes the directions and the radius together, keeping the exact Gram coefficient and the scalar-energy polynomial. It retains the additional necessary fact that k^2 is a multiple Dirichlet eigenvalue of the test domain, while still explicitly failing the whole zero trace of the test field itself.

Let F(r)=sin r-r cos r. On (pi,3pi/2) its derivative is r sin r<0, while F(pi)=pi>0 and F(3pi/2)=-1<0. There is therefore exactly one root r_1 in this interval. Put R=r_1/k and Omega=B_R(0).

The entire radial Helmholtz field J(k|x|)=sin(k|x|)/(k|x|) has derivative J'(r_1)=0, because J'(r)=-F(r)/r^2. Hence the three fields

    u_j(x)=partial_{x_j} J(k|x|), j=1,2,3,

solve (Delta+k^2)u_j=0 and vanish on all of partial Omega. They are independent, as their expansions at zero are u_j(x)=-(k^2/3)x_j+O(|x|^3). They are smooth, nonzero Dirichlet eigenfunctions, so the eigenspace has dimension at least three. No assertion of its exact dimension is needed.

Retain the exact z_0 of section 3, and let delta=z_0/r_1. Since z_0<1/4 and r_1>pi>3, one has 0<delta<1/12. Define b,h, the three directions and v by the strengthening formulas in STATEMENT.md. Then b>0, h>0, and

    h^2=delta^2 b^2/[4(delta^2+b^2)]
       =delta^2(3-delta^2)/(12+8delta^2).                  (17)

Each omega_j has squared norm delta^2/3+b^2=1. Their mutual squared distances are delta^2. The chosen v is exactly unit, since

    |v|^2=4h^2/delta^2+4h^2/b^2=1.                       (18)

Direct dot products give

    omega_1 dot v=-h+2h=h,
    omega_2 dot v=h/2-h/2+2h=2h,
    omega_3 dot v=h/2+h/2+2h=3h.                          (19)

Thus the three-atom g with the same coefficients has strict-hemisphere support with a=h>0. For a preassigned unit direction of imaginary translation, rotate the entire construction orthogonally to send this v to that direction; the ball, pairwise distances and all dot-product calculations are unchanged.

Since k R delta=r_1 delta=z_0, equation (6) again gives exactly gamma for all off-diagonal ball Gram entries. With beta=k h and y=exp(-beta t), the field W_t is again the sum of its three fixed plane waves with coefficients 6y,-8y^2,3y^3. Therefore equations (11)-(16) hold without alteration, now with the larger V and the newly defined beta. In particular all initial scalar identities, the exact derivative energy, exponential decay and the unique later strict maximum are established in this actual multiple-eigenvalue ball.

Finally, all three omega_j have the same third component b. At the displayed boundary point R e_3 their phases agree, and the coefficients sum to one:

    W(R e_3)=exp(i k b R) !=0.                            (20)

For every x and real r, W(x+r e_3)=exp(i k b r)W(x). The line-endpoint proof in section 6 therefore again excludes a whole bounded zero boundary for this particular field. Its restriction is not a Dirichlet eigenfunction despite k^2 being a multiple eigenvalue of the ball. This distinction is essential: the strengthening refutes a shortcut retaining spectral resonance and the scalar-energy conditions, not the original full-boundary hypothesis.


# Complete accompanying file: SOURCES_AND_PROVENANCE.md

```text
# Sources, execution, and verification boundaries

Version 2 preserves the full v1 candidate history. The controller's completed native run 20260909T075013Z_e3123c8a6ebb returned wrong for two general-v normalization errors and no gaps. Its verification.json, RESULT.md, statement_checks.json and FOUNDATIONS.md were read completely and are copied byte-for-byte under prior_native_report. The sequential report contains 82 deduction checks and records all 23 arithmetic checks passing. These are facts about v1, not a native verdict on v2. REPAIR_RECORD.md and REPAIR.diff identify all mathematical changes.

This is a fresh bounded follow-up to the parent-supplied imaginary-translation hypothesis. No new external log-convexity or finite-dimensional evolution theorem was accepted. The ball Fourier transform, signed moments, H derivatives, cubic factorization, cutoff estimate and matrix-inner-product comparison are derived fully in PROOF.md. The elementary angular log-convexity comparison is proved directly by Cauchy-Schwarz and is explicitly not transferred to H.

Standard background inputs are finite order of distributions on a compact manifold, injectivity of Fourier transformation on compactly supported distributions, elementary differentiation and integration by parts, and local elliptic regularity/analyticity for the constant-coefficient Helmholtz equation. The last is used only to exclude simultaneous whole Dirichlet traces of W and partial_v W. No literature-search failure is used as mathematical evidence.

The parent required Device A and Astra / ultra. This worker inherited its orchestration context; tool output here does not independently attest backend identity. No Device B, new native verifier, recursive agent, paid API, installation, upgrade, Goal, Git or publishing operation was used.

All v2 writes are confined to .runtime/c013_hemisphere_followup_v2 and continuation_013/hemisphere_followup_v2 below the authorized independent_relay_001 root. The former contains the working/frozen source packet, the latter its identical finalized mirror. The original followup directories and all original reports are read-only in this repair.

Existing runtime used for exact arithmetic:

    C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
    Python 3.12.14

check_exact_energy.py uses only fractions and elementary polynomial dictionaries. Its source and original final log are unchanged from v1. The v2 raw-byte rerun and comparison are retained separately. It does not numerically solve scattering, approximate the exact radius as proof, or verify the analytic theorem. A complete author normalization audit checked all eight proof sections.

The older frozen M74 statement/proof/manifest were read for hashes only and not modified. Hashes reported to the parent were:

    STATEMENT.md: 1D27150970391B44A192280C2750DA1BFB811F0371B156600BB4D41CAC49D9A1
    PROOF.md: 9B3431A9EE7269C52E3E1191B65ADE1A4EEB54F0404EAF3526D9FFB64F837597
    FREEZE_MANIFEST.json: 11257F5290A77BC91DFE808491A3D6FF31C7656ACEE7232FE9153CD2DFAB1218

The new manifest excludes itself and verification output to avoid self-reference. It freezes only this follow-up's files and is an integrity record, not a proof certificate.

```


# Complete accompanying file: check_exact_energy.py

```python
"""Exact arithmetic for a real three-plane-wave imaginary-translation test.

Only standard-library rational/polynomial operations. No numerical scattering,
approximate root identification, model call, or native proof verification.
"""
from fractions import Fraction as F

gamma = F(191, 192)
c = {1: F(6), 2: F(-8), 3: F(3)}

def add(a, b):
    d = dict(a)
    for n, v in b.items():
        d[n] = d.get(n, F(0)) + v
    return {n: v for n, v in d.items() if v}

def mul(a, b):
    d = {}
    for n, v in a.items():
        for m, w in b.items():
            d[n+m] = d.get(n+m, F(0)) + v*w
    return {n: v for n, v in d.items() if v}

def generator(a):
    # d/d(beta t), where y=exp(-beta t)
    return {n: -n*v for n, v in a.items() if n*v}

def value(a, y):
    return sum(v*y**n for n, v in a.items())

h = {}
energy = {}
for i, ci in c.items():
    for j, cj in c.items():
        gram = F(1) if i == j else gamma
        h[i+j] = h.get(i+j, F(0)) + ci*cj*gram
        energy[i+j] = energy.get(i+j, F(0)) + i*j*ci*cj*gram

q = {3:F(216), 2:F(-739), 1:F(858), 0:F(-288)}
hp = generator(h)
hpp = generator(hp)
expected_hp = mul({2:F(1,4),3:F(-1,4)}, q)
boundary_difference = add(hpp, {n:-4*v for n,v in energy.items()})
expected_boundary = mul({3:-48*gamma}, mul({0:F(1),1:F(-1)}, {0:F(2),1:F(-1)}))

checks = {
    "ball C(1/5) lower > gamma": F(249,250)>gamma,
    "ball C(1/4) upper < gamma": 1-F(1,160)+F(1,71680)<gamma,
    "H polynomial": h=={2:F(36),3:F(-191,2),4:F(1597,16),5:F(-191,4),6:F(9)},
    "H(0)/V = 25/16": value(h,F(1))==F(25,16),
    "H'(0) = 0": value(hp,F(1))==0,
    "energy/(beta^2 V) = 47/16": value(energy,F(1))==F(47,16),
    "H''(0)/(beta^2 V) = 47/4": value(hpp,F(1))==F(47,4),
    "H''(0) = 4 energy": value(hpp,F(1))==4*value(energy,F(1)),
    "exact H' factorization": hp==expected_hp,
    "exact boundary-term polynomial": boundary_difference==expected_boundary,
    "Q(1/2) = -67/4": value(q,F(1,2))==F(-67,4),
    "Q(3/5) = 927/125": value(q,F(3,5))==F(927,125),
    "Q(1) = 47": value(q,F(1))==47,
    "Q' discriminant = -39452": 1478**2-4*648*858 == -39452,
    "moment sum c = 1": sum(c.values())==1,
    "moment sum j*c = -1": sum(j*cj for j,cj in c.items())==-1,
    "moment sum j^2*c = 1": sum(j*j*cj for j,cj in c.items())==1,
    "diagonal first moment = 191": sum(j*cj*cj for j,cj in c.items())==191,
    "diagonal second moment = 373": sum(j*j*cj*cj for j,cj in c.items())==373,
    "equilateral direction transverse norm": F(1,12)+F(1,4)==F(1,3),
    "equilateral direction pair distance": F(3,4)+F(1,4)==1,
    "cleared v norm numerator equals denominator": add({0:F(3),1:F(-1)},{1:F(3)})=={0:F(3),1:F(2)},
    "three scaled directional projections": [F(-1)+2,F(1,2)-F(1,2)+2,F(1,2)+F(1,2)+2]==[1,2,3],
}
for name, ok in checks.items():
    print(f"{name}: {ok}")
assert all(checks.values())
print(f"All {len(checks)} exact arithmetic/polynomial checks succeeded.")
print("The ball does not have whole zero boundary; no strict-case proof or counterexample claimed.")

```


# Complete accompanying file: check_exact_energy.log.txt

```text
ball C(1/5) lower > gamma: True
ball C(1/4) upper < gamma: True
H polynomial: True
H(0)/V = 25/16: True
H'(0) = 0: True
energy/(beta^2 V) = 47/16: True
H''(0)/(beta^2 V) = 47/4: True
H''(0) = 4 energy: True
exact H' factorization: True
exact boundary-term polynomial: True
Q(1/2) = -67/4: True
Q(3/5) = 927/125: True
Q(1) = 47: True
Q' discriminant = -39452: True
moment sum c = 1: True
moment sum j*c = -1: True
moment sum j^2*c = 1: True
diagonal first moment = 191: True
diagonal second moment = 373: True
equilateral direction transverse norm: True
equilateral direction pair distance: True
cleared v norm numerator equals denominator: True
three scaled directional projections: True
All 23 exact arithmetic/polynomial checks succeeded.
The ball does not have whole zero boundary; no strict-case proof or counterexample claimed.

```


# Complete accompanying file: REPAIR_RECORD.md

```text
# V2 normalization repair record

## Trigger and scope

The actual completed native audit of v1, run 20260909T075013Z_e3123c8a6ebb, returned **wrong**: two errors, zero gaps, 82 sequential checks, and all 23 arithmetic assertions passed. The four requested report artifacts were read completely, including all sequential checks and all foundational sections. Their byte-for-byte copies are in prior_native_report. Their original and copied SHA256 values are recorded in repair_artifacts.json.

The author has not invoked another verifier. V2 is an author-repaired candidate awaiting the controller's complete fresh verification. The old wrong verdict remains attached to v1; it is not overwritten, omitted, or represented as a verdict on v2. M74, v1, and the source native-report directory are unmodified.

## Exact mathematical changes

1. General-v scope in STATEMENT.md is explicit: v is any fixed real vector, not assumed unit; partial_v=v dot grad; nonzero g and a>0 force v!=0. Constants may depend on fixed v. This clarifies the existing quantifiers rather than restricting them.
2. PROOF.md section 1 replaces a<=1 by a<=|v|, with the reason: a nonzero distribution has nonempty support and omega dot v<=|v| on S^2. The same paragraph records v!=0 and the unnormalized directional derivative convention.
3. Section 1 explicitly allows fixed-v dependence of the angular-derivative constants, while retaining independence from t. The cutoff, polynomial order and exact exponential threshold a are unchanged.
4. Section 7 uses the nonzero v already forced by the support hypothesis. At a maximizing boundary point the outward unit normal is v/|v| and v dot n=|v|>0. The remaining Cauchy-data argument is unchanged.

REPAIR.diff is the complete unified textual diff of STATEMENT.md and the entire eight-section PROOF.md against the frozen v1 files. repair_artifacts.json supplies the old/new byte hashes and line-ending counts, so the diff does not obscure byte provenance. No example, radius, direction, coefficient, beta, energy identity, root bracket, or conclusion was changed. The exact-check source is byte-identical to v1.

Accompanying RESULT.md, RESUME.md, ATTACK_LEDGER.md, AUTHOR_AUDIT.md and SOURCES_AND_PROVENANCE.md are updated only to identify the new v2 paths, the prior wrong verdict, and the repair/verification boundary. The freeze script lists the new repair and prior-report artifacts. REPAIR_RECORD.md, REPAIR.diff, check_repair.py, its log, repair_artifacts.json, and the separate raw rerun logs are new. These provenance changes are not hidden mathematical changes to the candidate.

## Full-proof normalization audit

| Location | Normalization dependency checked | V2 conclusion |
| --- | --- | --- |
| Statement/general hypotheses | No assumption | v may have any positive length; v=0 is excluded by the existing support premise. |
| Section 1/PDE | Unit length of omega, not v | Delta W=-k^2 W uses omega in S^2. partial_t=i partial_v remains valid for every real v. |
| Section 1/support bound | Upper bound for omega dot v | The correct maximum is |v|; a can exceed one. |
| Section 1/cutoff | Derivatives of s=omega dot v | Factors depending on |v| enter constants; total t-degree stays at most m. The exact exp(-ka t) estimate is unchanged. |
| Section 1/injectivity | Invertibility of s near support | Uses s>=a>0, with no unit-vector assumption. |
| Section 2/current and commutator | Directional derivative and x dot v | Identities are homogeneous in v and require no normalization. |
| Section 2/second derivative | Two occurrences of v | Both derivative energy and boundary term scale quadratically; the coefficient four is unchanged. |
| Section 3/ball Fourier integral | Arbitrary Fourier vector xi | Rotational invariance concerns xi/|xi| only when xi!=0; xi=0 is separately defined. No general-v assumption occurs. |
| Sections 4-5/first example | Explicit unit vector | v=(1,2,3)/sqrt(14) is actually unit; beta and all computations remain valid. |
| Section 6/phase direction | Explicit unit vector w | w=(1,1,1)/sqrt(3) is defined directly. It is not the unnormalized general v. |
| Section 7/diagonal comparison | Real lambda_j and positive norm | The scalar algebra is independent of normalization. Its spatial counterexample uses the explicit first-example v. |
| Section 7/boundary geometry | Outward unit normal | n=v/|v| and v dot n=|v|>0; continuity yields a nonzero factor on an open patch. |
| Section 7/noninvariance | Nonzero direction | Already follows from the support premise; no new hypothesis has been inserted. |
| Section 8/second example | Explicit construction and proof of unit norm | Equations (17)-(19) normalize v and give projections (h,2h,3h). No change is needed. |
| Section 8/rotation | Explicitly prescribed unit target | That stated special construction remains correct; it is not used to restrict the general theorem. |

No further hidden unit-v dependence was found in the complete proof.

## Independent scaling consistency check

Write L=|v|>0 and u=v/L. Without changing g or the spatial domain,

    W_v,t(x)=W_u,Lt(x), H_v(t)=H_u(Lt), partial_v=L partial_u.

The support threshold for u is a/L. Hence the unit-direction decay, if expressed in these variables, has exponential exp(-2k(a/L)(Lt))=exp(-2ka t). The polynomial factor (1+kLt)^{2m} is at most max(1,L)^{2m}(1+kt)^{2m}, absorbed into a fixed constant. H'_v=L H'_u and H''_v=L^2 H''_u. In the boundary term both v dot n and partial_v acquire L, giving the same L^2 scaling as the derivative energy. This check confirms the general formulas without imposing L=1.

The verifier's explicit counterexample to the old unused bound is preserved: g=delta_e1, v=2e1, a=3/2 has nonempty supported spectrum and violates a<=1, while satisfying a<=|v|. At the support point of a ball in direction v, n=e1=v/|v| and v dot n=2. The repair check also tests the exact nonunit vector (-3,4,0) and its normal (-3/5,4/5,0). These finite arithmetic tests supplement the general derivation; they do not replace it.

## Evidence and history

The unchanged 23-check executable and its old final .log.txt file are preserved. A new raw-byte rerun writes separate stdout/stderr logs and reports exact equality with the old log, retaining any mismatch honestly. The normalization checks and original/copy integrity checks are also recorded. No third-party literature PDF, HTML or extracted full text is included. All new reports are original local verification/repair records.

The repaired result remains an exact countertest of an intermediate scalar-energy bridge. Neither constructed field has a complete bounded zero boundary. The strict-hemisphere whole-boundary theorem and the original fixed-plane inverse obstacle problem remain unresolved.

```


# Complete accompanying file: REPAIR.diff

```text
--- v1/STATEMENT.md
+++ v2/STATEMENT.md
@@ -9,6 +9,8 @@
     W(x)=g(exp(i k x dot omega)),
     W_t(x)=W(x+i t v),
     H(t)=integral_Omega |W_t(x)|^2 dx.
+
+In this general assertion v is a real vector with no unit normalization, and partial_v means v dot grad. The support hypothesis forces v!=0. Constants in the estimates may depend on this fixed v.
 
 If W is zero on the whole boundary of a nonempty bounded smooth Omega, then the exact implications below hold:
 
--- v1/PROOF.md
+++ v2/PROOF.md
@@ -12,7 +12,7 @@
     partial_t^2 W_t=-partial_v^2 W_t,
     (Delta+k^2)W_t=0.                                     (1)
 
-Assume supp(g) is contained in {s>=a>0}. The nontrivial case has a<=1. A fixed cutoff would unnecessarily weaken a in an elementary estimate, so use a t-dependent cutoff. Choose a fixed smooth chi on R, zero on (-infinity,0] and one on [1,infinity), and put
+Assume supp(g) is contained in {s>=a>0}. Since g is nonzero, its support is nonempty; s(omega)<=|v| on S^2 therefore gives a<=|v| and v!=0. No unit normalization of v is assumed, and partial_v means v dot grad. A fixed cutoff would unnecessarily weaken a in an elementary estimate, so use a t-dependent cutoff. Choose a fixed smooth chi on R, zero on (-infinity,0] and one on [1,infinity), and put
 
     chi_t(omega)=chi((1+k t)(s(omega)-a)+2), t>=0.
 
@@ -20,7 +20,7 @@
 
     exp(-k t(a-2/(1+k t))) <= e^2 exp(-k a t).
 
-Derivatives of chi_t of order j cost at most C_j(1+k t)^j. On a fixed bounded spatial set, derivatives of the exponential of order ell cost at most C_ell(1+k t)^ell times its magnitude. Applying the order-m distribution estimate and the Leibniz rule proves
+Derivatives of chi_t of order j cost at most C_j(1+k t)^j. On a fixed bounded spatial set, derivatives of the exponential of order ell cost at most C_ell(1+k t)^ell times its magnitude. These constants may depend on the fixed vector v; they are independent of t. Applying the order-m distribution estimate and the Leibniz rule proves
 
     sup_{x in closure(Omega)} |W_t(x)|
         <= C (1+k t)^m exp(-k a t).                       (2)
@@ -173,7 +173,7 @@
 
 by Cauchy-Schwarz. This elementary fact is not a theorem about H. The actual ball Gram matrix is G=(1-gamma)I+gamma 11^T, and it does not commute with M=diag(beta,2beta,3beta). Therefore M is not self-adjoint for the spatial Gram inner product, and the diagonal proof does not transfer. Formula (15) refutes that transfer directly.
 
-Nor does the finite dimension of a Dirichlet eigenspace put W_t inside it for t away from zero. A useful elementary obstruction is the following. A nonzero entire Helmholtz solution W cannot have both W=0 and partial_v W=0 on the whole boundary of a nonempty bounded smooth domain. Choose a boundary point at which x dot v attains its maximum over the closure. Its outward normal is v; in a boundary neighborhood, v dot n is therefore nonzero. Since the trace of W is zero, its tangential derivatives there are zero and partial_v W=(v dot n)partial_n W. The second assumed trace then gives zero normal derivative on that open patch as well. Zero Cauchy data force W=0: extending it by zero across this patch gives a distributional Helmholtz solution, since both jump terms vanish; local elliptic regularity and analyticity continue the zero from the exterior side to the interior, and then to the entire field. This contradicts the nonzero assumption.
+Nor does the finite dimension of a Dirichlet eigenspace put W_t inside it for t away from zero. A useful elementary obstruction is the following, for the nonzero v forced by the support hypothesis. A nonzero entire Helmholtz solution W cannot have both W=0 and partial_v W=0 on the whole boundary of a nonempty bounded smooth domain. Choose a boundary point at which x dot v attains its maximum over the closure. Its outward unit normal is v/|v|, so v dot n=|v|>0; in a boundary neighborhood, v dot n is therefore nonzero. Since the trace of W is zero, its tangential derivatives there are zero and partial_v W=(v dot n)partial_n W. The second assumed trace then gives zero normal derivative on that open patch as well. Zero Cauchy data force W=0: extending it by zero across this patch gives a distributional Helmholtz solution, since both jump terms vanish; local elliptic regularity and analyticity continue the zero from the exterior side to the interior, and then to the entire field. This contradicts the nonzero assumption.
 
 Consequently, if imaginary translation kept W_t in the original Dirichlet eigenspace for an interval around zero, differentiating the boundary trace at zero would produce precisely the impossible pair of zero traces above. The zero compression of momentum at t=0 cannot be exponentiated as though the translated fields remained in that eigenspace. This argument uses only the smooth boundary, boundedness and standard local elliptic analyticity; it is a domain-of-operator check, not an additional solution of the strict-hemisphere question.
 

```


# Fresh complete verification boundary

Audit the ENTIRE finite statement and complete eight-section proof, not just polynomial factorization. This includes general finite-order angular distributions and the exact-a imaginary-translation decay using the moving cutoff; derivative/Green/commutator identities, positivity and a later maximum under the hypothetical whole boundary condition; the actual ball Fourier Gram construction with exact uniquely specified z0; every coefficient, root bracket and strict maximum; the exact all-t boundary term and why its initial cancellation is weaker than zero trace; phase-translation exclusion of ANY bounded complete zero boundary for the constructed field; the Cauchy-data argument prohibiting invariance of the entire Dirichlet eigenspace under imaginary translation; and the genuinely multiple Dirichlet eigenvalue ball, its three independent eigenfunctions, exact unit directions/unit v/projections/equilateral Gram scaling, all reused energy identities and explicit NONZERO boundary point. Both roots are exact definitions with proven brackets, not floating root substitutions. Do not turn a three-plane-wave test into coefficient-one single-plane incidence, and do not turn resonance of the test ball into zero trace of the tested field. All foundational PDE/Fourier/analyticity facts relied on must have exact scope and either an independent derivation or complete relevant primary-source reading. Prior M74 or other reports are not mathematical premises. The original strict-hemisphere question at arbitrary multiplicity and original physical fixed-plane inverse problem remain UNRESOLVED; they are not omitted parts of a claimed proof. Use native Astra/ultra for every model role and existing tools only; no installs/upgrades/purchases/redemptions/additional paid API/model downgrade/B/Goal/Git/publication/merge. No Lean claim. Preserve every unsuccessful check and complete source/statement records. Exclude live runtime-owned logs explicitly from a noncyclic manifest. This is a FULL new v2 check, not a two-line patch audit. The original v1 returned wrong for a<=1 and unit normal=v with unnormalized general v; that failure is preserved. Independently audit the ENTIRE repaired statement and eight-section proof and all general-v dependence. v2 explicitly retains arbitrary fixed nonzero real v, corrects a<=|v| and normal v/|v|, and permits v-dependent constants without weakening exact-a decay. The old wrong verdict and author repair assertions are history only, not mathematical premises or acceptance. Preserve all new failures rather than relabeling prior work.


Use AGENTS.md to verify the above proof for the statement.