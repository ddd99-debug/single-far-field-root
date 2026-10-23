# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

The placement of the off-diagonal entry is a convention; its determinant
and the quadratic minimum used below are unaffected. All sphere norms and
integrals use ordinary area. We derive its original-wall expression,
including the $K^2p$ source term, its strict comparison with the forward
loss, and the precise physical equality case. The latter is stronger than
an arbitrary-data Cauchy–Schwarz estimate: except for axial incidence on an
obstacle invariant under this exact rotation, the matrix is positive
definite. At the exact cosine collar of fact 8648267cb5989c98 we also obtain
a quantified local ORIGINAL WALL source mismatch for these two derivatives.

These controls do not by themselves give the signed lower estimate for

\[
L_j(s)\quad\hbox{or}\quad R_K(s)=-I_K-W_{K,\mathrm{rest}}.
\]

Section 9 records the exact conditional consumer and its retained joint kernel.

## 2. Complete own-exterior Green pairing and original source representation

Let $v$ be any smooth outgoing Helmholtz solution in this one original
exterior, with complete wall data $f=v|_\Gamma$, $g=\partial_\nu v$, and
centered far field $F_{v,o}$. Direct Green identities give

\[
\int_\Gamma f\overline q
=\overline c\,F_{v,o}(d)
-i\beta\int_{S^2}F_{v,o}\overline {F_o}.
\tag{2.1}
\]

Here is the single-exterior reconstruction rather than an enlargement of
the nested statement of fact ccec61f8b1a236b2. On the region between the
complete wall and a large sphere, integrate

\[
\overline U(\Delta+k^2)v-v(\Delta+k^2)\overline U=0.
\]

The fluid inner normal is $-\nu$, so its wall contribution is

\[
\int_\Gamma f\overline q.
\]

The part of the outer Green flux containing $\overline p$ equals

\[
-\overline c\,F_{v,o}(d).
\]

To verify the sign, the outgoing exterior representation is

\[
v(x)=\int_\Gamma
\{f(y)\partial_{\nu_y}\Phi_k(x-y)-\Phi_k(x-y)g(y)\}\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{2.2}
\]

Its original-origin far field is

\[
F_v(\omega)=\int_\Gamma
[-ik(\omega\cdot\nu)f-g]e^{-ik\omega\cdot y}\,dS_y.
\]

Applying Green with the entire plane produces precisely the negative of
this expression in the outer flux. The outgoing/incoming part involving

\[
\overline s\,\partial_Rv-v\partial_R\overline s
\]

has limit

\[
\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
=i\beta\int F_{v,o}\overline {F_o}.
\]

This proves (2.1), with no shell, crossing continuation, or hidden-fluid
identification. Fixed-order differentiated far-field expansions follow
by differentiating (2.2) on a fixed enclosing surface; all its densities
are smooth and fixed.

The actual density $q$, not a free layer density, obeys

\[
s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
\qquad
F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
\tag{2.3}
\]

For example, insert $s|_\Gamma=-p$ and

\[
\partial_\nu s=q-\partial_\nu p
\]

in (2.2). The remaining plane representation is zero for $x\in G$,
giving (2.3). For x in the material, the exterior Green representation of s is zero.
Its densities are f=-p and g=q-partial_nu p. Hence
0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
The interior representation of the entire plane is
p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
\[
\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
\tag{2.4}
\]
Both formulas hold on every material component. This proves the interior
source identity without an assertion of analyticity through the wall.
If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
makes the extension locally H^1. For a compactly supported smooth test
function \(\psi\), integration by parts twice on G with inner normal
\(-\nu\) gives
\[
\langle(\Delta+k^2)\widetilde U,\psi\rangle
=\int_G U(\Delta+k^2)\psi
=\int_\Gamma q\psi.
\]
The term involving U times a normal derivative vanishes on the wall.
This is exactly the stated distributional equation.

No invertibility of the real-frequency single-layer trace has been used.
Any resonant nullspace of that trace remains; the physical $q$ is fixed
by the original solution and its normal derivative.

For the two original obstacles, (2.3)–(2.4) are two separate equations with
their own $q_j$. Equality of $F$ identifies their outgoing layer fields
in $E$; differentiation there is legitimate. A compact relative field

\[
\widetilde U_1-\widetilde U_2
\]

retains the difference on bounded common-fluid components and the actual
single field on each symmetric-difference component. Applying $K$ or

\[
\mathcal D
\]

to that distribution differentiates its two original surface sources; it
does not erase either source or any internal fluid component.

## 3. Nonaxial torque, its forward term, and center correction

Define the complete torque and the original wall source pairing

\[
W_K=\int_\Gamma\kappa|q|^2,
\qquad B_K=\int_\Gamma(Kp)\overline q,
\qquad z_K=\overline c\,(K_SF_o)(d).
\]

Equation (2.1) applied to $v_K$ gives

\[
W_K-B_K=z_K-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.
\tag{3.1}
\]

The complete nonaxial source can be evaluated from (2.3). Put

\[
b=a\times d,\qquad z=y-o.
\]

Then

\[
Kp(y)=-ik(b\cdot z)c e^{ikd\cdot z},
\]

whereas

\[
(K_SF_o)(d)=ik\int_\Gamma (b\cdot z)e^{-ikd\cdot z}q(y)dS_y.
\]

Consequently

\[
B_K=c\,\overline{(K_SF_o)(d)}=\overline {z_K}.
\tag{3.2}
\]

Combining (3.1) and (3.2), rather than deleting $Kp$, gives

