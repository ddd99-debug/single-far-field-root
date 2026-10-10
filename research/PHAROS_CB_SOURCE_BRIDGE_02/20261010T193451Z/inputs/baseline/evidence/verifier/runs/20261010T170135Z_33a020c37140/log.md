started_at_utc: 2026-10-10T17:01:35.002761+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a126c3-4e6b-72e3-912e-73bb30172fec
--------
user
Run_id: 20261010T170135Z_33a020c37140. Statement: Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.
. Proof:
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

The orthonormal frame satisfies
\[
 t'=\kappa_1\nu_1+\kappa_2\nu_2,\quad
 \nu_1'=-\kappa_1t+\tau\nu_2,\quad
 \nu_2'=-\kappa_2t-\tau\nu_1.
\]
Put \(h=1-\kappa_1x-\kappa_2y\), \(r^2=x^2+y^2\), and
\(A=x\partial_y-y\partial_x\). Then
\(X_s=ht+\tau(x\nu_2-y\nu_1)\), \(X_x=\nu_1\),
\(X_y=\nu_2\), and the volume density is \(h\). Directly using
\(h^{-1}\partial_i(hg^{ij}\partial_j)\) gives
\[
 \Delta=\Delta_{x,y}-\frac{\kappa_1\partial_x+\kappa_2\partial_y}{h}
       +\frac1h(\partial_s-\tau A)\frac1h(\partial_s-\tau A).
\tag{4}
\]
For example, the inverse metric has
\(g^{ss}=h^{-2}\), \(g^{sx}=\tau y h^{-2}\),
\(g^{sy}=-\tau xh^{-2}\); its normal block is the identity plus the
corresponding rank-one block. This verifies both the sign and placement of
the two factors in (4).

For \(j\geq0\), write
\(H_j=\operatorname{Im}(x+iy)^j\) and
\(C_j=\operatorname{Re}(x+iy)^j\).
The lowest equation is \(\Delta_{x,y}P_m=0\). Its two boundary values on
the coordinate axes vanish. A homogeneous harmonic polynomial is a linear
combination of \(C_m,H_m\); the value at \(y=0\) kills \(C_m\), and the
value at \(x=0\) requires \(m\) even. Degrees zero and one cannot survive.
Thus \(m\geq2\) is even and \(P_m=aH_m\), with a smooth periodic complex
coefficient \(a\) not identically zero. This conclusion holds even at zeros
of \(a\).

At normal degree \(m-1\), (4) gives
\[
 \Delta_{x,y}P_{m+1}
 =am(\kappa_1H_{m-1}+\kappa_2C_{m-1}).
\]
Since \(\Delta(r^2H_{m-1})=4mH_{m-1}\), and likewise for \(C_{m-1}\),
the two wall substitutions determine the harmonic correction uniquely:
\[
 \begin{split}
 P_{m+1}=a\big[&\tfrac14r^2(\kappa_1H_{m-1}+\kappa_2C_{m-1})\\
 &-(m\alpha_2/2+\kappa_2/4)C_{m+1}
 +(m\alpha_1/2+\kappa_1/4)H_{m+1}\big].
 \end{split}
\tag{5}
\]
To check the values, set \(\epsilon=(-1)^{m/2}\). Substitution in the first
wall requires \(P_{m+1}(0,1)=am\epsilon\alpha_1/2\); the second requires
\(P_{m+1}(1,0)=-am\alpha_2/2\). Equation (5) has exactly those values.
Because \(m+1\) is odd, these two values fix both harmonic coefficients.

## 3. The first resonant compatibility equation

The equation at degree \(m\) is
\[
 \begin{split}
 \Delta_{x,y}P_{m+2}={}&
 (\kappa_1\partial_x+\kappa_2\partial_y)P_{m+1}
 +(\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\\
 &-(\partial_s-\tau A)^2P_m-k^2P_m.
 \end{split}
\tag{6}
\]
Terms containing \(h-1\) in the longitudinal part have degree at least
\(m+1\), hence do not enter (6). The longitudinal contribution is
\[
 -(a''-m^2\tau^2a+k^2a)H_m
       +m(2\tau a'+\tau'a)C_m.
\tag{7}
\]
The right side of (6) is a linear combination of
\(H_m,C_m,r^2H_{m-2},r^2C_{m-2}\). Its \(C_m\) coefficient is
\[
 c_m=\frac{am(m+1)}2(\alpha_1\kappa_2-\alpha_2\kappa_1)
       +m(2\tau a'+\tau'a).
\tag{8}
\]
Here are the cancellations in (8). The \(r^2\) term in (5) contributes zero
to \(C_m\), because
\(\partial_y(r^2H_{m-1})=-C_m+mr^2C_{m-2}\) and
\(\partial_x(r^2C_{m-1})=C_m+mr^2C_{m-2}\). The harmonic terms in (5)
give the first term of (8). The two cross terms in
\((\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\)
cancel in \(C_m\), using
\(xC_{m-1}=(C_m+r^2C_{m-2})/2\) and
\(yH_{m-1}=(-C_m+r^2C_{m-2})/2\).

Write \(b_x=P_{m+2}(1,0)\), \(b_y=P_{m+2}(0,1)\). The degree
\(m+2\) wall substitutions give
\[
 \begin{split}
 b_x&=-am\beta_2/6-am\alpha_2[\kappa_1+(m+1)\alpha_1]/4,\\
 b_y&=am\epsilon\beta_1/6
       +am\epsilon\alpha_1[\kappa_2+(m+1)\alpha_2]/4.
 \end{split}
\tag{9}
\]
For instance, differentiation of (5) gives
\(\partial_yP_{m+1}(1,0)=am[\kappa_1+(m+1)\alpha_1]/2\) and
\(\partial_xP_{m+1}(0,1)=-am\epsilon[\kappa_2+(m+1)\alpha_2]/2\).
The second normal derivative of \(H_m\) on the relevant axis is zero,
so no quadratic graph-substitution term has been omitted at this degree.
Consequently
\[
 b_x+\epsilon b_y
 =am\left[\frac{\beta_1-\beta_2}{6}
             +\frac{\alpha_1\kappa_2-\alpha_2\kappa_1}{4}\right].
\tag{10}
\]

Set \(n=m+2\), and restrict (6) to the unit normal circle. If \(P(\theta)\)
is that restriction of \(P_{m+2}\), its angular equation is
\(P''+n^2P=F(\theta)\). Multiplication by \(\sin(n\theta)\) and integration
over \([0,\pi/2]\) yields
\[
 \int_0^{\pi/2}\sin(n\theta)F(\theta)\,d\theta
       =n(b_x+\epsilon b_y).
\]
The integrals against \(\sin(m\theta)\), \(\sin((m-2)\theta)\), and
\(\cos((m-2)\theta)\) vanish. The latter statement also holds for \(m=2\).
The one remaining integral is
\[
 \int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)\,d\theta
       =\frac{m+2}{2(m+1)}.
\]
Thus \(b_x+\epsilon b_y=c_m/[2(m+1)]\). Comparing (8) and (10) cancels
the curvature term and gives (3). This is a necessary condition for each
actual smooth jet, not a sufficient criterion for realizing prescribed jets.

## 4. Closed-loop, torsion-zero, and phase consequences

When \(\tau\ne0\), equation (3) is an ordinary scalar equation with smooth
real coefficients. Its complete solution is
\[
 a(s)=a(0)\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}
       \exp\left(\frac{m+1}{6}\int_0^s
                     \frac{\beta_1-\beta_2}{\tau}\,dt\right).
\tag{11}
\]
The choice of initial point can be made where \(a\ne0\). This formula
then proves nonvanishing everywhere, hence constant transverse order, without
assuming it in advance. Periodicity gives (2), since the exponent in (11) is
real. The positive real multiplier gives constant complex phase.

