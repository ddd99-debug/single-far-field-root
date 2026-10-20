# R015 MAIN003 — complete-source defect, the retained inner wall, and a nonlinear resonance test

Verdict: **CHECKPOINT**. Date: 2026-10-20 UTC. Original native main
01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; problem cb2d/CB2D-R001-20261016.
RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/ultra; backend weights UNKNOWN.
The original R015 deadline is 2026-10-21T01:14:23Z. This is a research-stage
return, not a round-close or control action. All new mathematics below is
MAIN AUTHOR_RESEARCH, not covered by R002 or R003.

## 1. Actual new input and selection

I fully read C003, R002 and R003's carrying proofs and reports. On the one
later inbox check at 20:22:42Z, P002 was present; I then fully read its
35358-byte proof, result, first-freeze and reading record. Its proof hash is
28ac5320e0df826281a4b11528a7579e3d71bdf17e8b9e41c82c951153f18edd.
No provisional P progress was used as a theorem.

The new attack joins P's **interior full-source defect** to the actual
off-root two-field map, rather than redoing the radial guard or the
reflection response matrix. The calculation produces an exact formula
for the missing inner-wall term. Its tempting positive-pairing conclusion
fails for a specific reason: the same nonzero plane moment is supplied by
BOTH actual sources, even when their far fields differ.

A different nonlinear test then follows the defect through an actual
smooth variation of legal nested materials across resonance. The full
defect jumps while both original forward fields vary continuously. This
refutes using that exact-kernel defect as an automatically continuous
geometry objective. It does not refute P's fixed-geometry criterion or
an augmented kernel/complement method.

There is no new arbitrary-geometry exclusion, no near-root, and no second
equal-data material. These are D-level mechanism results. The explicit
circular calculation below is a test of the proposed interface, not a
radius search, a new circle-uniqueness claim, or another construction seed.

## 2. Frozen confluence and precise review boundaries

### 2.1 C and the two R reports

R002 reconstructs only C001's exact reflection endpoint. Its first report
ecad871278fbaec7a5fa8e04ce71b3a93a9010e34d24678338e9567d7801202e
predates its actual executions. The separately recorded plain and
instrumented executions ended at 19:59:53.591Z and 19:59:57.030Z, both
exit 0. The later BigInt postcheck is supplementary reviewer evidence,
not another independent reviewer. The scoped endpoint interval and its
positive lower endpoint survive; the suggested continuation inside that
band is prospectively superseded by R003.

R003's first report
44a70e6d03219431988682b8e814dbe2881ae1aa149d67ff035d85bd9cf2b713
and complete reconstruction establish, at their targeted audit level,
the standard bound

\[
 k^2\int|u|^2=\int|\nabla u|^2
 \ge k^2\frac{100\pi^2}{819}\int|u|^2>k^2\int|u|^2
 \tag{2.1}
\]

for a nonzero hypothetical lobe field of distinct common-center radial
materials in [2.45/k,4.55/k]. Its cutoff proof handles all contacts and
components, and uses the zero extension only in H1, not as a globally
homogeneous Helmholtz field. I find no failure in that reconstructed
scope. It does NOT review MAIN002's sharper -1/(4r^2) estimate or its
compact-chart positive minimum. The coordinator source file named in R's
own workspace was not copied at that path here: a read failed and the
local index found no such file. I therefore record the full R003 proof
as the text actually read, not a fabricated read of the coordinator's
4927-byte original. No new MAIN003 derivation depends on that missing
original. The exact missing path/hash is preserved in the read evidence.

C002 remains interrupted, no final physical certificate. Its process
stop is coordinator evidence, not an operation performed here; provider
cancellation remains UNKNOWN.

C003's proof aa705d4a231f6664ff32f7ff4a9681730f1baa37b12ac70403dfcc1c23999c5e
recomputes two original fields and gives AUTHOR-side complete-response
intervals

\[
 [20.4106078194,20.5885166460]
 \longrightarrow[19.5457935811,19.7234297206].\tag{2.2}
\]