\[
\boxed{
W_K=2\operatorname{Re}z_K
-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.}
\tag{3.3}
\]

The integral is purely imaginary by integration by parts on the complete
sphere. This formula retains both signs of the angular spectrum and its
zero channel. With $K_SF_{o,m}=imF_{o,m}$, it reads

\[
W_K=2\operatorname{Re}z_K+\beta\sum_{m\in\mathbb Z}m\|F_{o,m}\|_2^2.
\tag{3.4}
\]

Smoothness of the actual far field justifies the weighted sum; no angular
mode is projected away. If $d\parallel a$, $Kp=0$, and $K_S$ has zero
tangent vector at $d$; hence $z_K=0$, while the scattered signed sum
in (3.4) remains.

The center correction in original-origin variables is

\[
e^{-ik\omega\cdot o}K_SF_o
=K_SF-ik(a\times o)\cdot\omega\,F.
\tag{3.5}
\]

In particular, the forward term is

\[
z_K=(K_SF)(d)-ik(a\times o)\cdot d\,F(d).
\tag{3.6}
\]

As a calibration, the complete force vector is

\[
\mathbf Q=\int_\Gamma\nu|q|^2
=-\beta k\int_{S^2}(d-\omega)|F(\omega)|^2d\omega.
\tag{3.7}
\]

It follows from (2.1) applied to

\[
ik(d\cdot e)U-e\cdot\nabla U
\]

for every real constant vector $e$. Formula (2.1) with $v=s$ and (2.3)
also gives the optical identity

\[
\operatorname{Im}F(d)=\gamma\|F\|_2^2.
\tag{3.8}
\]

Using (3.8) in (3.3)–(3.6) verifies

\[
W_{K,o}-W_{K,0}=-(a\times o)\cdot\mathbf Q,
\tag{3.9}
\]

as required directly by $a\times(x-o)=a\times x-a\times o$.
This sign check uses the full incident-response term, not only radiation.

For equal data, (3.2) makes the source pairings on the two walls the SAME
number, and (3.3) makes their complete torques the SAME number. Thus this
scalar source elimination reconstructs the accepted common torque balance;
it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.

## 4. The complete mixed boundary form, including its source terms

Write the tangential parts as

\[
d_T=d-\delta\nu,\qquad X_T=X-\kappa\nu.
\]

There is no division by $q$. Define the two real phase-current densities

\[
j_d=\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q),
\qquad j_K=\operatorname{Im}(\overline q\,X_T\cdot\nabla_\Gamma q).
\tag{4.1}
\]

They are smooth across every critical zero of $q$.

For a real Killing field $Y$, differentiating the Dirichlet condition
and the Helmholtz equation at the original wall gives

\[
\partial_\nu(Y\cdot\nabla U)
=Y_T\cdot\nabla_\Gamma q-h_\Gamma(Y\cdot\nu)q.
\tag{4.2}
\]

Indeed the tangential Hessian trace is $h_\Gamma q$, the normal second
derivative is $-h_\Gamma q$, the mixed Hessian with a tangent vector $T$
is $Tq$, and $(\partial_\nu Y)\cdot\nu=0$ for a Killing field. These
identities follow by twice differentiating $U|_\Gamma=0$, with the
second fundamental form convention

\[
\mathrm{II}(T_1,T_2)=(\partial_{T_1}\nu)\cdot T_2.
\]

Thus the actual derivative Cauchy data are

\[
\begin{aligned}
g_D:=\partial_\nu v_D
 &=ikq-d_Tq+h_\Gamma\delta q,\\
g_K:=\partial_\nu v_K
 &=X_Tq-h_\Gamma\kappa q-\partial_\nu P.
\end{aligned}
\tag{4.3}
\]

Here $d_Tq$ and $X_Tq$ abbreviate the respective tangential derivatives.

For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives

\[
\int_\Gamma(\overline f_\ell g_m-f_m\overline g_\ell)
=i\beta\int_{S^2}F_m\overline {F_\ell}.
\tag{4.4}
\]

Its diagonal is

\[
\operatorname{Im}\int_\Gamma\overline f_\ell g_\ell
=\gamma\|F_\ell\|_2^2.
\tag{4.5}
\]

Inserting the FULL $f_K=\kappa q-P$ and (4.3), the mixed left side is

\[
\begin{split}
\int_\Gamma(\overline f_D g_K-f_K\overline g_D)
={}&\int_\Gamma[-\delta\overline q X_Tq
                  +\kappa q\,d_T\overline q+ik\kappa|q|^2]\\
&+\int_\Gamma\overline q\,[(d\cdot\nabla-ik)P].
\end{split}
\tag{4.6}
\]

To check the second line, before integration by parts it is

\[
\int_\Gamma[\delta\overline q\,\partial_\nu P
-ikP\overline q-Pd_T\overline q+h_\Gamma\delta P\overline q].
\]

Using

\[
\operatorname{div}_\Gamma d_T=-h_\Gamma\delta
\]

on the COMPLETE closed wall gives exactly the second line in (4.6).
For the actual coefficient-one plane,

\[
(d\cdot\nabla-ik)Kp=0,
\tag{4.7}
\]

because $Kp=-ik[b\cdot(x-o)]p$ and $b\cdot d=0$. The source therefore
cancels in this particular mixed form for a derived reason. It has not been
set to zero before the own-exterior calculation. In particular (4.7) does
not assert $Kp=0$.

Let