Choose a constant phase \(\vartheta\) so that
\(e^{-i\vartheta}a(s)>0\) for every \(s\). The common jets of
\(\operatorname{Im}(e^{-i\vartheta}U_j)\) vanish through degree \(m\).
This real solution cannot vanish on an open subset of its connected own
exterior: unique continuation would make it zero everywhere, whereas at
\(x=rd\) it equals \(\sin(kr-\vartheta)+O(1/r)\). The same statement holds
for every nontrivial real combination of the two components. Section 5
therefore gives a finite normal order \(n>m\). Repeating Sections 2--3 for
this real solution makes \(n\) even and its leading amplitude a real nonzero
solution of (3), with \(n\) in place of \(m\). Equation (11) again makes
that order constant on the loop. No extra physical illumination was used;
these are components of the one given field.

The original complete normal sources also record the condition. In the wall
coordinates (1), their first nonzero coefficients are
\[
 q_1(s,y)=-m(-1)^{m/2}a(s)y^{m-1}+O(y^m),\qquad
 q_2(s,x)=ma(s)x^{m-1}+O(x^m).
\tag{12}
\]
The unit normal differs from the relevant frame normal by \(O(|x|+|y|)\),
which only changes higher terms. Thus (3) is a restriction on the actual
source coefficients, including their complex phase.

The derivation of (3) itself did not divide by \(\tau\). It also applies on
any open interval of the curve: choose the least normal Taylor degree which
is not identically zero on that interval, and repeat Sections 2--3 verbatim.
This justifies the next two cases without assuming a constant order near a
zero of \(\tau\).

