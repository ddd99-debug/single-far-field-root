# Actual analytic entrance and nonrotating wall coupling

Worker max2, round24, stage05. AUTHOR WORK IN PROGRESS — UNVERIFIED.
No fact_submit is authorized or made. This is a probe of the exact analytic
circle model, not a theorem for arbitrary smooth X or general CB uniqueness.
First complete sections saved on 2026-10-12, before the stage content decision.

## 1. Fixed physical and analytic scope

Fix the original k>0 and d in S^2 and p(x)=exp(ik d.x), with coefficient one.
If this local model occurs at a physical matching pair, retain both original
obstacles, their complete own connected exteriors G_j, the actual fields
U_j=p+s_j, every original wall and the outgoing condition on s_j only. Equality
of complete far fields supplies equality on the unbounded common component E;
the entire designated local common sector must belong to E. No other wall may
enter the small collar. No equality is asserted on a hidden component.

The circle chart is

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a,
    kappa=1/R, z=X+iY, w=X-iY.

The two exact local sheets, with their actual one-sided fluid/material germs,
are t v_i+f_i(theta,t) w_i, where v_1=(1,0), v_2=(cos alpha,sin alpha),
w_i is v_i rotated by pi/2, alpha is pi/3 or 2pi/3, and

    f_1=a_1 t^4,
    f_2=a_2 t^4+g(theta)t^5,
    g(theta)=epsilon cos(r theta), epsilon != 0, r a positive integer.

Put eta=cos(3alpha), zeta=sin(alpha), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0, and mu(x)=sqrt(1/4+b(x+1)(x+2)).
Fix an existing n in 3N with mu(n) a positive integer and a delta>0 such
that mu'(x)>=r/3+delta for all x>=n. The exact domain below requires all
transverse coefficients below n to be zero. This requirement is not obtained
by throwing away a lower part of a physical field. A physical field enters
this particular domain only if its actual jet satisfies it. One may choose
its actual first degree as n only if that degree meets the printed slope
hypothesis. No new root, geometry, radius, incident wave or independent
physical source is chosen to force those hypotheses.

The conjugated field V=(1-kappa X)^(1/2)U satisfies

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    L=kappa^2(partial_theta^2+1/4).

This is the original Helmholtz equation in the chart, with an invertible
theta-independent multiplier. All coefficients and both entire walls remain.

## 2. The boundary entrance, and the exact external input it needs

The actual walls printed in section1 are real analytic, unlike the arbitrary
smooth walls of the main problem. Consequently an analytic elliptic Dirichlet
boundary regularity theorem is applicable locally to each U_j at its OWN
wall. Interior fluid analyticity alone is not this argument.

The exact retrieved theorem is Ma–Qian–Wu–Zhang, *Symmetry of hypersurfaces
with symmetric boundary*, arXiv:2211.06836v2, Theorem4.6 (a restatement of
Morrey's analytic boundary theorem). Its statement is: a real analytic
nonlinear system with equation j involving derivatives of component k of
order at most s_j+s_k, uniformly strongly elliptic along a solution on the
closure of a bounded domain, has an analytic extension across a real
analytic boundary portion if its Dirichlet data are analytic there and
component k is C^(s+s_k,mu), where s=max_j s_j and 0<mu<1.

Definitions4.4–4.5 in that source define uniform strong ellipticity by a
positive uniform lower bound for the real part of the principal symbol
quadratic form. For the real and imaginary components of Helmholtz take
N=2, s_1=s_2=1. The principal matrix is |xi|^2 times the identity in the
source's polynomial convention; the lower term k^2 has no effect on the
inequality. The equation is analytic in every argument, the actual smooth
wall regularity is stronger than C^(2,mu), and both boundary components are
zero. Restrict to a bounded own-fluid neighborhood of each circle point;
the boundary theorem is local on the analytic portion and imposes no
analyticity on the artificially chosen other boundary pieces.

The arXiv source's full definitions, theorem and its local application in
Theorem4.7 were read. The original Morrey1958 proof was sought; JSTOR supplied
an access HTML response, not its PDF. Thus no claim of having read Morrey's
original proof is made. A quantitative local-boundary proof in Melenk–Sauter,
arXiv:2201.02602v2 AppendixA, is being checked separately. The entrance is an
external-theorem application inside this unverified whole probe, not a new
accepted fact.

Here is the rest of the entrance argument, once that theorem is admitted.
At every point of the circle each U_j has an analytic extension to a real
neighborhood. The Helmholtz equation continues there because its analytic
left side vanishes in the original own-fluid open subset. The two extensions
agree on the true common-sector open subset, so their analytic germs agree.
Each extension therefore has both exact zero wall traces locally. Extensions
at neighboring circle points glue: they agree on their common own-fluid
open sets, then on the connected overlap after shrinking the charts. A finite
cover of the compact circle gives a single real-analytic germ along the whole
circle. Complexifying and shrinking gives a positive angular strip and a
positive polydisc in independent z,w on which V is holomorphic.

Cauchy estimates on a strictly smaller strip/polydisc give an absolutely
summable Taylor/Fourier norm. The actual Taylor coefficients satisfy the full
PDE/wall recurrence. Fact c3b12ad171482057 therefore gives the band
|ell|<=mu(p) in degree p, provided the actual h_<n=0 condition above holds.
No individual formal canonical column was declared convergent, subtracted as
an analytic field or independently realized. The analytic extension used in
this argument is a mathematical germ; it is not a physical value in material.

## 3. Exact analytic domain, full S, and restored physical trace

Use fact652aba28e912217b. Write a=a_1 and define

    Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups)).