\[
Q_b=\int_\Gamma(b\cdot\nu)|q|^2,
\quad J=\int_\Gamma(\delta j_K+\kappa j_d),
\quad M_{DK}=kW_K-J.
\tag{4.8}
\]

The real part of (4.6) is

\[
\frac12\int_\Gamma(X_T\delta-d_T\kappa)|q|^2
=-\frac12Q_b.
\]

Here the symmetric second fundamental form cancels and

\[
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.
\tag{4.9}
\]

The imaginary part of (4.6) is $M_{DK}$. Consequently

\[
\boxed{Z=\frac{M_{DK}}2+\frac{iQ_b}{4}.}
\tag{4.10}
\]

On the sphere, this is also checked directly from

\[
K_Sw=b\cdot\omega,
\quad \operatorname{Re}\int w(K_SF_o)\overline {F_o}
=-\frac12\int(b\cdot\omega)|F_o|^2,
\]

and

\[
\int H\overline A=-ik\int w(K_SF_o)\overline {F_o}.
\]

In particular

\[
M_{DK}=\beta k\operatorname{Im}\int w(K_SF_o)\overline {F_o},
\quad Q_b=\beta k\int(b\cdot\omega)|F_o|^2.
\tag{4.11}
\]

There is a second direct source check of the entire complex mixed identity.
The field \(v_{DK}=\mathcal D KU\) is outgoing because
\(\mathcal D Kp=0\). Its far field is \(ik wH\), whose forward value is zero.
The actual complete wall trace is

\[
f_{DK}=ik\kappa q-\delta X_Tq-\kappa d_Tq
 +[h_\Gamma\delta\kappa-b\cdot\nu-\mathrm{II}(d_T,X_T)]q.
\tag{4.11a}
\]

Indeed \(d\cdot\nabla(KU)=(a\times d)\cdot\nabla U+
\nabla^2U(d,X)\), and the full normal/tangential Hessian decomposition
gives (4.11a). Since
\(d_T\kappa=b\cdot\nu+\mathrm{II}(d_T,X_T)\), integrating
\(\int f_{DK}\bar q\) once on the COMPLETE wall gives exactly the right
side of (4.6). Equation (2.1) for \(v_{DK}\) gives
\(\beta k\int wH\overline{F_o}\), the same complex right side as (4.4).
Thus both the transverse-force real part and the phase-current imaginary
part have been checked by a source-matched second-order derivative of the
same original field.

For the diagonal translation entry, (4.3)–(4.5) give

\[
\boxed{E_D=\int_\Gamma\delta(j_d-k|q|^2).}
\tag{4.12}
\]

For the diagonal rotation entry, expanding (4.5), using

\[
\operatorname{div}_\Gamma X_T=-h_\Gamma\kappa,
\]

and integrating once gives

\[
\boxed{E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}\int_\Gamma(K^2p)\overline q.}
\tag{4.13}
\]

The other source term is

\[
\operatorname{Im}\int_\Gamma\overline P\,\partial_\nu P=0,
\]

by Green inside the original material, since the entire field $P=Kp$
satisfies Helmholtz. Every component of the material is included. Explicitly,
with $z=x-o$,

\[
K^2p=[ik\{a(a\cdot d)-d\}\cdot z-k^2(b\cdot z)^2]p.
\tag{4.14}
\]

This source must also be kept under further differentiation: although
\(\mathcal D Kp=0\), the exact next commutator is
\[
\mathcal D K^2p=ik|a\times d|^2p.
\tag{4.14a}
\]
It follows by differentiating the polynomial in (4.14) along \(d\).
In particular the nonaxial calculation does not license a closure claim
that every iterated rotational derivative is annihilated by \(\mathcal D\).

Thus (4.13) uses only the original plane, its spatial derivatives, and the
actual original $q$. It requires no second incident direction. From (2.3),

\[
\int_\Gamma(K^2p)\overline q
=-c\,\overline{(K_S^2F_o)(d)},
\]

so the equivalent forward-source expression is

\[
E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}[\overline c(K_S^2F_o)(d)].
\tag{4.15}
\]

Both (4.13) and (4.15) retain the complete source contribution.

## 5. A strict comparison with the original forward loss

The full forward loss is

\[
\mathrm{Fwd}=\beta k\int_{S^2}w|F_o|^2
=\frac{k^2}{8\pi^2}\int(1-d\cdot\omega)|F|^2>0.
\tag{5.1}
\]

The strict inequality holds for every nonempty original obstacle. If $F=0$,
outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
the wall. A nonzero continuous far field cannot be supported at one point.

The original $d$-force is

\[
Q_d:=\int_\Gamma\delta|q|^2=-\mathrm{Fwd}.
\tag{5.2}
\]

Moreover,

\[
E_D=\gamma k^2\int w^2|F_o|^2
=k\vartheta_D\mathrm{Fwd},
\qquad
\vartheta_D=\frac{\int w^2|F_o|^2}{2\int w|F_o|^2}.
\tag{5.3}
\]

Since $0\le w\le2$ and $w(2-w)>0$ away from $\{d,-d\}$,

\[
0<\vartheta_D<1.
\tag{5.4}
\]

This factor is proved for the unchanged full source and all its angular
channels; it is not a parameter containing an unbounded error. The exact
strict gap is

\[
\boxed{
\mathrm{Fwd}-\frac{E_D}{k}
=\gamma k\int[1-(d\cdot\omega)^2]|F_o|^2
=-\frac1k\int_\Gamma\delta j_d>0.}
\tag{5.5}
\]