The two forward-error sums are 0.0872192630565156 and
0.08768239167517207. Both errors are required. The positive final lower
bound rules out a root at that endpoint under the author's numerical
chain. Its new M=34, r<7.67 certificate is NOT covered by R002's M=26,
r<4.56 replay. I checked the stated multiplier/geometry/tail formulas
in the full proof; I did not independently replay or audit all C003 code
and decimal inputs. Thus (2.2) remains AUTHOR_ONLY here. The six-phase
gain 0.00008226 is a finite-fit discovery, smaller than the available
physical-error enclosures. No larger certification follows from it.

### 2.2 P's two-phase identity does not become positivity

Use the original Fourier convention, m=|n|, d=(cos alpha,sin alpha):

\[
c_n=i^{|n|}e^{-in\alpha},\qquad a_n=\frac i4 i^{|n|}F_n.
\]

The incoming coefficients of u=Re U and v=Im U are

\[
b_n^u=1_{n\,\mathrm{even}}c_n/2+\overline{a_{-n}}/2,
\quad b_n^v=-i1_{n\,\mathrm{odd}}c_n/2+i\overline{a_{-n}}/2.
\tag{2.3}
\]

Multiplying these, with Gram convention sum conjugate(first)*second,
gives exactly P's finite-cutoff formula

\[
\Gamma_N=\tfrac14\operatorname{diag}(e_N,o_N)
+\tfrac1{16}\begin{pmatrix}-\Im F_N(-d)&\Re F_N(-d)\\
\Re F_N(-d)&\Im F_N(-d)\end{pmatrix}
+\eta_N\begin{pmatrix}1&i\\-i&1\end{pmatrix},
\quad \eta_N=\frac{\|F_N\|_2^2/(8\pi)-\Im F_N(d)}{16}.
\tag{2.4}
\]

For example the n=0 upper cross entry is
Re(F_0)/16+i(|F_0|^2/64-Im(F_0)/16), so the imaginary remainder cannot
be discarded at finite N. The original optical identity makes eta_N
tend to zero; the remaining matrix has eigenvalues +/-|F(-d)|/16.
Raw Gram positivity does not survive subtraction of the divergent atom
Gram. This is a checked author identity, not an additional exclusion.

P's nonnested full-cell assembly is read but is not newly audited through
all R001 geometry here. The new theorem below is proved directly for
arbitrary **strictly nested smooth original pairs**; it makes no claim
to identify fields on hidden common-fluid components in general X2.

## 3. First actual attack: lift the source defect to the original off-root field

### Statement, domains and complete kernel

Fix ANY legal smooth D with closure(D) strictly inside another legal
smooth Omega. Write Gamma=boundary D, Sigma=boundary Omega,
A=Omega minus closure(D), L=Delta+k^2. Material normals point into fluid;
the outward annular normal on Gamma is -nu_D. Choose a closed disk
B=B_rho(o) strictly inside D. The original fields are U_D=p+s_D and
U_Omega=p+s_Omega, with the SAME original coefficient-one p. Let

\[
t=U_D|_\Sigma,\quad R=F_D-F_\Omega=\mathcal B_\Sigma t,
\quad K=\ker(-\Delta_A-k^2)\subset H^1_0(A;\mathbb C).
\tag{3.1}
\]

K is the full complexification of the real kernel. No mode is removed
because its radiation is zero. Put N psi=partial_nuSigma psi and
H psi=S_Sigma N psi on B. Define

\[
X=\{f\in H^{1/2}(\Sigma):
       \int_\Sigma f\,\overline{N\psi}=0\text{ for all }\psi\in K\}.
\tag{3.2}
\]

Green's formula for U_D on A and psi proves t in X: both functions
vanish on Gamma, psi vanishes on Sigma, and both solve L=0. This is an
actual all-kernel compatibility, not an imposed nonresonance condition.

For f in X there is exactly one solution P_A f of

\[
L(P_Af)=0\text{ in }A,\quad P_Af|_\Gamma=0,\quad
P_Af|_\Sigma=f,\quad P_Af\perp K\text{ in }L^2(A).
\tag{3.3}
\]