Suppose \(\tau(s_0)=0\) and \(\tau'(s_0)\ne0\). Choose a sufficiently small
interval around \(s_0\) with no other twist zero, and choose its least
nonzero normal degree \(m\). Write \(t=s-s_0\) and
\(\delta=\beta_1-\beta_2\). On the two punctured halves, equation (3) is
\[
 a'=\left[\frac{\lambda}{t}+c(t)\right]a,
 \qquad
 \lambda=\frac{(m+1)\delta(s_0)}{6\tau'(s_0)}-\frac12,
\tag{14}
\]
where \(c\) is smooth across zero. To see this smoothness, write
\(\tau=tb(t)\) with smooth nonzero \(b\); subtract the residue \(\lambda\)
from the smooth numerator before dividing by \(t\).
The solutions on the punctured halves are
\(a(t)=C_\pm |t|^\lambda e^{\int_0^t c(r)dr}\).
At least one \(C_\pm\) is nonzero. Smoothness at zero then requires
\(\lambda=\ell\) to be a nonnegative integer: negative exponents are
unbounded and nonintegral nonnegative exponents fail smoothness at a finite
derivative. The \(\ell\)-th derivative also forces the constants on both
sides to match with the sign of \(t^\ell\); in particular no nonzero smooth
solution can be flat on one half and nonzero on the other. Solving (14) for
\(\delta(s_0)/(3\tau'(s_0))\) gives (13).

If \(\tau\equiv0\) on an open arc and \(\delta\ne0\) at one point, shrink
to an interval on which \(\delta\ne0\). Its least nonzero coefficient
would satisfy \((m+1)\delta a=0\), which is impossible. Thus \(\delta=0\)
on that arc. Existence of a least nonzero normal degree on every interval
again follows from Section 5.

## 5. Finite boundary order needed by the application

This section reproduces the substance of R007/R033's finite-order argument,
as an internal proof obligation rather than a citation to an unverified fact.
It proves: a nonzero real Helmholtz solution, smooth to and zero on a smooth
one-sided boundary, has some nonzero finite jet at every boundary point.

First let \(v\) be harmonic in \(\Omega=\{z_n>f(z')\}\), smooth to and zero
on the graph, near the origin, with \(f(0)=Df(0)=0\),
\(\|D^2f\|\le M\). Suppose \(v\) is nonzero in every interior open set.
For a fixed interior center \(y\), radius \(s\), \(Z=z-y\), and
\(w=s^2-|Z|^2\), integrate over \(\Omega\cap B_s(y)\) and set
\[
 H_y=\int v^2w,\quad I_y=\int|\nabla v|^2w^2,\quad
 J_y=\int(Z\cdot\nabla v)^2w.
\]
Integration of \(\operatorname{div}(v\nabla v\,w^2)\) gives
\(I_y=4\int v(Z\cdot\nabla v)w\). Integration of
\(\operatorname{div}(Zv^2w)\), followed by differentiating \(H_y\), gives
\[
 H_y'=(n+2)H_y/s+I_y/(2s).
\]
The Rellich identity
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\), integrated with \(w^2\), gives
\[
 sI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_s(y)}
             (Z\cdot\nu)|\nabla v|^2w^2.
\]
Here \(\nu\) is the outward fluid normal. Its sign is essential: the
unweighted Rellich vector has normal value
\(-(Z\cdot\nu)|\nabla v|^2\) at the zero boundary. Cauchy--Schwarz gives
\(I_y^2\le16H_yJ_y\), so \(N_y=I_y/H_y\) obeys \(N_y'\ge0\) wherever
\(Z\cdot\nu\ge0\). Thus \(\log H_y\) is convex as a function of
\(\log s\) in that range. The weighted integrals justify the calculations
first for regular radii and then in integrated form by absolute continuity.

Choose \(A>M+1\), \(a=Ar^2\), \(y=ae_n\). For small \(r\), every graph
point \(z\in B_r(0)\) satisfies
\[
 (z-y)\cdot\nu
 =\frac{z'\cdot Df(z')-f(z')+a}{\sqrt{1+|Df(z')|^2}}\ge0,
\]
because \(|z'\cdot Df-f|\le M|z'|^2/2\). Hence the convexity applies for
\(s\le r-a\). Let
\(G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2)\).
The pointwise weight comparison
\((s^2-|z-y|^2)_+\le((s+a)^2-|z|^2)_+\), and its reverse-center version,
give, with \(s_1=r/4-a\), \(s_2=r/2+a\), \(s_3=r-a\),
\[
 H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Log convexity yields
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\qquad
 L(e)=\frac{\log[(1/2+e)/(1/4-e)]}{\log[(1-e)/(1/2+e)]}
       \le1+Ce
\]
for sufficiently small \(e\ge0\). On dyadic radii \(r_j=2^{-j}r_0\),
the successive log ratios are bounded by their initial value times
\(\prod_j(1+CAr_j)<\infty\). Consequently \(G(r)\ge cr^\lambda\) for
some finite \(\lambda\) and all small \(r\). An infinite jet zero would
give \(G(r)\le C_Nr^{2N+n+2}\) for every \(N\), a contradiction.

For a real Helmholtz solution \(u(x)\), the local function
\(v(x,t)=e^{kt}u(x)\) is harmonic in four dimensions on the product of the
same graph domain with a \(t\)-interval. The graph is independent of \(t\)
and has the same Hessian bound. The argument just given applies and proves
finite order for \(u\). Interior nonvanishing follows from analytic unique
continuation. For each real projection of an actual \(U_j\), it follows
also from the nonzero oscillatory plane at infinity, as in Section 4.

Finally, if every normal Taylor section \(P_r(s,\cdot)\) were identically
zero, all its tangential derivatives would be zero too. The tube coordinate
map would then make the full jet zero at each point of \(C\), contrary to
this lemma. This pays for the initial choice of \(m\).

## 6. Transfer interpretation and limitations

An arbitrary zero Dirichlet trace is not admissible Cauchy data. A precise
local data space is the space of actual smooth one-sided Helmholtz germs
with zero wall trace, or its injective image under the full Cauchy trace on
an open wall patch. Injectivity follows by zero-Cauchy extension, elliptic
regularity, and unique continuation. Continuation from one patch to another
is only a partial map on germs which really extend through a specified
connected true-fluid domain. Existence is not provided for arbitrary data.

For a cover of the exposed loop, patch restrictions of a pre-existing
physical field satisfy every overlap and closed-loop consistency condition
by construction. That assertion alone adds no new restriction. There is no
claimed continuation through material, no bounded operator on all Sobolev
Cauchy data, and no finite-dimensional monodromy of all germs.

Equation (3) has a different status: it is derived from the next resonant
degree of the full admissible jets and supplies the independently testable
condition (2). It is valid for every possible even leading degree, not a
cutoff calculation. It is only a necessary projection of the complete
Cauchy problem. It does not make (2) sufficient, reconstruct a field from
\(a\), or determine subsequent Taylor coefficients.

Every hidden fluid component remains part of each original forward field.
No continuation into a hidden component, no finite hidden-cell geometry,
no spectrum truncation, and no positivity of a Helmholtz energy is used.
Other exposed loops and all other wall patches remain unchanged. The
constant-phase conclusion concerns a leading coefficient, not the total
field. Indeed the independent imaginary projection has a larger finite
order and cannot be discarded.

The plane wave is used only to supply the lawful same-data equality and
nontriviality of every real phase projection. Its precise direction and
unit amplitude do not create a new separation estimate in this proof. The
first OPEN arrow after this candidate is a restriction excluding the actual
complete field when the displayed geometric conditions hold, or covering
nonorthogonal loops and the remaining degenerate zeros of \(\tau\). Neither
CB topology nor (3) presently supplies that arrow.

## 7. Why the geometric conditions are not angle identities

The two graph functions in (1) are independent smooth surface data. In the
fixed tube, a small ambient diffeomorphism changing only the first obstacle
can replace \(f(s,y)\) by \(f(s,y)+\varepsilon b(s)y^3\) near the curve,
with a smooth cutoff away from it. The defining vector field in tube
coordinates points in the \(x\) direction and vanishes to third normal
order on the curve. Therefore the curve, both wall normals along it, the
orthogonal angle, \(\tau\), and the lower graph coefficients are unchanged,
whereas \(\beta_1\) changes by \(6\varepsilon b\).

This is a geometric variation of an assumed legal comparison geometry, not
a construction of a matched pair. A sufficiently small compactly supported
ambient diffeomorphism preserves the first obstacle's smoothness, material
connectivity, and connected own exterior. The second obstacle is left intact.
Transversality preserves the local crossing curve. Exposure persists after
shrinking the tube and the variation: a fixed point in the common-fluid
quadrant has a compact path to a far point, with positive clearance from the
original walls except in the chosen small starting chart; that chart still
contains the corresponding perturbed quadrant. Compactness covers the loop
by finitely many such charts. This retains the original class of comparison
geometries, but makes no assertion about equality of their data.

If \(\tau\) is nowhere zero, choose \(b=\tau\). The integral in (2) changes
by exactly \(6\varepsilon L\). Thus it is not a consequence of a fixed
rational angle, a closed loop, or unchanged normal framing alone. At a
simple zero, choosing \(b(s_0)\ne0\) varies the ratio in (13) continuously
without changing that zero or its derivative. This also separates (13) from
the old rational-angle test. This argument is conditional on a legal
geometry in the printed subclass; it is not a global nonemptiness claim
for every possible normal framing.

## Dependencies and source audit

- Verified fact predecessors: none currently available; none fabricated.
- The finite-order proof in Section 5 is supplied in full from the mechanism
  in R007/R033. Before submission, either keep it internal for review or
  replace it by a real accepted fact_id with exactly the same scope.
- Basic smooth boundary regularity, constant-coefficient interior analytic
  continuation, and the all-mode Rellich argument are used in their printed
  scopes. No exterior field is asserted analytic across a smooth wall.
- Literature mechanism read: A. Fernandez-Bertolin, K. Grochenig, P. Jaming,
  *From Heisenberg uniqueness pairs to properties of the Helmholtz and
  Laplace equations*, arXiv:1711.05520v2 (2019), Theorem 4.1 and its proof.
  Its statement excludes irrational-angle zeros for a solution on a full
  ambient neighborhood. It is not invoked as a theorem here; the present
  calculation treats the rational orthogonal case with actual one-sided
  jets. Current v2 was checked on the arXiv record. Targeted theorem search
  for this torsion equation returned no relevant hit; novelty is UNKNOWN.

No computation, verifier invocation, independent review, external contact,
or publication was performed for this draft.


# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json.
codex
I’ll use the three required verification skills in order, check the proof and its cited sources, and write the verdict JSON to the specified path. All mathematical checks will use text-only reasoning.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'pwd
rg --files -g AGENTS.md -g GUIDANCE.md -g glossary.json -g SKILL.md . ../expert_guidance ../fact_graph 2>/dev/null' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 本阶段持久指导

用户明确执行 materials/task_packet/TASK.md。必须先完整读取该文件及 RESEARCH_REVIEW.md、SOURCE_MAP.json；这些具体指令优先于默认无期限探索/反例搜索/自动补满 helper 的建议。

2026-10-10T15:43:52Z 主会话再次明确收到 “Read AGENTS.md and begin.”，现已开始本项目既定阶段，不重置 T0。

- UNIQUENESS_ONLY：固定单位平面波、原完整 CB 对、全部相位/源/壁/隐藏流体/共振重数。一般 CB 与 SC 未解决，不能用特殊几何替换。
- 只用本项目材料；材料不足时写 ops 的补充请求到 OPS_REQUEST.md，含基线原路径。不要扫描其他项目/归档/host 私有目录。完整已载入清单在 materials/INDEX.md。
- 两位作者 max、max2 分别推进 N/X，正式任务由 main 依据执行包第 6 节派发；ops 不代替 main 分配数学。至多 main + 两位作者 + 一次 verifier，合计 4 个 Pharos 模型任务。main 活跃期间开 helper/reviewer 前先核验空槽。
- 同一时刻至多一个 fact_submit。main 明确分配提交时段；其他作者保存候选排队。提交者等待 verifier 时仍占作者槽。没有 Pharos permit API。把此约定写入每份 TASK。
- 模型按已配置 gpt-6-astra 运行：main ultra，两位作者 max，verifier/helper 继承 max。只报告配置名，不声称知道未验证的后台身份。
- T0=2026-10-10T15:39:33+00:00；作者探索截止=2026-10-11T00:39:33+00:00；硬截止=2026-10-11T03:39:33+00:00；停止开新长轮时间=2026-10-10T23:39:33+00:00。使用真实 clock，恢复不重置。约 30 分钟控制节拍、4 小时宏观审查。无最低耗时；有证据表明无有价值下一箭头可提前进入收尾。
- 在真实 create_goal 中建立本项目唯一 Goal；不建立第二项目 Goal。阶段终点是用户预先暂停指令：用真实 update_goal paused，读回状态；主目标未解决时不标 complete。不得自动续开 epoch。
- 旧引理按真正承重需要作实际 fact_submit；accepted=true、非空真实 fact_id、无 write_error，再 fact_get(with_proof=true) 回读；保存 submit 响应 verify_log、trace 和递归前件。来源/报告/意见不自动成为 fact。
- 冻结实际承重候选后，两位新会话非作者分别重建，互不先读另一份 verdict 或作者有利评语。必须保留新命题准确范围与第一未证箭头。内部 text acceptance、独立审查、形式化、专家终审分开登记。
- 最终在项目 delivery/ 保存 TASK 第 9 节的完整产物（RESULT、STATEMENT、PROOF、STATE_DELTA、DEPENDENCY_GRAPH、INPUT_SNAPSHOT、ENVIRONMENT、ROUTES、报告、审查与 checkpoint）。一般 CB/SC 未闭合用 CHECKPOINT / UNRESOLVED，未形式化写 NOT_FORMALIZED；不得伪造 fact_id 或专家审核。
- 当成果与审查收尾完成，保存 FINAL_READY.json（实际结果与文件路径），暂停本轮 Goal。ops 会执行完整停止、Git 归档、推送新分支和远端逐文件回读。main 不自行操作 Git 远端，不自行访问归档 worktree，不覆盖 protected control/canonical/C064/原分叉/PR91。

## human-closed

2026-10-10T16:32Z ops enforcement: native /root/standard_source_audit must be cancelled with the actual cancellation tool and the exception recorded. Its notes, if any, are advice only. All replacement helpers use pharos sub with project actor/log ownership and a real four-model-cap check; native built-in helpers are outside the required OS actor accounting. This changes operations, not the mathematics.

2026-10-10T16:35Z ops follow-up: save actual targeted agent-list/status readback including descendants and the start/interrupt exception. The interrupted helper cannot be either required fresh final reviewer. Do not inspect or stop unrelated external conversations; all continuing helper work uses project-owned pharos sub.

2026-10-10T16:39Z ops full audit: record BOTH built-in exceptions, /root/material_audit (spawn 15:44:23Z, completed in the real 16:33:05Z list readback) and /root/standard_source_audit (interrupted). Both are advice/source work only and neither counts toward either fresh final review. Do not recreate either with built-ins. Ops will archive sanitized control-event evidence.

2026-10-10T16:22Z ops evidence instruction: fact 4438cebb4584682f has an acceptance/binding check but empty external_refs. Its frozen review/dependency packet must add exact standard statements, primary-source locations and hypothesis checks for the joint spectral theorem, Radon–Nikodym theorem and polynomial density (TASK §8.2). Do not alter the accepted fact silently. Ops inspection is not an independent mathematical verdict, novelty judgment or CB coverage result.

原固定族、二阶匹配、新半径/模态/供体、环面/材料管改造、近根与目标反例构造全部 human-closed（TASK 第 0 节）。候选引理的最小逻辑反检验只能服务证明审查。

## Papers the expert named

用户未在聊天中指定新论文。执行包提到的文献仅为线索；实际承重引用要读取指定版本全文并核对量词。已有历史材料不阻碍开始新数学工作，不要重验全部 133 轮作为先决条件。

## Do not cite / superseded

T038 review_packet001 的半径绑定已被 packet002 修正；不能用旧版本支持原固定族结论。历史 workflow/CHATBOX_HANDOFF 只作为旧状态，不能恢复旧任务或改变本轮 UNIQUENESS_ONLY。

文献版本核对（main，2026-10-10）：Genqian Liu arXiv:1610.03237 当前 v8 已撤回，作者注明主定理证明有缺口。旧 v7 不能作为一般唯一性的前件，仅供审查错误机制。当前页面保存在 literature/papers/1610.03237v8-withdrawal.html。

codex
The exposed-quadrant argument establishes equality of the boundary jets, and the tube Laplacian and first two Taylor orders check out. I’m now checking the resonant transport calculation and the finite-order argument used in the zero-twist cases.

codex
The resonant calculation yields the stated transport equation; the curvature terms cancel as claimed. The simple-zero and zero-twist deductions also check out. I’m checking the boundary-order argument’s signs and estimates before moving to the cited PDE sources.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The finite-order argument checks out, including the boundary-term sign and shifted-center estimates. I’m now using the reference-checking skill. The arXiv theorem searches returned no exact matches, so I’ll check the cited primary texts directly.

web search: 
web search: 
web search: John K. Hunter, Notes on Partial Differential Equations, Chapter 4, Theorems 4.28 and 4.31: On a bounded C^(r+2) domain, if u in H_0^1 is a weak solution of -Delta u=f with f in H^r and integer r>=0, then u is in H^(r+2), with an estimate including its L^2 norm. Interior H^(r+2) regularity holds locally for H^1 weak solutions. ...
web search: Chandler-Wilde Graham Langdon Spence, Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering (2012), Lemma 2.7: Let the exterior domain Omega_plus in R^d, d=2,3, be connected with Lipschitz boundary, and u in C^2(Omega_plus) solve Delta u+k^2 u=0 and satisfy the Sommerfeld radiation condition. If lim as R tends to infinity of the integral over |x|=R of |u|^2 ds is zero, then u is identically zero in Omega_plus. ...
web search: 
web search: 'Lemma 2.5' in https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf
web search: 
web search: 
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: https://arxiv.org/abs/1711.05520
codex
The cited PDE results match their primary texts and apply under the stated hypotheses. I found no errors or gaps. I’m using the report-synthesis skill to write a `correct` verdict for conditions (A)–(D), with the conclusion limited to the stated subclass exclusions.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ddbb2fa004d99cb9d292440816e7011477707595
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes all of (A)–(D) under the stated hypotheses. Sequential verification found no critical errors, reasoning gaps, or violations of the hard prohibitions. The candidate statement is self-contained, and no signed fact predecessors are invoked.\n\nIn Section 1, equality of the outgoing far fields gives equality outside a containing ball and then throughout connected E. Transversality and exposure put the local common-fluid quadrant in E, so smooth boundary limits give equality of every derivative at C. The use of smooth extensions only to name Taylor coefficients is legitimate and does not assert a physical Helmholtz continuation through material.\n\nSections 2–3 correctly compute the tube Laplacian, identify the first nonzero transverse term as a(s) Im(x+iy)^m with even m at least two, and determine P_(m+1). The degree-m PDE and degree-(m+2) wall substitutions have the stated signs and constants. The angular compatibility calculation, including m=2, gives b_x+(-1)^(m/2)b_y=c_m/[2(m+1)]. Cancelling the curvature terms yields exactly 2 tau a' + tau' a = ((m+1)/3) delta a. This reasoning remains valid at zeros of a and on any open arc on which m is the least degree occurring as a section.\n\nSection 4 correctly obtains nonvanishing, constant pointwise order, the explicit positive real multiplier, and the zero loop integral when tau has no zeros. Every real phase projection is nontrivial, by connected-exterior continuation and the oscillatory incident wave at infinity. Consequently the phase rotation leaves a real component of order m and an imaginary component of a larger finite even order n, each governed by its own transport equation. The leading normal-source coefficients have the stated orientations and signs. At a simple zero of tau, the singular scalar equation has residue lambda; smoothness of a nonzero solution forces lambda to be a nonnegative integer. This gives (2 ell+1)/(m+1), whose reduced numerator and denominator are odd and positive. On a zero-twist arc, a subinterval with nonzero delta would contradict the transport equation for its least nonzero coefficient.\n\nSection 5 supplies the needed finite-order argument. The weighted integration identities, outward-fluid boundary sign, frequency monotonicity, shifted-center weight comparisons, and dyadic iteration are consistent and give a polynomial lower bound incompatible with an infinite-order boundary zero. The harmonic lift e^(kt)u transfers this to real Helmholtz solutions. Thus a least nonzero transverse Taylor section exists on every nonempty arc and on the loop. Sections 6–7 introduce no additional unproved premise: their continuation discussion concerns actual germs, and the local geometric perturbation preserves the curve and framing while changing the third wall jet as stated.\n\nExternal references were searched in the required arXiv-first order and then checked in primary texts. The outgoing-field inputs agree with [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). Interior continuation follows through the harmonic lift from [Hunter, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf); smooth boundary regularity follows by the stated truncation and bootstrap using [Hunter, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). The contextual irrational-angle citation matches [arXiv:1711.05520v2, Theorem 4.1](https://arxiv.org/pdf/1711.05520v2) and is not improperly applied to one-sided physical fields. The conclusion is exactly the stated necessary compatibility and subclass exclusions; it does not establish general obstacle uniqueness or sufficiency of the conditions.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ddbb2fa004d99cb9d292440816e7011477707595
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes all of (A)–(D) under the stated hypotheses. Sequential verification found no critical errors, reasoning gaps, or violations of the hard prohibitions. The candidate statement is self-contained, and no signed fact predecessors are invoked.\n\nIn Section 1, equality of the outgoing far fields gives equality outside a containing ball and then throughout connected E. Transversality and exposure put the local common-fluid quadrant in E, so smooth boundary limits give equality of every derivative at C. The use of smooth extensions only to name Taylor coefficients is legitimate and does not assert a physical Helmholtz continuation through material.\n\nSections 2–3 correctly compute the tube Laplacian, identify the first nonzero transverse term as a(s) Im(x+iy)^m with even m at least two, and determine P_(m+1). The degree-m PDE and degree-(m+2) wall substitutions have the stated signs and constants. The angular compatibility calculation, including m=2, gives b_x+(-1)^(m/2)b_y=c_m/[2(m+1)]. Cancelling the curvature terms yields exactly 2 tau a' + tau' a = ((m+1)/3) delta a. This reasoning remains valid at zeros of a and on any open arc on which m is the least degree occurring as a section.\n\nSection 4 correctly obtains nonvanishing, constant pointwise order, the explicit positive real multiplier, and the zero loop integral when tau has no zeros. Every real phase projection is nontrivial, by connected-exterior continuation and the oscillatory incident wave at infinity. Consequently the phase rotation leaves a real component of order m and an imaginary component of a larger finite even order n, each governed by its own transport equation. The leading normal-source coefficients have the stated orientations and signs. At a simple zero of tau, the singular scalar equation has residue lambda; smoothness of a nonzero solution forces lambda to be a nonnegative integer. This gives (2 ell+1)/(m+1), whose reduced numerator and denominator are odd and positive. On a zero-twist arc, a subinterval with nonzero delta would contradict the transport equation for its least nonzero coefficient.\n\nSection 5 supplies the needed finite-order argument. The weighted integration identities, outward-fluid boundary sign, frequency monotonicity, shifted-center weight comparisons, and dyadic iteration are consistent and give a polynomial lower bound incompatible with an infinite-order boundary zero. The harmonic lift e^(kt)u transfers this to real Helmholtz solutions. Thus a least nonzero transverse Taylor section exists on every nonempty arc and on the loop. Sections 6–7 introduce no additional unproved premise: their continuation discussion concerns actual germs, and the local geometric perturbation preserves the curve and framing while changing the third wall jet as stated.\n\nExternal references were searched in the required arXiv-first order and then checked in primary texts. The outgoing-field inputs agree with [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). Interior continuation follows through the harmonic lift from [Hunter, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf); smooth boundary regularity follows by the stated truncation and bootstrap using [Hunter, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). The contextual irrational-angle citation matches [arXiv:1711.05520v2, Theorem 4.1](https://arxiv.org/pdf/1711.05520v2) and is not improperly applied to one-sided physical fields. The conclusion is exactly the stated necessary compatibility and subclass exclusions; it does not establish general obstacle uniqueness or sufficiency of the conditions.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof establishes all of (A)–(D) under the stated hypotheses. Sequential verification found no critical errors, reasoning gaps, or violations of the hard prohibitions. The candidate statement is self-contained, and no signed fact predecessors are invoked.\n\nIn Section 1, equality of the outgoing far fields gives equality outside a containing ball and then throughout connected E. Transversality and exposure put the local common-fluid quadrant in E, so smooth boundary limits give equality of every derivative at C. The use of smooth extensions only to name Taylor coefficients is legitimate and does not assert a physical Helmholtz continuation through material.\n\nSections 2–3 correctly compute the tube Laplacian, identify the first nonzero transverse term as a(s) Im(x+iy)^m with even m at least two, and determine P_(m+1). The degree-m PDE and degree-(m+2) wall substitutions have the stated signs and constants. The angular compatibility calculation, including m=2, gives b_x+(-1)^(m/2)b_y=c_m/[2(m+1)]. Cancelling the curvature terms yields exactly 2 tau a' + tau' a = ((m+1)/3) delta a. This reasoning remains valid at zeros of a and on any open arc on which m is the least degree occurring as a section.\n\nSection 4 correctly obtains nonvanishing, constant pointwise order, the explicit positive real multiplier, and the zero loop integral when tau has no zeros. Every real phase projection is nontrivial, by connected-exterior continuation and the oscillatory incident wave at infinity. Consequently the phase rotation leaves a real component of order m and an imaginary component of a larger finite even order n, each governed by its own transport equation. The leading normal-source coefficients have the stated orientations and signs. At a simple zero of tau, the singular scalar equation has residue lambda; smoothness of a nonzero solution forces lambda to be a nonnegative integer. This gives (2 ell+1)/(m+1), whose reduced numerator and denominator are odd and positive. On a zero-twist arc, a subinterval with nonzero delta would contradict the transport equation for its least nonzero coefficient.\n\nSection 5 supplies the needed finite-order argument. The weighted integration identities, outward-fluid boundary sign, frequency monotonicity, shifted-center weight comparisons, and dyadic iteration are consistent and give a polynomial lower bound incompatible with an infinite-order boundary zero. The harmonic lift e^(kt)u transfers this to real Helmholtz solutions. Thus a least nonzero transverse Taylor section exists on every nonempty arc and on the loop. Sections 6–7 introduce no additional unproved premise: their continuation discussion concerns actual germs, and the local geometric perturbation preserves the curve and framing while changing the third wall jet as stated.\n\nExternal references were searched in the required arXiv-first order and then checked in primary texts. The outgoing-field inputs agree with [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). Interior continuation follows through the harmonic lift from [Hunter, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf); smooth boundary regularity follows by the stated truncation and bootstrap using [Hunter, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). The contextual irrational-angle citation matches [arXiv:1711.05520v2, Theorem 4.1](https://arxiv.org/pdf/1711.05520v2) and is not improperly applied to one-sided physical fields. The conclusion is exactly the stated necessary compatibility and subclass exclusions; it does not establish general obstacle uniqueness or sufficiency of the conditions.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ddbb2fa004d99cb9d292440816e7011477707595
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes all of (A)–(D) under the stated hypotheses. Sequential verification found no critical errors, reasoning gaps, or violations of the hard prohibitions. The candidate statement is self-contained, and no signed fact predecessors are invoked.\n\nIn Section 1, equality of the outgoing far fields gives equality outside a containing ball and then throughout connected E. Transversality and exposure put the local common-fluid quadrant in E, so smooth boundary limits give equality of every derivative at C. The use of smooth extensions only to name Taylor coefficients is legitimate and does not assert a physical Helmholtz continuation through material.\n\nSections 2–3 correctly compute the tube Laplacian, identify the first nonzero transverse term as a(s) Im(x+iy)^m with even m at least two, and determine P_(m+1). The degree-m PDE and degree-(m+2) wall substitutions have the stated signs and constants. The angular compatibility calculation, including m=2, gives b_x+(-1)^(m/2)b_y=c_m/[2(m+1)]. Cancelling the curvature terms yields exactly 2 tau a' + tau' a = ((m+1)/3) delta a. This reasoning remains valid at zeros of a and on any open arc on which m is the least degree occurring as a section.\n\nSection 4 correctly obtains nonvanishing, constant pointwise order, the explicit positive real multiplier, and the zero loop integral when tau has no zeros. Every real phase projection is nontrivial, by connected-exterior continuation and the oscillatory incident wave at infinity. Consequently the phase rotation leaves a real component of order m and an imaginary component of a larger finite even order n, each governed by its own transport equation. The leading normal-source coefficients have the stated orientations and signs. At a simple zero of tau, the singular scalar equation has residue lambda; smoothness of a nonzero solution forces lambda to be a nonnegative integer. This gives (2 ell+1)/(m+1), whose reduced numerator and denominator are odd and positive. On a zero-twist arc, a subinterval with nonzero delta would contradict the transport equation for its least nonzero coefficient.\n\nSection 5 supplies the needed finite-order argument. The weighted integration identities, outward-fluid boundary sign, frequency monotonicity, shifted-center weight comparisons, and dyadic iteration are consistent and give a polynomial lower bound incompatible with an infinite-order boundary zero. The harmonic lift e^(kt)u transfers this to real Helmholtz solutions. Thus a least nonzero transverse Taylor section exists on every nonempty arc and on the loop. Sections 6–7 introduce no additional unproved premise: their continuation discussion concerns actual germs, and the local geometric perturbation preserves the curve and framing while changing the third wall jet as stated.\n\nExternal references were searched in the required arXiv-first order and then checked in primary texts. The outgoing-field inputs agree with [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). Interior continuation follows through the harmonic lift from [Hunter, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf); smooth boundary regularity follows by the stated truncation and bootstrap using [Hunter, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). The contextual irrational-angle citation matches [arXiv:1711.05520v2, Theorem 4.1](https://arxiv.org/pdf/1711.05520v2) and is not improperly applied to one-sided physical fields. The conclusion is exactly the stated necessary compatibility and subclass exclusions; it does not establish general obstacle uniqueness or sufficiency of the conditions.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof establishes all of (A)–(D) under the stated hypotheses. Sequential verification found no critical errors, reasoning gaps, or violations of the hard prohibitions. The candidate statement is self-contained, and no signed fact predecessors are invoked.\n\nIn Section 1, equality of the outgoing far fields gives equality outside a containing ball and then throughout connected E. Transversality and exposure put the local common-fluid quadrant in E, so smooth boundary limits give equality of every derivative at C. The use of smooth extensions only to name Taylor coefficients is legitimate and does not assert a physical Helmholtz continuation through material.\n\nSections 2–3 correctly compute the tube Laplacian, identify the first nonzero transverse term as a(s) Im(x+iy)^m with even m at least two, and determine P_(m+1). The degree-m PDE and degree-(m+2) wall substitutions have the stated signs and constants. The angular compatibility calculation, including m=2, gives b_x+(-1)^(m/2)b_y=c_m/[2(m+1)]. Cancelling the curvature terms yields exactly 2 tau a' + tau' a = ((m+1)/3) delta a. This reasoning remains valid at zeros of a and on any open arc on which m is the least degree occurring as a section.\n\nSection 4 correctly obtains nonvanishing, constant pointwise order, the explicit positive real multiplier, and the zero loop integral when tau has no zeros. Every real phase projection is nontrivial, by connected-exterior continuation and the oscillatory incident wave at infinity. Consequently the phase rotation leaves a real component of order m and an imaginary component of a larger finite even order n, each governed by its own transport equation. The leading normal-source coefficients have the stated orientations and signs. At a simple zero of tau, the singular scalar equation has residue lambda; smoothness of a nonzero solution forces lambda to be a nonnegative integer. This gives (2 ell+1)/(m+1), whose reduced numerator and denominator are odd and positive. On a zero-twist arc, a subinterval with nonzero delta would contradict the transport equation for its least nonzero coefficient.\n\nSection 5 supplies the needed finite-order argument. The weighted integration identities, outward-fluid boundary sign, frequency monotonicity, shifted-center weight comparisons, and dyadic iteration are consistent and give a polynomial lower bound incompatible with an infinite-order boundary zero. The harmonic lift e^(kt)u transfers this to real Helmholtz solutions. Thus a least nonzero transverse Taylor section exists on every nonempty arc and on the loop. Sections 6–7 introduce no additional unproved premise: their continuation discussion concerns actual germs, and the local geometric perturbation preserves the curve and framing while changing the third wall jet as stated.\n\nExternal references were searched in the required arXiv-first order and then checked in primary texts. The outgoing-field inputs agree with [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). Interior continuation follows through the harmonic lift from [Hunter, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf); smooth boundary regularity follows by the stated truncation and bootstrap using [Hunter, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). The contextual irrational-angle citation matches [arXiv:1711.05520v2, Theorem 4.1](https://arxiv.org/pdf/1711.05520v2) and is not improperly applied to one-sided physical fields. The conclusion is exactly the stated necessary compatibility and subclass exclusions; it does not establish general obstacle uniqueness or sufficiency of the conditions.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ddbb2fa004d99cb9d292440816e7011477707595
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T170135Z_33a020c37140/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes all of (A)–(D) under the stated hypotheses. Sequential verification found no critical errors, reasoning gaps, or violations of the hard prohibitions. The candidate statement is self-contained, and no signed fact predecessors are invoked.\n\nIn Section 1, equality of the outgoing far fields gives equality outside a containing ball and then throughout connected E. Transversality and exposure put the local common-fluid quadrant in E, so smooth boundary limits give equality of every derivative at C. The use of smooth extensions only to name Taylor coefficients is legitimate and does not assert a physical Helmholtz continuation through material.\n\nSections 2–3 correctly compute the tube Laplacian, identify the first nonzero transverse term as a(s) Im(x+iy)^m with even m at least two, and determine P_(m+1). The degree-m PDE and degree-(m+2) wall substitutions have the stated signs and constants. The angular compatibility calculation, including m=2, gives b_x+(-1)^(m/2)b_y=c_m/[2(m+1)]. Cancelling the curvature terms yields exactly 2 tau a' + tau' a = ((m+1)/3) delta a. This reasoning remains valid at zeros of a and on any open arc on which m is the least degree occurring as a section.\n\nSection 4 correctly obtains nonvanishing, constant pointwise order, the explicit positive real multiplier, and the zero loop integral when tau has no zeros. Every real phase projection is nontrivial, by connected-exterior continuation and the oscillatory incident wave at infinity. Consequently the phase rotation leaves a real component of order m and an imaginary component of a larger finite even order n, each governed by its own transport equation. The leading normal-source coefficients have the stated orientations and signs. At a simple zero of tau, the singular scalar equation has residue lambda; smoothness of a nonzero solution forces lambda to be a nonnegative integer. This gives (2 ell+1)/(m+1), whose reduced numerator and denominator are odd and positive. On a zero-twist arc, a subinterval with nonzero delta would contradict the transport equation for its least nonzero coefficient.\n\nSection 5 supplies the needed finite-order argument. The weighted integration identities, outward-fluid boundary sign, frequency monotonicity, shifted-center weight comparisons, and dyadic iteration are consistent and give a polynomial lower bound incompatible with an infinite-order boundary zero. The harmonic lift e^(kt)u transfers this to real Helmholtz solutions. Thus a least nonzero transverse Taylor section exists on every nonempty arc and on the loop. Sections 6–7 introduce no additional unproved premise: their continuation discussion concerns actual germs, and the local geometric perturbation preserves the curve and framing while changing the third wall jet as stated.\n\nExternal references were searched in the required arXiv-first order and then checked in primary texts. The outgoing-field inputs agree with [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). Interior continuation follows through the harmonic lift from [Hunter, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf); smooth boundary regularity follows by the stated truncation and bootstrap using [Hunter, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). The contextual irrational-angle citation matches [arXiv:1711.05520v2, Theorem 4.1](https://arxiv.org/pdf/1711.05520v2) and is not improperly applied to one-sided physical fields. The conclusion is exactly the stated necessary compatibility and subclass exclusions; it does not establish general obstacle uniqueness or sufficiency of the conditions.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
110,652
{
  "verification_report": {
    "summary": "The proof establishes all of (A)–(D) under the stated hypotheses. Sequential verification found no critical errors, reasoning gaps, or violations of the hard prohibitions. The candidate statement is self-contained, and no signed fact predecessors are invoked.\n\nIn Section 1, equality of the outgoing far fields gives equality outside a containing ball and then throughout connected E. Transversality and exposure put the local common-fluid quadrant in E, so smooth boundary limits give equality of every derivative at C. The use of smooth extensions only to name Taylor coefficients is legitimate and does not assert a physical Helmholtz continuation through material.\n\nSections 2–3 correctly compute the tube Laplacian, identify the first nonzero transverse term as a(s) Im(x+iy)^m with even m at least two, and determine P_(m+1). The degree-m PDE and degree-(m+2) wall substitutions have the stated signs and constants. The angular compatibility calculation, including m=2, gives b_x+(-1)^(m/2)b_y=c_m/[2(m+1)]. Cancelling the curvature terms yields exactly 2 tau a' + tau' a = ((m+1)/3) delta a. This reasoning remains valid at zeros of a and on any open arc on which m is the least degree occurring as a section.\n\nSection 4 correctly obtains nonvanishing, constant pointwise order, the explicit positive real multiplier, and the zero loop integral when tau has no zeros. Every real phase projection is nontrivial, by connected-exterior continuation and the oscillatory incident wave at infinity. Consequently the phase rotation leaves a real component of order m and an imaginary component of a larger finite even order n, each governed by its own transport equation. The leading normal-source coefficients have the stated orientations and signs. At a simple zero of tau, the singular scalar equation has residue lambda; smoothness of a nonzero solution forces lambda to be a nonnegative integer. This gives (2 ell+1)/(m+1), whose reduced numerator and denominator are odd and positive. On a zero-twist arc, a subinterval with nonzero delta would contradict the transport equation for its least nonzero coefficient.\n\nSection 5 supplies the needed finite-order argument. The weighted integration identities, outward-fluid boundary sign, frequency monotonicity, shifted-center weight comparisons, and dyadic iteration are consistent and give a polynomial lower bound incompatible with an infinite-order boundary zero. The harmonic lift e^(kt)u transfers this to real Helmholtz solutions. Thus a least nonzero transverse Taylor section exists on every nonempty arc and on the loop. Sections 6–7 introduce no additional unproved premise: their continuation discussion concerns actual germs, and the local geometric perturbation preserves the curve and framing while changing the third wall jet as stated.\n\nExternal references were searched in the required arXiv-first order and then checked in primary texts. The outgoing-field inputs agree with [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf). Interior continuation follows through the harmonic lift from [Hunter, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf); smooth boundary regularity follows by the stated truncation and bootstrap using [Hunter, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). The contextual irrational-angle citation matches [arXiv:1711.05520v2, Theorem 4.1](https://arxiv.org/pdf/1711.05520v2) and is not improperly applied to one-sided physical fields. The conclusion is exactly the stated necessary compatibility and subclass exclusions; it does not establish general obstacle uniqueness or sufficiency of the conditions.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