Thus the complete wall transport moment satisfies

\[
\int_\Gamma(d\cdot\nu)
\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q)<0.
\tag{5.6}
\]

It is a phase-sensitive source constraint, separate from the pressure
moment (5.2). No sign for its contribution on a small wall portion follows.

The full Gram bound, now with its precise physical wall terms, is

\[
\boxed{M_{DK}^2+\frac{Q_b^2}{4}\le4E_DE_K
=4\vartheta_D k\mathrm{Fwd}\,E_K.}
\tag{5.7}
\]

Unlike the scalar torque equality, (4.12), (4.13), and (5.7) retain tangential
phase currents of the actual density. They are nevertheless consequences
of the original full source equations, not additional measured information.
Whether two-wall geometry forces an incompatible sign remains a separate
question.

## 6. The physical equality case: no nonaxial scattered rotation character

The following proof gives a source restriction beyond merely writing a
nonnegative abstract Gram form.

**Physical equality claim.** For any one obstacle satisfying Section 1, equality in
(5.7) occurs if and only if \(d\parallel a\) and the obstacle is invariant
under all rotations about the line \(o+\mathbb R a\). In that case \(H=0\),

\[
E_K=Z=0,\qquad E_D>0.
\]

In every other case the matrix (1.3) is positive definite. This is the equality assertion in part 3 of the statement.

Since \(A\ne0\), equality in its Cauchy–Schwarz determinant means

\[
K_SF_o=\zeta\,ik(1-d\cdot\omega)F_o
\tag{6.1}
\]

for some constant \(\zeta\in\mathbb C\). No angular spectral support has
been assumed. Integrating against \(\overline{F_o}\) on the COMPLETE
sphere, the left side is purely imaginary because \(K_S^*=-K_S\).
The right side has real part

\[
-k\,\operatorname{Im}\zeta\int w|F_o|^2.
\]

The integral is strictly positive by (5.1). Therefore

\[
\zeta\in\mathbb R.
\tag{6.2}
\]

Outgoing uniqueness on the original connected \(G\) now gives
\(Ks=\zeta\mathcal Ds\), or

\[
Ys=ik\zeta s,\qquad
Y_{\rm vec}=a\times(x-o)+\zeta d,\quad Y=Y_{\rm vec}\cdot\nabla.
\tag{6.3}
\]

The vector field underlying \(Y\) is a REAL affine Killing field. It has
a complete smooth flow on physical space.

Here is the crucial physical wall argument. If \(Y_{\rm vec}\cdot\nu\ne0\) at an
original boundary point, its flow from a sufficiently small wall patch,
for one sign of small time, maps diffeomorphically into an open part of
the OWN exterior. Along each such flow line, (6.3) and the smooth wall
trace \(s=-p\) give

\[
|s|=|p|=1.
\]

The phase rate \(k\zeta\) is real by (6.2), so the modulus is preserved.
Thus \(s\) has nonzero constant modulus on an open fluid set.

An outgoing Helmholtz field cannot have that property. On a small ball
inside the open set write \(s=e^{i\phi}\) with real smooth phase. Helmholtz
gives

\[
\Delta\phi=0,\qquad |\nabla\phi|^2=k^2,
\]

and hence

\[
0=\Delta|\nabla\phi|^2=2|\nabla^2\phi|^2.
\]

Thus \(s=e^{i(\xi\cdot x+c_0)}\) on that ball, with \(|\xi|=k\).
Interior real analyticity and connectedness extend this equality to all
of \(G\), contradicting outgoing decay. For completeness, interior
analyticity follows directly from Green representation on a small ball:
the kernels integrated on its boundary sphere are real analytic with
uniformly convergent local series at points strictly inside the sphere.
No boundary analyticity or physical continuation through material is used.

We conclude

\[
\kappa+\zeta\delta=0\quad\hbox{on the COMPLETE original wall}.
\tag{6.4}
\]

Meanwhile \(Ks=\zeta\mathcal Ds\), evaluated on that wall with the FULL
traces (1.2), gives

\[
(\kappa+\zeta\delta)q=Kp.
\tag{6.5}
\]

Combining (6.4) and (6.5), without dividing by \(q\), forces \(Kp=0\)
everywhere on \(\Gamma\). If \(a\times d\ne0\), the plane formula

\[
Kp=-ik[(a\times d)\cdot(x-o)]p
\]

puts the entire original boundary in the affine plane
\((a\times d)\cdot(x-o)=0\). This is impossible for a nonempty bounded open
material: the maximum and minimum of this nonconstant linear coordinate
on its compact closure occur on the boundary, so a constant boundary
coordinate would force the open material into that plane. Thus

\[
d\parallel a.
\tag{6.6}
\]

In the axial case the flow of \(Y\) in (6.3) rotates about \(o+\mathbb R a\)
and translates with constant axial velocity \(\zeta d\). Condition (6.4)
makes it tangent to the complete compact wall. Its flow therefore stays
on that wall for all real times: the intrinsic flow on a compact smooth
manifold is complete and agrees with the ambient affine flow. But the
axial coordinate of any orbit changes linearly at rate
\(\zeta(a\cdot d)\). Boundedness of the wall forces \(\zeta=0\).
Consequently \(Ks=0\) and \(X\) is tangent to the wall. The full rotation
flow preserves the wall and its material side, so \(D\) is invariant under
this exact rotation.