Here and below constants are for the fixed pair, not uniform over all
geometries. To verify (3.3), take an H1 lift ell of the two traces. For
psi in K, the form a(ell,psi)=int grad ell.grad conjugate(psi)-k^2 ell
conjugate(psi) equals int_Sigma f conjugate(N psi)=0. Solve for the zero-
trace correction on the orthogonal complement of the entire kernel.
The Dirichlet spectrum is discrete; its distance from k^2 away from K
is positive. The inverse on this complement is bounded by that gap.
Adding the uniquely chosen kernel component makes the sum orthogonal
to K. This constructs (3.3) without an inverse on K. It also proves
the fixed-geometry H1 bound in the H1/2 trace norm. Weak conormal
derivatives are in H^-1/2 because L(P_Af)=0.

Define N_A f=partial_nuSigma(P_A f), f in X. On X it is Hermitian:

\[
\int_\Sigma\bar f\,N_A g=a(P_Ag,P_Af),\qquad
\int_\Sigma\overline{N_A f}\,g=\int_\Sigma\bar f\,N_Ag.
\tag{3.4}
\]

Let Lambda_out be the **complete outgoing exterior** DtN on Sigma,
and set D_A=N_A-Lambda_out on X. Then the following holds for the actual
off-root fields, including every regular and radiating source term:

\[
\boxed{q_\Omega=Nw_K+D_A t,
\qquad p=H w_K+S_\Sigma D_A t\text{ on }B,}
\quad w_K=\Pi_K(U_D|_A).
\tag{3.5}
\]

### Proof and original-source contact

The exact decomposition U_D|_A=w_K+P_A t follows from (3.3), including
the full kernel. Its outer normal derivative is b=Nw_K+N_A t. In the
original exterior of Omega, U_D-U_Omega is the outgoing Dirichlet
solution with trace t. Hence q_Omega=b-Lambda_out t. This proves the
first equation; q_Omega is never a free loading.

The original zero-extension source formula gives S_Sigma q_Omega=p
inside Omega. It proves the second equation. This is where the fixed
coefficient-one plane enters, and the second complete original wall is
used through its actual q_Omega. The inner wall enters (3.3), not merely
through a location parameter. No outgoing condition was imposed on U_D.

H is injective: H psi=0 on B implies S Npsi=0 throughout Omega; its
outgoing exterior has zero trace and is zero by exterior uniqueness.
Its normal jump therefore gives Npsi=0. Zero Cauchy data on Sigma and
Helmholtz continuation within A force psi=0. Thus H K is finite
dimensional and closed. Let Pi_H denote the L2(B) orthogonal projection
onto it. P's exact defect obeys the new off-root relation

\[
\boxed{(I-\Pi_H)p=(I-\Pi_H)S_\Sigma D_A t,
\qquad \delta=\|(I-\Pi_H)S_\Sigma D_A t\|_{L^2(B)}^2.}
\tag{3.6}
\]

This is an exact original nonlinear geometry identity evaluated at each
pair, not a Taylor approximation, a new physical illumination, or a
uniform estimate. Neither Pi_H nor P_A is assumed smooth across changes
of kernel dimension. In particular (3.6) is not a far-field lower bound
without additional paid information on this specific functional of t.

The most immediate sign test reduces exactly to the old flux balance:

\[
\Im\int_\Sigma\bar t D_A t
=-\Im\int_\Sigma\bar t\Lambda_{out}t
=-\frac{\|R\|_{L^2(S^1,d\theta)}^2}{8\pi}.
\tag{3.7}
\]

The Hermitian term N_A contributes no imaginary part. This does not
force R=0 or contradict R nonzero; it accounts for it. Replacing D_A by
N_A, or dropping Lambda_out as a smoother remainder, would erase the
entire measured radiation term. This is the first failed sign step of
this attack, and is explicitly deduplicated against MAIN001's flux.

## 4. Compute the dual test all the way to the buried original wall

Use a real basis of K, its complete interior functions h_j=H psi_j, and
the finite regular-wave projection P_N on B. Minimize
||P_N(p-Ha)||^2 over ALL coefficients a, set r_N=P_N(p-Ha_N), and
delta_N=||r_N||^2. The normal equations give

\[
\langle h_j,r_N\rangle=0,\qquad
\langle p,r_N\rangle=\delta_N,
\quad\langle f,g\rangle=\int_B\bar f g.
\tag{4.1}
\]