The complete coefficient functions are

    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2),
    R F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t),
    S h=sum_(j>=0)[-R(Acal+Bcal L)]^j[h(theta,xi)-h(theta,ups)].

The exact second wall is

    xi_2=Psi_+(exp(i alpha)(t+i a_2 t^4+i g t^5)),
    ups_2=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g t^5)),
    beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
    Cwall h=h(theta,beta_wall),
    Jwall h=[R(Acal+Bcal L)S h](theta,xi,beta_wall),
    Eop=I-Cwall-Jwall.

Every angular derivative acts BEFORE evaluation. In particular Jwall retains
the derivatives of the full input and all cosine convolutions. The convenient
equivalent residual is Bwall h=(S h)(theta,xi_2,ups_2): Eop h=0 iff
Bwall h=0, via analytic invertible reparametrization of this same wall.

For positive R_0,tau set

    X_(R_0,tau)={h=sum_(p>=n,ell) h_(p,ell) xi^p exp(i ell theta):
      h_(p,ell)=0 for |ell|>mu(p),
      sum |h_(p,ell)| R_0^p exp(tau|ell|)<infinity}.

This is a closed subspace of the weighted coefficient l1 space. Choose rho>0
with 3rho<=R_0 and the smallness conditions of fact652aba. In its notation
Sigma_rho<tau and tau'=tau-Sigma_rho>0. Choose s>0 satisfying

    |a|rho^3<1/4,
    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4.