Conversely, if \(D\) is rotation invariant and \(d\parallel a\), the plane
is invariant under those rotations. Rotating the original solution and
using outgoing uniqueness gives \(Ks=0\). This yields \(H=0\) and the
claimed exceptional rank-one matrix. This proves the complete equality classification.

The same wall argument also proves a useful formulation of the source
rigidity. If for a real center \(o'\) and real number \(m\) the ACTUAL
scattered field satisfies

\[
[a\times(x-o')]\cdot\nabla s=im s,
\tag{6.7}
\]

then this real rotation is tangent to the entire wall. Tangentially
differentiating \(p+s=0\) gives
\(k\,d\cdot[a\times(x-o')]=m\) on the complete wall. Bounded nonempty
material again forces \(a\times d=0\), after which \(m=0\).
Tangency gives invariance of the complete wall under this rotation.
A continuous interior orbit cannot cross that invariant wall, and the
inverse flow gives equality of the rotated and original material.
Thus D is invariant about \(o'+\mathbb R a\). Thus the
nonaxial unit plane permits no scattered field with a single real
rotation character. Positive and negative \(m\), and the zero character,
are all included. The proof of the matrix claim above did not need to
project to any such channel.

In the exact cosine collar of accepted fact 8648267cb5989c98, the actual
second wall has

\[
\kappa_2=\sigma\tau\,\beta_\theta/N_\tau,\qquad
\beta_\theta=g'(\theta)\rho^4+O(\rho^6),\qquad
g(\theta)=\epsilon\cos(r\theta).
\]

Thus it is not invariant under this rotation, since \(g'\not\equiv0\).
The common radiation matrix for a hypothetical original pair in those
FULL accepted hypotheses is consequently positive definite even for
axial incidence. In particular

\[
M_{DK}^2+Q_b^2/4<4E_DE_K.
\tag{6.8}
\]

This is strictness for these two physical derived fields. It is not a sign for the torque or for the remaining wall.

## 7. A quantified original-wall mismatch in the exact accepted collar

This section uses fact 8648267cb5989c98 at its complete printed scope:
exact cosine walls, both possible angles and actual sides, full metric,
actual lower jet, strict slope, full-circle common-fluid sector, and no
other wall in the collar. It does not assert that general smooth X has
such a collar. Its established leading jet and normal formulas are used
as verified premises; no formal seed is substituted for the physical field.

Write $n_*\in\{3,6,\ldots\}$ for the actual least transverse order called

\[
q\quad\hbox{in part 4 of that accepted statement}.
\]

Keep its $\rho$, $\theta$, $R_c$, $\alpha$, $\sigma$, $\tau$,
and $\Gamma_2^s$. The actual normal derivative has

\[
q_2(\theta,\rho)=\rho^{n_*-1}Q(\theta)+O(\rho^{n_*}),
\qquad Q\not\equiv0,
\tag{7.1}
\]

uniformly with the derivatives used here. The leading $Q$ is a fixed
nonzero constant multiple of the accepted leading $A(\theta)$, because

\[
\partial_{\nu_2}U=-\sigma\tau n_*\cos(n_*\beta_0)
\rho^{n_*-1}A(\theta)+O(\rho^{n_*}),
\]

where $\beta_0=\alpha+(1-\tau)\pi/2$ and the cosine equals $+1$ or

\[
-1.
\]

The original surface area is

\[
dS_2=R_c(1+O(\rho))\,d\rho\,d\theta.
\]

Also

\[
\delta_0(\theta):=\delta_2(\theta,0)
=-\sigma[\sin\alpha\,d\cdot e_r(\theta)
                  +\cos\alpha\,a\cdot d].
\tag{7.2}
\]

The product $\delta_0Q$ is not identically zero. For nonaxial $d$, the
first factor is a nontrivial trigonometric polynomial with isolated zeros;
for axial $d$, it is the nonzero constant

\[
-\sigma\cos\alpha\,(a\cdot d).
\]

No quotient by this product is taken.

Define the exact local source mismatch of the two ACTUAL outgoing fields

\[
\mathcal B_s=\inf_{\zeta\in\mathbb C}
\int_{\Gamma_2^s}|f_K-\zeta f_D|^2dS.
\tag{7.3}
\]

It uses the wall values in (1.2), including $-Kp$, on the original wall.

There is a related source-domain obstruction that is important when using
this field in a boundary-control system. On the intersection circle
\(q_2=0\), while \(f_K=-Kp\) is nonzero at some circle points for nonaxial
\(d\). Thus \(f_K\) cannot be written as a smooth scalar normal velocity
times \(q_2\), even allowing a complex scalar function. It is the legitimate
outgoing derivative \(Ks_2\) with its inhomogeneous original-plane trace;
it is not a rotation shape control with the original plane term deleted.
The axial case has \(Kp=0\) and is treated separately below.

For nonaxial $d$,

\[
f_K=B_0(\theta)+O(\rho),\qquad
B_0=-Kp|_{\rho=0},
\]

while

\[
f_D=-\rho^{n_*-1}\delta_0Q+O(\rho^{n_*}).
\]

On the circle

\[
\|B_0\|_{L^2(d\theta)}^2
=\pi k^2R_c^2|a\times d|^2.
\tag{7.4}
\]

Let $m=n_*-1\ge2$. The exact minimization formula

\[
\mathcal B_s=
\|f_K\|_{L^2(\Gamma_2^s)}^2
-\frac{|\langle f_K,f_D\rangle_{L^2(\Gamma_2^s)}|^2}
       {\|f_D\|_{L^2(\Gamma_2^s)}^2}
\tag{7.5}
\]

and the three leading radial integrals give

\[
\mathcal B_s\ge
R_c s\|B_0\|_2^2\frac{m^2}{(m+1)^2}+O(s^2).
\tag{7.6}
\]

More precisely the leading subtraction contains

\[
\frac{2m+1}{(m+1)^2}
\frac{|\langle B_0,-\delta_0Q\rangle|^2}{\|\delta_0Q\|_2^2},
\]

which is at most that coefficient times $\|B_0\|_2^2$. Thus for every
sufficiently small $s>0$, depending on this actual fixed field,

\[
\boxed{
\mathcal B_s\ge
\frac{\pi k^2R_c^3}{2}
\frac{(n_*-1)^2}{n_*^2}|a\times d|^2s>0.}
\tag{7.7}
\]

The use of the exact minimization formula controls all $\zeta$, including
minimizers growing like $s^{-m}$; no remainder uniformity in an unbounded

\[
\zeta
\]

has been assumed.

For axial $d$, $P=Kp=0$, but the nonrotating second wall still gives

\[
\begin{aligned}
f_D&=\rho^{n_*-1}C_D(\theta)+O(\rho^{n_*}),
&C_D&=-\delta_0Q,\\
f_K&=\rho^{n_*+4}C_K(\theta)+O(\rho^{n_*+5}),
&C_K&=\sigma\tau g'(\theta)Q(\theta).
\end{aligned}
\tag{7.8}
\]

Both $C_D$ and $C_K$ are nonzero functions. For $m=n_*-1$ and

\[
\ell=n_*+4,
\]

the same minimization gives the lower leading coefficient

\[
R_c\|C_K\|_2^2
\left[\frac1{2\ell+1}
-\frac{2m+1}{(m+\ell+1)^2}\right]
=\frac{25R_c\|C_K\|_2^2}
       {(2n_*+9)(2n_*+4)^2}.
\]

Therefore for all sufficiently small $s>0$,

\[
\boxed{
\mathcal B_s\ge
\frac{25R_c\|C_K\|_2^2}
 {2(2n_*+9)(2n_*+4)^2}s^{2n_*+9}>0.}
\tag{7.9}
\]

This supplies a local physical reason for the strict matrix in the axial
case too, with all radiation modes retained. These are estimates on the
complete small wall portion of the SAME field. They are not a short-arc
observability assertion or an arbitrary-data continuation bound.

They also expose a limit. A positive lower bound on $\mathcal B_s$ is a
boundary source mismatch, not by itself a numerical lower bound on

\[
E_K-|Z|^2/E_D
=\gamma\inf_\zeta\|H-\zeta A\|_2^2.
\tag{7.10}
\]

For this fixed two-dimensional outgoing span a finite boundary-to-far
comparison constant exists, by injectivity and finite dimensionality.
Defining that constant from the inverse radiation matrix would be
circular as a new quantitative estimate. No uniform or unproved bound on
it is inserted here. In particular (7.7)–(7.9) do not turn the collar
pressure into a global torque lower bound by shrinking $s$.

## 8. A genuine physical-source bound for the rotational norm

The norm introduced by (5.7) has an exact domain and source:

\[
E_K=\gamma\|F_{v_K,o}\|_2^2,
\qquad
v_K=Ks\text{ in the original }G,
\quad v_K|_\Gamma=\kappa q-Kp.
\]

It is not the norm of arbitrary cap data. Differentiating the actual
source representation (2.3) yields

\[
H(\omega)=ik\int_\Gamma
[(a\times\omega)\cdot(y-o)]e^{-ik\omega\cdot(y-o)}q(y)dS_y.
\]

Cauchy–Schwarz on the complete original wall, followed by the exact sphere
integral of a squared linear coordinate, gives

\[
\boxed{
E_K\le\frac{k^3}{12\pi}
\left(\int_\Gamma|a\times(y-o)|^2dS_y\right)
\|q\|_{L^2(\Gamma)}^2.}
\tag{8.1}
\]

Indeed

\[
\int_{S^2}|(a\times\omega)\cdot z|^2d\omega
=\frac{4\pi}{3}|a\times z|^2.
\]

The remaining density is the physical original response, explicitly

\[
q=\partial_\nu p-\Lambda_G(p|_\Gamma),
\tag{8.2}
\]

where $\Lambda_G$ is the complete outgoing own-exterior Dirichlet-to-Neumann
map with normal $\nu$. This map is well defined at the fixed real $k$
by exterior uniqueness; (8.2) is just the actual scattered boundary datum

\[
s|_\Gamma=-p.
\]

Thus (8.1) is an actual-source norm bound; it does not invert a resonant
interior single-layer operator or assume that arbitrary far fields control
arbitrary boundary densities. It has no generally small coefficient relative
to $\mathrm{Fwd}$. Replacing its right side by a collar quantity or by

\[
o(\mathrm{Fwd})
\]

would require a further original-pair estimate, absent here.

## 9. Use with the complete remainder and the exact first unpaid inequality

Now retain ALL hypotheses and notation of fact 8648267cb5989c98 for the
original equal-data pair. Its verified relation is

\[
W_K=T_K(s)+W_{K,\mathrm{rest}},\qquad
|T_K(s)|\le MsP_s,
\tag{9.1}
\]

Here the accepted (K4) identity is
\[
I_K=\int_{S_R}\overline u(\Lambda_{\rm out}-\Lambda_{\rm out}^*)Ku
 -2\operatorname{Re}\int_{S_R}(Ku)\overline{b_p}=-W_K,
\quad b_p=(\partial_R-\Lambda_{\rm out})p.
\]
This is the source pairing defined in part 6 of the statement and
retains the plane and radiation contributions. The $M$ on the right
of (9.1) is the accepted geometric constant. The mixed
wall functional from (4.8) is the distinct quantity

\[
M_{DK}:=kW_K-J.
\]

Combining (9.1) with the COMPLETE joint bound gives

\[
\boxed{
|kW_{K,\mathrm{rest}}-J|
\le kMsP_s+
\sqrt{4\vartheta_D k\mathrm{Fwd}\,E_K-Q_b^2/4}.}
\tag{9.2}
\]

Under the exact collar, the square-root term is strictly larger than

\[
|M_{DK}|,
\]

by Section 6. The expression under the root is nonnegative by (5.7).
Equations (4.13), (4.15), and (8.1) specify and bound its complete physical
rotational norm, with all $p$, $q_j$, whole-wall, and geometric factors
retained. Formula (9.2) is an explicit joint phase-current/source constraint
on the remaining wall, rather than a sourceless angular identity.

It has NOT established either

\[
W_{K,\mathrm{rest}}=O(sP_s),\qquad
W_{K,\mathrm{rest}}\ge0,
\]

or a conflicting lower bound for $|-I_K-W_{K,\mathrm{rest}}|$. The exact
uncontrolled companion is

\[
J=\int_{\Gamma_2}[\delta_2j_{K,2}+\kappa_2j_{d,2}],
\tag{9.3}
\]

together with the explicitly sourced $E_K$. The accepted collar controls
weighted $|q_2|^2$, not this whole-wall tangential current.

For the stated conditional forward consumer, reconstruct the complete stress current in the
one exterior using the extension $(\widetilde V,\widetilde a)$ equal to the
accepted local fields near the collar and to $(d,0)$ near infinity. Its
divergence is

\[
\begin{split}
B={}&[2\operatorname{sym}D\widetilde V
-(\operatorname{div}\widetilde V)I+\widetilde a I]
:\operatorname{Re}(\nabla U\otimes\nabla\overline U)\\
&+[k^2(\operatorname{div}\widetilde V-\widetilde a)
-\tfrac12\Delta\widetilde a]|U|^2.
\end{split}
\]

Integration on the complete own exterior, subtracting the accepted collar
identity, yields

\[
C(s)+L_j(s)=Q_d=-\mathrm{Fwd}.
\tag{9.4}
\]

Here $L_j$ includes the full finite deformation region and the COMPLETE
original wall with its own field. If only the extension changes, its
current difference vanishes near the collar and infinity; the divergence
theorem gives zero change in the combined volume and wall terms. Thus

\[
\Delta L_j=0,\qquad L_1=L_2.
\]

Neither invariance is a new separating estimate.

The strictly smaller, fully sourced loss in (5.3) suggests the concrete
new target

\[
\boxed{L_j(s)\ge-C(s)-E_D/k.}
\tag{9.5}
\]

If the complete two-wall geometry and source equations independently imply (9.5),
then (5.4) and (9.4) contradict each other. This is a conditional source-absorption target
with the proved factor $\vartheta_D<1$.
However (9.5) is NOT proved by the matrix positivity. Using (4.12), (5.2),
and (9.4) shows its exact equivalent wall target:

\[
L_j+C+E_D/k
=\frac1k\int_{\Gamma_j}\delta_j j_{d,j}\ge0.
\tag{9.6}
\]

The original-source calculation (5.5) makes this same quantity strictly
negative. Thus (9.6) names the required NEW two-wall sign, not a consequence
of the source equation. No assumed positivity of it is hidden in the
derivation. The displayed identities give the stated conditional criterion and mixed constraint (9.2); the opposite lower estimate is not asserted.

There is also an exact limitation of the strict individual matrix in the
JOINT two-wall comparison. With \(Z\) as in (1.3), the matrix

\[
\mathsf R=
\begin{pmatrix}
E_D&Z\\ \overline Z&E_K
\end{pmatrix}
\]

represents
\(\gamma\|c_D A+c_KH\|_2^2=c^*\mathsf R c\)
for coefficient columns \(c=(c_D,c_K)^T\).
The radiation norm of the difference of derivative combinations on the
two original exteriors is exactly

\[
\gamma\|(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H\|_2^2
=
\begin{pmatrix}c_1\\c_2\end{pmatrix}^{*}
\begin{pmatrix}\mathsf R&-\mathsf R\\-\mathsf R&\mathsf R\end{pmatrix}
\begin{pmatrix}c_1\\c_2\end{pmatrix}.
\tag{9.7}
\]

Under the exact cosine hypotheses the individual matrix is positive
definite, but (9.7) still has the full two-dimensional diagonal kernel
\(c_1=c_2\). The matching spatial derivatives of the SAME original field
occupy precisely that kernel. Thus positive definiteness of the individual
matrix cannot be used to assert injectivity of the whole joint wall system.
The original wall conditions (1.2), not just radiation positivity, must
enter any new contrary estimate.


## 10. Exact details for the local expansion and complete finite load

This section supplies details at the two places where the preceding
proof uses the accepted collar or a compact deformation.

The collar application is only part 5 of the statement, with every
hypothesis displayed there. Fact 8648267cb5989c98 supplies the actual
analytic germ, its least order n_*, its leading meridian harmonic and
the complete metric/normal/pressure identities. In its statement
"q" denotes this least order; it is n_* here and never the wall density.
Its coefficient A is A_0 here. The H of the metric is H_c and the H of
the radiation matrix is K_SF_o. These different objects are not identified.

To derive the angular expansion directly, divide xi_2 by
e^{i alpha}t and use the Taylor inverse of xi+i a_1 xi^4. Since
exp(3i alpha)=eta is real, this gives
xi_2=e^{i alpha}t[1+iD_geo t^3+ig(theta)t^4+O(t^6)].
The remainder is analytic in t and theta on a full-circle tube,
uniformly with the theta derivatives used here. Hence
rho=|t|(1+O(t^6)), t=tau rho+O(rho^7), and
beta_tau=beta_0+tau D_geo rho^3+g(theta)rho^4+O(rho^6).
Consequently beta_theta=g'(theta)rho^4+O(rho^6),
1/N_tau=rho(1+O(rho^3)), and
kappa_2=sigma tau g'(theta)rho^5+O(rho^7).
The exact physical normal at rho=0 is
nu_2=-sigma(sin(alpha)e_r+cos(alpha)a).
These formulas prove (7.1), (7.2) and (7.8), with the accepted actual
jet and full metric, for both tau and both sigma. The angular function
Q is nonzero because cos(n_*beta_0)=+1 or -1 and A_0 is nonzero.
The zeros of g' are isolated; any continuous Q that is nonzero somewhere
is nonzero on an interval. Therefore ||g'Q||_2>0. The same reasoning
proves ||delta_{00}Q||_2>0, since delta_{00} is either a nonzero
constant or a nonzero trigonometric polynomial with isolated zeros.
In particular neither positive leading coefficient uses division at
a critical point.

For additional precision in (7.5), use the inner product
<f,g>=int f conjugate(g), linear in its first slot. If
f_D=rho^m C_D+O(rho^{m+1}) and
f_K=rho^ell C_K+O(rho^{ell+1}), in the actual measure
R_c(1+O(rho))d rho d theta, then
||f_D||^2=R_c||C_D||^2 s^{2m+1}/(2m+1)+O(s^{2m+2}),
||f_K||^2=R_c||C_K||^2 s^{2ell+1}/(2ell+1)+O(s^{2ell+2}),
<f_K,f_D>=R_c<C_K,C_D>s^{m+ell+1}/(m+ell+1)
                                              +O(s^{m+ell+2}).
The denominator has a strictly positive leading coefficient. Taking
the quotient in (7.5), and then applying
|<C_K,C_D>|^2<=||C_K||^2||C_D||^2, gives the leading positive difference
R_c||C_K||^2[(2ell+1)^-1-(2m+1)/(m+ell+1)^2].
In the nonaxial case ell=0, C_K=B_0 and m=n_*-1, so this difference is
R_c||B_0||^2 m^2/(m+1)^2. In the axial case ell=m+5 it is
25R_c||C_K||^2/[(2n_*+9)(2n_*+4)^2].
Half of each positive leading coefficient is a lower bound for all
s below a fixed positive threshold. This proves the stated constants,
including infima with unbounded minimizing zeta. The circle value
B_0=-ik R_c(d·e_theta)p gives
||B_0||^2=pi k^2R_c^2|a cross d|^2.

For the finite load, the precise variable-scalar current is
T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
-(1/2)|U_j|^2 grad a_tilde, as in the statement. Differentiation using
Delta U_j=-k^2U_j gives exactly the displayed B(U_j); the two
grad a_tilde·grad|U_j|^2 contributions cancel. On every complete
original wall the scalar terms vanish and T(U_j)nu_j=|q_j|^2nu_j.
Outside the deformation region V_tilde=d and a_tilde=0, so B(U_j)=0.
The divergence theorem on the full own exterior truncated by S_R gives
int_{S_R}(T(U_j)d)·omega
 =int_{G_j intersect B_R}B(U_j)+int_Gamma_j(V_tilde·nu_j)|q_j|^2.
The constant-translation stress is divergence-free on the same own
exterior and has wall value (d·nu_j)|q_j|^2, so the left side equals
Q_d. Subtract the accepted identity
C(s)=P_s+int_Omega_s B(U) to obtain C(s)+L_j(s)=Q_d=-Fwd.
Only U_j on its own exterior is used, and Omega_s lies in E.

Such a multiplier extension exists: the physical vector associated to
rho partial_rho is the meridian vector whose complex coordinate is
mathfrak F'(xi)xi with xi=mathfrak F^{-1}(X_c+iY_c). It is smooth
through rho=0 and periodic in theta. Extend it inside a slightly larger
tube and multiply by a real smooth cutoff equal to one near the closed
collar, then interpolate with d; extend a_sigma with the same cutoff.
This alters no field or wall. For two choices the difference current
vanishes near the collar and near infinity. Its integrated divergence
therefore equals minus the complete difference wall term; subtracting
the zero collar integral proves delta L_j=0. Independence of R follows
from B=0 outside the deformation region. Equality of the common F and
common collar gives L_1=L_2. No inference about fields in hidden fluid
appears. Substitution of E_D=int delta j_d-kQ_d gives (9.6).

The joint block identity is simply the squared norm of the difference
of the two physical far-field combinations, with Rmat's stated
off-diagonal convention. A positive definite Rmat annihilates that
difference exactly when c_1-c_2=0. Thus the diagonal complex
two-dimensional kernel remains. This finishes all assertions, including
the explicit scope and conditional nature of the remaining consumer.