The first equality follows because r_N is in the range of P_N. Define
the incoming MATHEMATICAL volume test, not a physical incident field,

\[
v_N(y)=\int_B\overline{\Phi_k(x,y)}r_N(x)\,dx,
\qquad Lv_N=-1_B r_N.
\tag{4.2}
\]

All body forcing is retained. Since B is strictly inside D, v_N is
smooth and homogeneous on the full annulus and near both walls, and is
incoming in the exterior of Omega. Fubini is legitimate by positive
core/wall separation and the smooth finite-mode r_N. Equations (4.1)
imply v_N|Sigma in X, including both real phases. Using (3.5) gives

\[
\delta_N=\int_\Sigma\overline{D_A t}\,v_N
=\int_\Sigma\bar t\,\chi_N,\qquad
\chi_N=(N_A-\Lambda_{in})(v_N|_\Sigma).
\tag{4.3}
\]

The exterior identity Lambda_out^*=Lambda_in follows by the Hermitian
Green identity between outgoing and incoming solutions; their paired
outer boundary Wronskian tends to zero. No conjugation is discarded.
The first equality in (4.3) kills only the actual kernel term Nw_K,
not D_A t. The second uses (3.4) and this adjoint identity. It yields a
trace lower bound when delta_N>0, but no automatic L2 far-field bound:
an identity chi_N=B_Sigma^*g with bounded g has not been proved.

There is a more informative exact description of chi_N. Put

\[
z_N=P_A(v_N|_\Sigma),\quad e_N=v_N|_A-z_N.
\]

Then

\[
Le_N=0\text{ on }A,\quad e_N|_\Sigma=0,\quad
e_N|_\Gamma=v_N|_\Gamma,\quad
\chi_N=-\partial_{\nu_\Sigma}e_N.
\tag{4.4}
\]

The last equality holds since the original incoming potential v_N is
the unique incoming exterior solution of its Sigma trace. The inner
datum in (4.4) is generally NONZERO. It cannot be silently filled by
zero in the common material; all kernel components in the selected z_N
remain accounted for.

Apply Green's second identity to conjugate(U_D) and e_N on A. At Sigma
only conjugate(t) partial_nu e_N survives. At Gamma the annular normal
is -nu_D and U_D=0, so the other surviving term is
v_N conjugate(q_D). Consequently

\[
\boxed{\delta_N
=-\int_\Sigma\bar t\,\partial_{\nu_\Sigma}e_N
=\int_\Gamma\overline{q_D}v_N
=\int_\Sigma\overline{q_\Omega}v_N.}
\tag{4.5}
\]

There are no missing wall endpoints in this strictly nested smooth
calculation. The same equality of the last two terms also follows
directly from S_Gamma q_D=p on B and S_Sigma q_Omega=p on B, followed
by Fubini. Thus it is valid even when the far fields are DIFFERENT.

This is the decisive failed implication: an explicitly positive fixed-
plane dual moment does not acquire opposite signs on the two original
walls. The buried-wall term supplies exactly the same moment. To use
the source test for exclusion, one still has to prove a genuinely
positive delta_N on the particular complete-kernel geometry. This
calculation does not prove it for arbitrary pairs. It also does not
restart R012's point-pole compensation as a new uniqueness mechanism:
the equality is diagnosed as compensation, not promoted.

At delta_N=0 no positive statement is inferred. At delta_N>0 the fixed
geometry is indeed excluded by P's criterion; an unspecified annihilator
or a finite matrix rank does not furnish that strict inequality.

## 5. A different nonlinear test: the full source defect jumps at resonance

The first attempted sign has collapsed. A distinct available question
is whether P's explicit defect is at least a safe residual for the
construction track as the geometry varies. The following answers that
question negatively without changing the original physical input.

### Exact calculation on a legal family

Take concentric original disks D=B_a, Omega=B_b, 0<a<b, and a fixed
probe B_rho with 0<rho<a. All radii here are physical; k remains fixed.
For m>=0 define

\[
f_m(r)=J_m(kr)Y_m(ka)-Y_m(kr)J_m(ka),\qquad
Z(a,b)=\{n\in\mathbb Z:f_{|n|}(b)=0\}.
\tag{5.1}
\]