Then Bwall maps X_(R_0,tau) boundedly into Y_(s,tau'), the FULL
Taylor/Fourier l1 residual space in t, with norm at most C_rho. No degree
character, bottom equation, later delay or Fourier component is projected
out of Y. Define the exact closed analytic kernel

    K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')).

It consists exactly of the first-axis data in this space whose complete S
reconstruction has both zero walls and the full PDE on smaller domains.
Conversely every analytic two-wall germ belongs to some such kernel after
fixed losses, if its actual lower-degree and slope conditions hold. The
germ statement is the union over positive choices of radii and strips; it
does NOT assign all germs one unproved common convergence radius.

The physical-coordinate formula, for z=X+iY,w=X-iY, is

    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                  (S h)(theta,Psi_+(z),Psi_-(w)).                 (3.1)

For transformed input h'=T_phi h one must replace S h by S T_phi^(-1)h'
in (3.1), as required by fact11da2d95328e9c19. The theta in (3.1) is the
physical angular variable. Primed theta is never called Euclidean rotation.

Choose a nonempty meridian open set V_0 inside the reconstruction domain
whose full theta product is actual common fluid, using the fixed exposed
sector and no-other-wall hypotheses. The trace is T_B h=U_h(.,B), B=(X,Y)
in V_0. All h in the chosen K are locally analytic Helmholtz solutions;
only the h supplied by section2 is claimed to be the original physical field.
The entire actual field is used, including every independent later formal
kernel coefficient and both signs. Formal Schur inverses need not be bounded
on X, and their boundedness is not used to define K.

No physical source has been removed by this definition. If a forcing f is
introduced, the same full Eop h=f is required. The formal identity of
fact652aba is h=Hchar a_0+Uchar f and
ScrE a_0=Pi_0 f+Pi_0 F Uchar f; both nonresonant characters remain. The
later changes of factd293f2d5cf2747e2 transform the whole inherited source.
No right-row or logarithmic inverse estimate is being substituted here.

## 4. The span of physical traces retains all actual coefficient functions

For this fixed domain put

    M=closure_span^(L2(T)){T_B h:B in V_0,h in K_(R_0,tau)}.

This definition proves no observability property. It does, however, allow
one to test actual coefficient functions without independently realizing a
formal seed. If psi in M-perp, then

    (X,Y) -> integral_T U_h(theta,X,Y) conjugate(psi(theta)) dtheta

is real analytic on the connected small meridian neighborhood: joint
holomorphy and a uniform smaller strip justify the integral and all local
power series. It vanishes on V_0 and therefore throughout that neighborhood.
Every transverse Taylor coefficient of U_h is thus in M. The converse follows
by norm convergence of the Taylor series at every B in the smaller domain.

The same closed coefficient span results if U_h is replaced by V_h or W_h.
Multiplication by (1-kappa X)^(+/-1/2) and the two inverse transverse
substitutions are theta-independent, invertible and triangular in degree.
At each degree their coefficient maps are finite scalar linear combinations.
Thus every coefficient function of V_h and W_h belongs to M. This argument
uses the existing actual h, not analytic convergence of its formal seed
decomposition.

## 5. An unavoidable actual sideband outside the old sparse resonance set

Let h be ANY nonzero element of the exact analytic kernel, and let q>=n be
the first nonzero degree of V_h. Factc3b12ad171482057 gives q in A_n and

    V_q=F(theta) H_q(X,Y),
    F=c_+ exp(i m theta)+c_- exp(-i m theta), m=mu(q),
    H_j=(z^j-w^j)/(2i),

where at least one c_sigma is nonzero. All degrees below q vanish. From
the same complete recurrence, V_(q+1)=0 and V_(q+2) has only the carrier
frequencies +/-m. The coefficients of the PDE are theta-independent.

For nu=sigma(m+r) with c_sigma !=0, inspect the coefficient at degree q+4.
The PDE right side there uses only degrees at most q+2, so its nu component
is zero. On wall1 the nu coefficient is zero: its sole possible leading
displacement cost is3, and V_(q+1)=0. On wall2 the only shifted contribution
at nu is the fifth-wall displacement of V_q:

    [exp(i nu theta)] [t^(q+4)] V_q(t v_2+f_2 w_2)
        =q cos(q alpha) (epsilon/2)c_sigma.

Repeated displacements cost at least6; a quartic displacement of
V_(q+1) vanishes. Neither V_(q+3) nor any later free kernel enters this
degree's PDE or wall source. Hence the exact homogeneous coefficient is

    [exp(i nu theta)] V_(q+4)
      =-q cos(q alpha)/(sin((q+4)alpha))
           (epsilon/2)c_sigma H_(q+4)
      =-q epsilon c_sigma/(2 eta zeta) H_(q+4) !=0.       (5.1)

There is no collision between the two signs in (5.1). Indeed the slope
condition at infinity gives sqrt(b)>=r/3+delta, and
m>=sqrt(b)*sqrt((q+1)(q+2))>r since q>=3. Thus the shifted carriers
sigma(m+r) are distinct from all other one-step shifts and carriers.

In particular the ACTUAL analytic Fourier-mode function at nu is nonzero
on some open part of V_0; otherwise analytic meridian continuation would
make (5.1) zero. The physical multiplier is invertible and theta-independent,
so the same is true for the physical U_h.

Define the old rotation-invariant resonance spectrum, with all positive
multiple-of-three degrees retained, by

    S_b={ell in Z:ell^2=1/4+b(j+1)(j+2), j in3N}.

Strict slope gives mu(q)<m+r<mu(q+3). There is no admissible multiple-of-
three degree between q and q+3. Monotonicity therefore gives nu notin S_b.
Consequently any nonzero actual kernel defeats the proposed relation
M subset H_(S_b), not merely a relation asserted for independent formal
columns. This is a limited but actual nonrotation obstruction.

The projected nu-mode is NOT a new two-wall kernel element. Its first degree
is either q+3 or q+4: earlier coefficients have only the carriers. If it is
q+3, its frequency has magnitude strictly below mu(q+3), contradicting the
first-resonance condition required for a nonzero two-wall field at that
degree. If it is q+4, the degree is not divisible by3, contradicting the
leading two-ray wall condition. Fourier projection still solves the PDE
and first wall, but it does not solve the nonrotating second wall.

The corresponding assertion for an absolute-frequency projection retains
both +/-nu and reaches the same conclusion. Membership of this block in
a common trace space does not authorize treating its meridian field as a
solution of the original two-wall boundary problem.

## 6. What this has not paid

Equation(5.1) adds one compulsory sideband from the actual lowest degree.
It does not prove an arithmetic progression, arbitrarily long frequency
blocks, positive spectral density, failure of a finite-sum short-arc bound,
or nontriviality of K. In particular a finite enlargement of a sparse
spectrum can still have a short-arc estimate. A later free origin cannot be
set independently in the analytic category without additional proof.

The main suggested angular-Laplacian hull may put each |m|-block of an actual
trace into M. It does not put its reconstructed meridian field into K, as
section5 demonstrates. Thus C076's first-resonance classification cannot be
reapplied to those blocks. The first unpaid coupling step is an ALL-ORDER
description of the actual block set/ranks or a direct finite-sum recovery
estimate, with no formal-column realization assumption.

For the intended safe-box consumer one still needs, for every suitable arc I,

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_I ||sum_(j=1)^J T_(B_j)h_j||_(L2(I)),          (6.1)

uniformly in J, all h_j in the exact kernel and all allowed B_j, followed by
analytic-on-I implies globally analytic representative in M. Closedness of
K or of M alone proves neither assertion. An adequate alternative finite
physical-state/DtN consumer has not been produced here.

Even if (6.1) and analytic recovery hold, the propagated relation must separate
the complete inhomogeneous original Cauchy data. On an enclosing sphere

    (partial_R-Lambda_out)U=(partial_R-Lambda_out)p.

No response term may be discarded. C076's zero spherical channel tests
sqrt(4pi)exp(ik o.d-ikR)/R !=0, including axial incidence, but reuse requires
a justified propagated zero rotational mean (or another complete source
separation). A proper M, or the sideband calculation above, supplies no such
source separation. General N/X/CB/SC remain OPEN.