f_m(a)=0 and f_m'(a)=-2/(pi a), by the full J/Y Wronskian. Thus no
radial solution is lost even if J_m(ka)=0. Every annular Dirichlet
eigenfunction at k^2 is a combination of f_|n|(r)e^(in theta) with
n in Z. Separation follows by Fourier projection of the weak PDE;
both radial boundary values vanish. Moreover Z is finite: a mode with
|n|>kb has angular energy at least n^2/b^2 times its mass, already
larger than k^2 times its mass. No such nonzero Dirichlet mode exists.
This argument retains the full kernel, including any accidental
multiple radial/angular resonances.

The full single layer of the outer conormal of such a mode, evaluated
inside the outer disk, is

\[
H[f_m(r)e^{in\theta}](r,\theta)
=\frac{i\pi b}{2}H_m^{(1)}(kb)f_m'(b)
  J_m(kr)e^{in\theta},\quad m=|n|.\tag{5.2}
\]

This follows from the complete Fourier addition formula for Phi and
integration on the full circle. H_m^(1)(kb) is nonzero for real kb>0;
otherwise real J_m and Y_m would both vanish, contrary to their
Wronskian. f_m'(b) is nonzero at a zero by ODE uniqueness. Therefore
the entire image HK consists exactly of the regular-wave modes whose
indices belong to Z. In particular nonradiating outer sources are not
removed: when J_m(kb)=0 their exterior radiation vanishes but (5.2)
still has a nonzero coefficient.

Set gamma_n=2pi integral_0^rho J_|n|(kr)^2 r dr>0. The original plane
has coefficients c_n=i^|n| exp(-in alpha), ALL with modulus one. Hence
P's complete defect has the exact, all-mode expression

\[
\boxed{\delta(a,b;\rho)=\sum_{n\notin Z(a,b)}\gamma_n
=\pi\rho^2-\sum_{n\in Z(a,b)}\gamma_n>0.}\tag{5.3}
\]

There is no truncated incoming atom. The identity sum gamma_n=pi rho^2
is simply Parseval for the unit plane on the whole disk. Strict
positivity follows from the infinitely many nonzero plane coefficients
outside the finite Z. This recovers only a familiar concentric-disk
exclusion and is NOT registered as a new actual configuration class.
Its purpose here is to evaluate the proposed nonlinear residual exactly.

Choose a=j_(1,1)/k and b0=j_(1,2)/k, where these are the first two
positive zeros of J1; use their exact mathematical values, not C003's
decimal approximations. The existence of these zeros follows from the
real Bessel ODE oscillation (or its sine asymptotic), and each is simple
by ODE uniqueness. The integer modes +/-1 belong to Z(a,b0). Thus

\[
0<\delta(a,b0;\rho)\le\pi\rho^2-2\gamma_1<\pi\rho^2.
\tag{5.4}
\]

For all sufficiently small nonzero real t, K(a,b0+t)=0. Here is the
complete nonresonance argument for this diagnostic, not an assumption
on the original target. Restrict b to a compact short interval around
b0. Only finitely many |n|<=k b_max can resonate by the energy bound.
For each, f_m is analytic in r, never identically zero, and every zero
is simple. A common small punctured interval avoids all their zeros.
This also removes all accidental modes at b0, rather than silently
retaining only the J1 doublet. Consequently

\[
\boxed{\delta(a,b0+t;\rho)=\pi\rho^2\quad(0<|t|<t_0),
\qquad\delta(a,b0;\rho)<\pi\rho^2.}\tag{5.5}
\]

The family is C-infinity, strictly nested, with uniformly positive
wall separation, reach and common core and bounded support. It is an
analytic spectral perturbation test, not an optimization or a radius
scan. It proves that this exact-kernel defect is NOT a continuous
function of smooth physical geometry through resonance.

### Recompute the actual physical response instead of inferring it from delta

For every disk radius R the ORIGINAL actual field and source are

\[
U_R(r,\theta)=\sum_{n\in\mathbb Z}c_n
 \left[J_m(kr)-\frac{J_m(kR)}{H_m^{(1)}(kR)}H_m^{(1)}(kr)\right]e^{in\theta},
\quad q_{R,n}=-\frac{2i c_n}{\pi R H_m^{(1)}(kR)},\quad m=|n|.
\tag{5.6}
\]

The q formula follows by the Wronskian, keeping its sign. These are
actual source coefficients for the original p, not representation
coefficients chosen independently. Their exact original far-field
difference has coefficients

\[
R_n(a,b)=4i e^{-in\alpha}
 \left[\frac{J_m(ka)}{H_m^{(1)}(ka)}-
       \frac{J_m(kb)}{H_m^{(1)}(kb)}\right].\tag{5.7}
\]

Every term is continuous in b. The complete series is locally uniformly
summable in L2. To justify the tail, the integer-order power series
gives |J_m(x)|<=exp(x_max^2/4)(x/2)^m/m! on a positive compact x interval.
In Y_m the complete finite negative-power sum has one sign and its
first term has magnitude (m-1)!(2/x)^m/pi. The remaining logarithmic/
regular series is bounded by a constant times (1+log(m+1)) times
(x/2)^m/m!, uniformly on that interval: use H_(m+j)<=H_m+H_j and sum
the absolute convergent factorial series. For sufficiently large m it
is less than half the leading finite term. Thus
|J_m/H_m|<=C(x_max/2)^(2m)/(m!(m-1)!), a summable majorant. All finite
orders are harmless by the nonzero Hankel denominator. Dominated
convergence proves continuity of the FULL actual L2 response in (5.7).

The response is nonzero for every b>a. If it were zero, the common
actual field on a<r<b would vanish on both circles. Choose an integer
|n|>kb. Its annular homogeneous radial coefficient would be zero by
the angular energy estimate. ODE continuation would make it zero in
r>a, contradicting its fixed nonzero incoming coefficient c_n/2.
This proof does not discard high modes or assume a simple spectrum.

Thus a strict downward jump in (5.5) need not signify any nonlinear
far-field improvement at all: the physical response remains continuous
and nonzero on both sides and at the resonant geometry. Conversely the
defect's discontinuity does NOT disprove a smooth augmented formulation
retaining near-resonant variables and the full complement.

### Direct source check of the inner-wall compensation

Choose n>kb and the mathematical volume datum
r(x)=c_n J_n(k|x|) exp(in arg x) on B. It is orthogonal to ALL HK modes.
Its unit-plane pairing is gamma_n>0, and its incoming volume potential
outside B is exactly

\[
v(R,\theta)=-\frac i4 c_n\gamma_n H_n^{(2)}(kR)e^{in\theta}.
\]

Using the ACTUAL q in (5.6) gives, on either full original wall,

\[
\boxed{\int_{\Gamma_R}\overline{q_R}\,v\,ds
=2\pi R\,\frac{2i\bar c_n}{\pi R H_n^{(2)}(kR)}
\frac{-i c_n\gamma_n H_n^{(2)}(kR)}4=\gamma_n.}\tag{5.8}
\]

All other actual source modes vanish in this particular integral only
by exact full-circle Fourier orthogonality. They were not truncated
from q. This explicitly pays the nonzero moment in (4.5) on two
DIFFERENT actual-data walls. No auxiliary physical incident field is
used; v retains Lv=-1_B r. It is a test of the claimed inference, not
a counterexample to the original uniqueness statement.

## 6. What this changes and what it does not

The new information is (3.5)--(4.5), the precise original off-root
connection and inner-wall compensation for P's explicit test, and
(5.3)--(5.8), its exact nonlinear resonance/discontinuity countertest.
These are not re-proofs of MAIN002's thin-band theorem or a new
calibration of MAIN001's translation orbit. They do not turn the
existing full-source criterion into an exclusion. The first attempted
sign closes as (3.7); the dual closes as (4.5); the attempted continuous
defect objective fails as (5.5).

The strictly nested endpoint criterion itself remains valid. If t=0,
(3.5) gives p in HK. Conversely p=Hpsi in the common core continues
through connected Omega; p-SNpsi is zero inside Omega, outgoing plus
the original p outside, and its outer normal jump is Npsi. Gluing psi
on A cancels precisely that outer jump and leaves only the original
inner-wall source. Exterior uniqueness produces both actual fields.
This reconstructs the nested source criterion without imposing a
nonresonance condition. It supplies no proof that delta is always
positive, and (5.5) concerns its off-root parameter behavior, not its
zero-set equivalence.

For X2, P's two independent hidden-fluid copies and its full-cell
assembly remain at P AUTHOR_RESEARCH scope. This stage does not turn
the nested P_A operator into an operator on an arbitrary hidden fluid.
The old R005 same-source/S/original-mu claim and R007/R008/R010/R011
scopes are unchanged. No new claim about mixed angular mass is made.

## 7. One first unpaid step and one next research decision

**First unpaid terminal arrow:** turn the prescribed plane source
condition into a strictly positive full-kernel separation for every
distinct legal pair, or realize one exact zero with complete physical
Cauchy matching and protected distinctness. Here the concrete attempted
shortcuts have been paid and fail: the moment is compensated by the
inner source, and the exact-kernel defect is not a continuous nonlinear
residual across resonance. Neither failure proves that no other
mechanism exists.

**Single decision: KEEP the new full-kernel source route for one
concentrated cross-stage attack, using the fixed ambient Schur variables
and BOTH equations, not descent of delta; do not escalate the dropped
low-degree shell's endpoint certification.** The concrete input for
that next calculation is P002 (10.1)--(10.2), now constrained by (3.5)
and (4.4): retain near-resonant coefficients a, solve the exact
complement, and test the JOINT residual (M(V)a, H_V a-p), with real
shape controls. The available source derivative must include the
inner-boundary solution e_N, not only the outer source rows. This stage
does not supply a controlled joint step, a generic right inverse or a
new seed. Reusing the circular test as such a seed or enlarging a
radius budget would not implement this decision. P remains an
independent general-proof researcher, not a numerical seed auditor.

This is an ongoing research allocation, not a recommendation that the
round has ended. If the next joint calculation has no actual original-
source input beyond these paid equations, that must be diagnosed
explicitly rather than reported as a new exclusion.

| Level/object | Current disposition |
|---|---|
| U, original general uniqueness | UNPROVED |
| B, original-plane counterpair | None constructed |
| N, certified continuable non-diagonal near-root | None |
| P, complete general branch | None |
| General N2 | Open; new identities hold on arbitrary strict nesting, not an exclusion |
| General X2 / X0 | Open; no hidden-field identification or full-geometry promotion |
| M, original mixed-arrival obligation | Open; old measure untouched |
| D | New author source/trace connection and nonlinear resonance test; scoped prior R002/R003 evidence retained |
| New individual configurations/classes excluded by MAIN003 | Zero beyond the standard circular diagnostic and already established band |
| Full verifier / Lean / two-fresh terminal review | Not invoked; no candidate |

## 8. Dependency and reproducibility boundary

Carrying current proofs read in full: P002 for the source defect and
finite-mode test; R001 (already fully read in MAIN002, same hash) for
full-kernel/complement weak-space context; C003 for its reported new
numerical scope, not as a premise of (3)--(5); R002/R003 for exact
review boundaries. The original source conventions and R001_FULL_SOURCE
were previously fully read and identity-checked. The reduced Poisson
construction, signs, dual compensation and the nonlinear diagnostic
are explicitly proved here and are new main author work.

No new external theorem, paper, numerical endpoint or code certificate
is imported. Standard H1 trace/Dirichlet spectral facts are used only
on the displayed bounded smooth annulus, with the entire kernel kept.
The elementary Bessel/Green calculations can be reproduced directly
from (5.1), the Wronskian J_m H_m'-J_m'H_m=2i/(pi x), the complete
integer J/Y series already present in the read local sources, and
the original far-field normalization. No omitted physical tails are
asserted small without the displayed summable bound.

Exact file hashes, manifest checks, read failures and old-file
preservation are in READ_LEDGER_003.json and the accompanying evidence.
No memory/API append succeeded or was attempted; fixed files are the
authorized persistence here. No Goal pause, publication, remote
readback, process stop or whole-round acceptance is claimed.
