# R015 P001: complete-wall dilation matrices and the incoming-spectrum obstruction

Terminal verdict for this author stage: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. MODE=TERMINAL_DUAL_TRACK.
problem_id=`cb2d/CB2D-R001-20261016`.
Activation=`CB2D-R015-20261020T191423Z-96ce6c64`.
Original T0=`2026-10-20T19:14:23Z`; hard end=`2026-10-21T01:14:23Z`.
Role: fresh author P, general original-p proof research, stage P_001.
Requested model/effort: gpt-6-astra/ultra; backend weights UNKNOWN.
Visibility: the fixed P packet and local listed dependencies only; no current
C draft or current C result has been received or read. This is independence
of the current construction draft, not total historical blindness.

This is an author derivation and a record of failed proof routes. It is not
a complete uniqueness proof, an exact counterpair, a verified blueprint,
a new nonauthor acceptance, or the end of R015.

## 1. Exact object and outcome

Fix the original k>0 and d in S^1 before selecting materials. Every actual
field below has the coefficient-one incident wave p(x)=exp(ik d.x), solves
(Delta+k^2)U=0 in its own connected exterior, is zero on its complete
smooth Jordan wall, and has an outgoing scattered part with normalization

\[
 s(r\theta)=\frac{e^{i\pi/4}e^{ikr}}{\sqrt{8\pi kr}}F(\theta)
                 +O(r^{-3/2}).                                      \tag{1.1}
\]

The attempt starts with an arbitrary hypothetical distinct actual equal-data
pair. It is not restricted to a disk, small spectrum, analytic wall,
star-shaped geometry, simple normal zeros, or a finite source class.
The diagnostic example in section 8 is explicitly not such a pair.

The strongest derived relation is a strict **matrix** comparison. For an
actual wall Gamma_D, its material-to-fluid normal nu_D, q_D=partial_nu U_D,
and any real point o, define

\[
 \mathbf q_D=\binom{\Re q_D}{\Im q_D},\qquad
 \mathsf M_D(o)=\int_{\Gamma_D}(x-o)\cdot\nu_D\,
                      \mathbf q_D\mathbf q_D^T\,ds.                 \tag{1.2}
\]

For a hypothetical strictly nested pair, write A=D_+\setminus cl(D_-),
U=U_-|_A and \mathbf u=(Re U,Im U)^T. Then

\[
 \boxed{\quad
 \mathsf M_+(o)-\mathsf M_-(o)
       =2k^2\int_A\mathbf u\mathbf u^T\,dx\ \succ0.
 \quad}                                                            \tag{1.3}
\]

The difference is independent of o. The strictness uses both real phases
of the original unit-plane field; no sign of (x-o).nu on an individual
wall is assumed. Equivalently, if

\[
 \Delta I=\int_{\Gamma_+}(x-o)\cdot\nu_+|q_+|^2
            -\int_{\Gamma_-}(x-o)\cdot\nu_-|q_-|^2,
\]
\[
 \Delta J=\int_{\Gamma_+}(x-o)\cdot\nu_+q_+^2
            -\int_{\Gamma_-}(x-o)\cdot\nu_-q_-^2,
\]
then

\[
 \boxed{\quad \Delta I>|\Delta J|,\qquad
 \Delta I=2k^2\int_A|U|^2,\quad
 \Delta J=2k^2\int_AU^2.\quad}                                      \tag{1.4}
\]

For arbitrary nonnested pairs, the complete active-cell version is

\[
 \boxed{\quad
 \mathsf M_*(o)-\mathsf M_j(o)
      =2k^2\sum_{V\in\pi_0(Q_j)}\int_V
                 \mathbf u_j\mathbf u_j^T\,dx\ \succ0,
       \qquad j=1,2.\quad}                                         \tag{1.5}
\]

Here the filled outer hull, its actual source, and the full Q_j are defined
in section 2. Hidden fluid is included separately for each actual field.
The two positive matrices in (1.5) do not have a prescribed order relative
to one another.

Section 6 derives an exact off-root version of (1.3), including the full
outgoing DtN correction and all tangential and mixed terms. It is a global
nonlinear identity, not a Taylor coefficient or a Newton solvability test.

**No general branch is excluded.** Equal far fields determine the complete
translation-force matrices in section 4, but the calculation does not show
that they determine, or impose the opposite order on, the dilation
matrices (1.2). The positive volume term is real and cannot be discarded.
These relations are therefore D-level necessary conditions / method
results, not complete N2, X2, U, B or N.

Relative to the supplied P001/P002/R002 bodies, (1.3)--(1.5) and the full
off-root matrix formula are distinct calculations. The Rellich multiplier
itself is standard. Project-wide and literature novelty are UNKNOWN.

## 2. Carrying source statements and actual comparison domains

The following complete local bodies were read, including the qualifications
and errata. The read ledger supplies paths, bytes, hashes and actual uses.
All are local supplied sources; no arXiv identifier applies to these files.

1. `R001_BOUNDARY_ORDER.md`, sections 2--4: a nonzero real Helmholtz
   solution smooth up to a C-infinity zero wall from one side has a finite
   nonzero first jet; its leading homogeneous polynomial is harmonic and
   zero on the tangent line. Its weighted frequency proof and the
   three-dimensional harmonic lift of the planar equation were read.
2. `R001_GEOMETRY.md`, sections 3--8, with that finite-order input:
   distinct actual equal-data Jordan materials have only finitely many
   accessible transverse switching points, no accessible tangency or
   common open wall arc, and one piecewise smooth Jordan outer hull.
   The old text saying BO was missing is historical; the preceding
   boundary-order body supplies it. `R001_ERRATA.md` preserves this scope.
3. `R001_ACTIVE_CELLS.md`, sections 3--8: with E the unbounded common
   fluid component, K=R^2\setminus E, Omega=int K and
   Q_j=G_j\setminus cl(E), the pair is either strictly nested or
   nonnested. In the nonnested case, every component V of Q_j is a
   bounded Lipschitz Jordan cell with finitely many smooth arcs and
   angles strictly between 0 and pi. U_j|_V belongs to H^1_0(V;C),
   solves the original homogeneous equation, and has independent real
   phases. Every hidden common-fluid component is retained in both
   relevant Q_j; U_1 and U_2 are not identified there.
4. The same source, section 8: the common field on E is zero on all of
   partial Omega; its normal q_* equals the exposed actual q_j on each
   open hull arc and tends to zero at switching vertices. The hull is
   Lipschitz and is not promoted to an original smooth material.
5. `R001_FULL_SOURCE.md`, complete body, especially its complete-source
   section: exterior Green identities in the normalization (1.1), the
   optical theorem, and the Hermitian translation force. The special
   translation-rotation strictness theorem is read but not needed here.

For each source, paper_id is its displayed local source ID and theorem_id
is the specified section. These proofs are the actual mathematical inputs;
an earlier verdict is not being substituted for them.

Also used: Green's identity, smooth exterior boundary regularity, real
unique continuation for constant-coefficient Helmholtz, exterior Rellich
uniqueness, elementary Fourier separation, and the implicit function
theorem. The new identities below are derived, not imported as unnamed
theorems. No external paper theorem is carrying.

For nesting, U_- is genuinely defined throughout A. Its trace on Gamma_+
is zero by equality in the actual exterior and continuity. Its derivative
there is q_+, with the outer-material normal. The inner annular normal
is -nu_-. For nonnesting, each U_j is used only on its own full Q_j and
its own physical exterior. This is exactly where gluing is, and is not,
justified.

There is a useful direct check on phase independence. If a real combination
a Re U_j+b Im U_j vanished on a nonempty open part of G_j, unique
continuation would make it vanish throughout G_j. On x=t d for large t,
it would say

\[
 a\cos(kt)+b\sin(kt)=O(t^{-1/2}).                                   \tag{2.1}
\]

Choosing two arithmetic sequences of t with quadrature phases gives
a=b=0. This uses precisely the original p and the decay of s. Thus the
volume Gram matrix of the two phases on every nonempty open V is positive
definite. No normal derivative is divided out.

## 3. First attack: the plane gauge produces an exact balance, not coercivity

Let V be any of the actual complete bounded comparison domains and put

\[
 g=\bar pU=a+ib\in H^1_0(V;\mathbb C).
\]

The original equation becomes

\[
 \Delta g+2ik\,d\cdot\nabla g=0,
 \quad \Delta a=2k\partial_d b,
 \quad \Delta b=-2k\partial_d a.                                    \tag{3.1}
\]

Testing by a,b and integrating the first-order terms with the zero traces
gives

\[
 \int_V|\nabla a|^2=2k\int_Vb\partial_d a
       =\int_V|\nabla b|^2,
 \qquad \int_V\nabla a\cdot\nabla b=0.                              \tag{3.2}
\]

To determine their common value, write U=u+iv. Test the two real
eigenfunction equations with (d.x)v and (d.x)u. These are legitimate
H^1_0 tests on a bounded V. Subtraction gives

\[
 \int_V(u\partial_d v-v\partial_d u)=0.                             \tag{3.3}
\]

Together with int |grad U|^2=k^2 int |U|^2, expansion of grad(bar p U)
yields

\[
 \boxed{\quad
 \int_V|\nabla a|^2=\int_V|\nabla b|^2
       =k^2\int_V|U|^2,\qquad
 \int_V\nabla a\cdot\nabla b=0.\quad}                              \tag{3.4}
\]

Equivalently int_V grad g.grad g=0, a complex bilinear identity.
The imaginary drift has not been treated as a real coercive lower-order
term. No phase lift, zero-period assumption or deletion of a vortex was
used.

**First failed implication in this route.** The same calculation works
for every complex Dirichlet eigenfield on V and every unit vector d,
regardless of its incoming realization. Thus (3.4) does not isolate the
actual unit-plane field. Inferring impossibility from the positivity of
either equal energy would replace an exact equality of positive quantities
by a false zero-energy statement. This route was dropped at that point.
The next calculation changes to a multiplier with a nonzero volume term.

## 4. Full source force matrices, including the phase-sensitive part

Write gamma=1/(8 pi) and beta=1/(4 pi). For an outgoing homogeneous test v
with full wall trace f, normal g_v and far field F_v, the complete layer
representation and exterior Green identity give

\[
 \int_\Gamma f\bar q
       =F_v(d)-i\beta\int_{S^1}F_v\bar F,                           \tag{4.1}
\]
\[
 \int_\Gamma f q=F_v(-d).                                         \tag{4.2}
\]

For clarity about constants and signs, the layer formula is

\[
 F_v(\theta)=\int_\Gamma
       [-ik(\theta\cdot\nu)f-g_v]e^{-ik\theta\cdot y}\,ds_y.
\]

In Green's identity with bar U, the plane contribution evaluates at d;
the conjugate-outgoing cross flux has coefficient
2ik |e^{i pi/4}/sqrt(8 pi k)|^2=i/(4 pi). In the bilinear identity with U,
the plane contribution instead evaluates at -d, and the outgoing-outgoing
Wronskian tends to zero. This proves (4.1)--(4.2), with the material-to-fluid
inner normal convention retained. In particular, (4.2) contains no
Hermitian radiation integral.

Taking v=s in (4.1) gives the old exact optical identity

\[
 \Im F(d)=\gamma\|F\|_{L^2(S^1)}^2.                                \tag{4.3}
\]

For a real constant vector h, use the actual outgoing annihilator

\[
 v_h=(h\cdot\nabla-ik h\cdot d)U
     =(h\cdot\nabla-ik h\cdot d)s.
\]

It has f=(h.nu)q and F_v=ik h.(theta-d)F. Equations (4.1)--(4.3), or
the read full-source derivation, give

\[
 \mathbf A:=\int_\Gamma\nu |q|^2
       =-\frac{k}{4\pi}\int_{S^1}(d-\theta)|F(\theta)|^2d\theta,
 \qquad
 \mathbf B:=\int_\Gamma\nu q^2=-2ik\,dF(-d).                       \tag{4.4}
\]

For coordinate l=1,2, the full real phase force matrix is therefore

\[
 \mathsf P_D^{(l)}:=\int_\Gamma\nu_l\mathbf q\mathbf q^T
   =\frac12\begin{pmatrix}
       A_l+\Re B_l&\Im B_l\\
       \Im B_l&A_l-\Re B_l
     \end{pmatrix}.                                                \tag{4.5}
\]

Equal complete far fields give equal matrices (4.5). In particular

\[
 \mathsf M_2(o)-\mathsf M_1(o)
   =\mathsf M_2(0)-\mathsf M_1(0)                                  \tag{4.6}
\]

for an actual equal-data pair. This origin independence does not mean the
individual dilation matrices are determined by F. It uses the force
matrices only to cancel the change of center.

## 5. A nonzero volume term: the two-phase Rellich comparison

### 5.1 Scalar identity, with no geometric sign assumption

For any real Helmholtz solution w on a bounded comparison region, set
Y=x-o and

\[
 \mathcal R_Y[w]
   =2(Y\cdot\nabla w)\nabla w-Y(|\nabla w|^2-k^2w^2).
\]

Direct differentiation in dimension two gives

\[
 \operatorname{div}\mathcal R_Y[w]=2k^2w^2.                        \tag{5.1}
\]

Indeed the terms with Hess w cancel, the coefficient of |grad w|^2
is 2-2=0, and the terms containing Y.grad w cancel using
Delta w=-k^2w. If w=0 on the boundary, its gradient there is
(partial_n w)n, so

\[
 \int_{\partial V}(Y\cdot n)(\partial_nw)^2\,ds
           =2k^2\int_Vw^2\,dx.                                   \tag{5.2}
\]

On the supplied piecewise smooth cells this follows by excising small
disks at their finitely many vertices. The actual U_j and its gradient
are bounded up to each relevant physical wall or actual fluid arc.
The new circular boundary has length O(epsilon) and bounded flux, and
its contribution tends to zero. The remaining arc integrals converge.
No corner point source or unrecorded endpoint term remains. The trace
and gradient assertions are those of the full actual cell, not a
continuation through hidden material.

### 5.2 Polarization and arbitrary comparison geometry

Apply (5.2) to w=c_1 Re U+c_2 Im U for every c in R^2. Equality of the
resulting quadratic forms proves

\[
 \int_{\partial V}(Y\cdot n)\mathbf q_V\mathbf q_V^T,ds
       =2k^2\int_V\mathbf u\mathbf u^T,dx.                        \tag{5.3}
\]

The right side is positive definite by (2.1), not just nonnegative.
This retains all cross terms between the two phases. The strictness is
qualitative; no uniform positive lower bound independent of the pair
has been proved.

For the annulus, n=-nu_- at the inner boundary and n=nu_+ at the outer
boundary. The sign change in partial_n U disappears in its real outer
product, but the sign change in Y.n does not. This gives (1.3).
The eigenvalues of its right side are

\[
 k^2\left(\int_A|U|^2\ \pm\ \left|\int_AU^2\right|\right).         \tag{5.4}
\]

Equality in |int U^2|<=int |U|^2 would make some real phase of U vanish
almost everywhere and then everywhere on A; (2.1) rules this out.
Equations (1.4) and the strict positive determinant follow.

For a nonnested pair, sum (5.3) over every component of Q_j. On an
exposed arc belonging to Gamma_j, the hull and original-wall terms
cancel. On other hull arcs the actual trace of U_j has normal q_*.
On the remaining original-wall arcs the Q_j normal is -nu_j. These
are exactly all boundary contributions. This proves (1.5). Since Q_j
contains each relevant hidden fluid component, there is no omitted
hidden-volume term. In particular

\[
 \mathsf M_1-\mathsf M_2
   =2k^2\left[
       \sum_{V\subset Q_2}\int_V\mathbf u_2\mathbf u_2^T
       -\sum_{V\subset Q_1}\int_V\mathbf u_1\mathbf u_1^T
     \right].                                                      \tag{5.5}
\]

The bracket is generally a difference of positive matrices. The two
fields inside hidden common fluid have not been equated to cancel it.

### 5.3 Exact coverage and first gap

Thus all hypothetical original nested pairs must satisfy the strict
cone condition (1.4), and all hypothetical original nonnested pairs
must satisfy (1.5). A nested candidate for which the complete actual
matrix difference has a nonpositive eigenvalue cannot be an exact root.
This is a conditional test on arbitrary geometries, not an exclusion
of the entire nested class. No fixed-seed calculation is needed or made.

The unsupported step would be to infer from equal F that the difference
in (1.3) is zero, or has a nonpositive direction. Equations (4.4)--(4.6)
do not prove that statement: they determine translation moments, not
the dilation moment. A Rellich identity on a common outer circle retains
the corresponding interior volume integral and reproduces (1.3).
It does not supply an independent zero on its left side.

This is a sharper positive bulk constraint than a conserved boundary
tensor, but it is still compatible with a hypothetical pair. No
monotonicity of the indefinite individual weight Y.nu was assumed.

## 6. Exact off-root formula in the original nonlinear objects

This calculation concerns any two strictly nested legal trial materials,
whether or not their data agree. Let U=U_- be the complete actual inner
field and A=D_+\setminus cl(D_-). On Sigma=Gamma_+, put

\[
 T=U|_\Sigma,\quad b=\partial_{\nu_+}U|_\Sigma,\quad
 \Lambda=\Lambda_+^{\rm out},\quad q_+=b-\Lambda T.                 \tag{6.1}
\]

The last identity follows by subtracting the two actual exterior fields:
their difference is outgoing with Dirichlet trace T. Lambda is the full
exterior DtN map at the original k; no annular resonance is removed.
No derivative of a shape map is being taken.

Let t, beta, ell be the real two-vectors corresponding to T,b,Lambda T;
let t_s be the arclength derivative of t. Write Y_n=Y.nu_+ and
Y_t=Y.tau on Sigma. Also let G_A=int_A u u^T. Define the symmetric matrix

\[
\begin{split}
 \mathsf C_o(T,b)=\int_\Sigma\{&Y_n[
       t_st_s^T-k^2tt^T-\beta\ell^T-\ell\beta^T+\ell\ell^T]\\
       &-Y_t[\beta t_s^T+t_s\beta^T]\}\,ds.
\end{split}                                                        \tag{6.2}
\]

Then the exact complete-response relation is

\[
 \boxed{\quad
 \mathsf M_+(o)-\mathsf M_-(o)=2k^2\mathsf G_A+\mathsf C_o(T,b).
 \quad}                                                            \tag{6.3}
\]

Here M_+ uses the actual q_+ of the outer material, not b. To check every
sign, for a scalar real phase w of U the outer flux in (5.1) is

\[
 Y_n(b_w^2-(T_w)_s^2+k^2T_w^2)
          +2Y_t b_w(T_w)_s.                                       \tag{6.4}
\]

The inner flux is -Y.nu_- (q_-)_w^2. Solve the integrated identity for
the outer b_w^2 term, then replace b_w^2 by
(b_w-ell_w)^2=b_w^2-2b_w ell_w+ell_w^2. Polarizing in the real phase
coefficients gives exactly (6.2). This also proves the matrix cross terms;
they have not been inferred from separate phase norms.

For smooth actual fields all quantities are classical. With
L_o=max_Sigma|x-o|, Cauchy--Schwarz gives the paid, albeit coarse, bound

\[
\begin{split}
 \|\mathsf C_o(T,b)\|_{\rm op}\le L_o\{&
    \|T_s\|_2^2+k^2\|T\|_2^2+\|\Lambda T\|_2^2\\
    &+2\|b\|_2\|\Lambda T\|_2+2\|b\|_2\|T_s\|_2\}.
\end{split}                                                        \tag{6.5}
\]

This is a full trace/DtN norm estimate, not an estimate in weak unweighted
far-field norm. It does not invoke an unbounded inverse continuation map.
In particular the mixed terms are first order in the trace for fixed b;
calling the entire correction quadratic would be false.

At T=0 all terms of C_o vanish and (6.3) is (1.3). Conversely, satisfying
(6.3) does not make T zero: it is an identity for the actual off-root
objects. A positive matrix difference by itself is not a near-root.
No nonlinear convergence or geometry endpoint is certified here.

## 7. Different attack: the full incoming spectrum of a continuable eigenfield

The preceding failure suggested testing the incoming condition directly
rather than adding another local wall coefficient. Choose a physical
circle centered at o containing both materials. For r outside it, use
Hankel orders |n| and angular modes e^{in theta}. The complete expansion
of the original unit plane is

\[
 p(o+r\theta)=\sum_{n\in\mathbb Z}c_nJ_{|n|}(kr)e^{in\theta},
 \quad c_n=e^{ikd\cdot o}i^{|n|}e^{-in\arg d}.                     \tag{7.1}
\]

The identity follows by expanding exp(ik r cos(theta-arg d)); the
negative-order signs are included in i^{|n|}. Write the actual scattered
part as sum a_n H_{|n|}^{(1)}(kr)e^{in theta}. Since J_m=(H_m^{(1)}+
H_m^{(2)})/2, the exact incoming coefficients are

\[
 \boxed{\quad b_n^{\rm in}(U)=\tfrac12c_n\quad
       \hbox{for every }n\in\mathbb Z.\quad}                     \tag{7.2}
\]

They have modulus 1/2 and are not in ell^2. No a_n is omitted.
For a Herglotz incident distribution g on the direction circle,
v_g(x)=int exp(ik theta(alpha).x) g(alpha)d alpha, with
g_n=(2 pi)^{-1}<g,e^{-in alpha}>, the incoming coefficients at center 0
are pi i^{|n|}g_n. Thus (7.2) is a directional Dirac mass, not an
L^2 angular density.

On a bounded complete cell, the real Dirichlet eigenspace is finite
dimensional, including its whole multiplicity. One might try to assert
that every eigenfunction which continues to infinity has square-summable
incoming coefficients, contradicting (7.2). This is not a consequence of
finite dimension. Section 8 gives an exact counterconfiguration to that
regularity assertion even for a smooth bounded annulus and an entire
continued real eigenfunction. It avoids replacing a failure to find a
regularity theorem by a claim that the original pair is impossible.

The remaining two-phase incoming condition is stronger than the diagnostic.
If V and W are the continued actual real phases, then

\[
 b_n^{\rm in}(V)+i b_n^{\rm in}(W)=\tfrac12c_n
                      \quad\text{for every integer }n.            \tag{7.3}
\]

The original realization requires (7.3), the complete walls, and the
outgoing remainder together. Neither a dimension count nor regularity
of the bounded-domain eigenfunctions proves or disproves (7.3).

There is a direct formula for executing this test without guessing an
incoming density. If v_n(R),v_n'(R) are the full Fourier Cauchy data of
a continued Helmholtz field on a physical circle, then

\[
 b_n^{\rm in}(v)=\frac{i\pi R}{4}
  [H_{|n|}^{(1)}(kR)v_n'(R)
       -k(H_{|n|}^{(1)})'(kR)v_n(R)].                              \tag{7.4}
\]

This follows by solving the two radial Cauchy equations and using
W_r(H_m^{(1)},H_m^{(2)})=-4i/(pi R). In particular substitution of
v_n=c_nJ_{|n|}+a_nH_{|n|}^{(1)} returns c_n/2 exactly. It preserves
all radial and angular channels.

At center o=0, write A_n=c_n/2+a_n for the total outgoing coefficient.
Reality of each continued real phase gives

\[
 b_n^{\rm in}(\Re U)=\tfrac12(c_n/2+\overline{A_{-n}}),\qquad
 b_n^{\rm in}(\Im U)=\tfrac1{2i}(c_n/2-\overline{A_{-n}}).          \tag{7.5}
\]

The actual far-field normalization gives
a_n=(i/4)i^{|n|}F_n, where F_n are the full Fourier coefficients of F.
They decay faster than any inverse power, since the compact-boundary
source formula makes F smooth. Also bar c_{-n}=(-1)^n c_n.
Consequently the incoming distributions of Re U and Im U have atomic
parts, respectively,

\[
 \tfrac12(\delta_d+\delta_{-d}),\qquad
 \tfrac1{2i}(\delta_d-\delta_{-d}),                                \tag{7.6}
\]

plus smooth densities determined by the same measured F. These two
atomic columns are independent. The diagnostic in section 8 realizes
only the first type; it does not resolve simultaneous rank two together
with the prescribed smooth remainders. Equations (7.4)--(7.6) make the
next range calculation explicit, but no rank bound on that actual
continuation map has been proved.

## 8. Exact counterconfiguration to incoming smoothing, not a counterpair

Rotate coordinates so d=e_1, without changing k, and define

\[
 \phi_\epsilon(x)=J_0(k|x|)+\epsilon\cos(kx_1),\qquad
                         0<\epsilon\ll1.                         \tag{8.1}
\]

This is an entire real Helmholtz solution. Its full Herglotz distribution
is

\[
 g_\epsilon(\alpha)=\frac1{2\pi}
           +\frac\epsilon2(\delta_0+\delta_\pi).                 \tag{8.2}
\]

The integral representation for J_0 follows by integrating the entire
plane-wave power series; J_0(t)=sum_{m>=0}(-t^2/4)^m/(m!)^2.
Its ODE follows by differentiating that convergent series.

Choose any two consecutive positive zeros a<b of J_0(kr), as zeros in
the physical radial variable. Such zeros exist: y=sqrt(r)J_0(kr)
solves y''+[k^2+1/(4r^2)]y=0 away from zero. With
y=rho sin eta, y'=k rho cos eta, one has
eta'=k cos^2 eta+[k^2+1/(4r^2)]sin^2 eta/k >= k.
Thus it has arbitrarily many zeros. Each positive zero is simple by
uniqueness of the nonzero radial ODE solution.

Choose disjoint closed collars about a and b on which
|partial_r J_0(kr)| has a positive lower bound c. Choose epsilon so that
epsilon k<c/2 and its value is smaller than half the absolute J_0 value
at the four collar endpoints. For every angle, (8.1) then has a unique
radial zero in each collar. Uniform monotonicity in r, followed by the
implicit function theorem, gives two periodic C-infinity radial graphs
r_a(theta),r_b(theta). They are embedded Jordan curves with a fixed
positive separation. Decreasing epsilon further retains the sign of
J_0 on the compact middle region. Consequently phi_epsilon has no zero
between these graphs and is a nonzero member of H^1_0(A_epsilon), where
A_epsilon is their complete annulus.

No limit with a collapsed gap or escaping support is involved. Every
selected small positive epsilon gives a genuine smooth bounded annulus
and a nonzero real Dirichlet eigenfunction at the original k^2.
Nevertheless (8.2) has atomic angular terms. In particular, for every
nonzero even n its incoming coefficient has modulus epsilon/2.
It is not in ell^2. The proposed general incoming-smoothing implication
is therefore false.

This diagnostic can even be embedded as one real phase of an exact
original-plane-plus-outgoing representation:

\[
 U_\epsilon(x)=e^{ikx_1}+\epsilon^{-1}H_0^{(1)}(k|x|),
 \qquad \Re U_\epsilon=\epsilon^{-1}\phi_\epsilon.                 \tag{8.3}
\]

The pole is inside both graph interiors. But (8.3) does not supply either
complete complex zero wall. Indeed its full far field is the constant
F=-4i/epsilon in (1.1). The left and right sides of the physical optical
identity (4.3) would be -4/epsilon and 4/epsilon^2, respectively. For
positive epsilon they have opposite signs. Thus no actual original
material enclosing the pole has (8.3) as its total field.

This explicitly pays the scope boundary: the example refutes smoothing
deduced from bounded spectral continuation, and shows that a real nodal
annulus plus an original incident term is insufficient. It is not B,
not an actual q, not a two-phase annular realization, and not evidence
against the original uniqueness statement. The first spectral route
failure is the false smoothing claim; the full original incoming and
both-phase realization remain unproved.

## 9. CGO transfer check: a fixed actual field cannot be a free leading amplitude

One primary-source search located arXiv:2610.12206v1. Only its abstract,
precise Theorem 1.2/Remark 1.4, and the beginning of its setup/proof were
read through the web tool. The theorem chooses a boundary datum depending
on the two configurations; it is not a theorem for the preassigned p.
The full local download failed with `Authentication failed, see inner
exception.` It was not retried through another download route. No theorem
or proof dependency from that paper is imported here.

The following calculation is independent and tests one concrete attempted
transfer. Let Phi be nonconstant holomorphic on a connected actual fluid
patch and let U be the fixed nonzero actual Helmholtz solution. Then

\[
 (\Delta+k^2)(e^{\tau\Phi}U)
     =4\tau e^{\tau\Phi}\Phi'(z)\partial_{\bar z}U.                \tag{9.1}
\]

Here Delta Phi=0 and grad Phi.grad Phi=0, while
grad Phi.grad U=2 Phi' partial_barz U. Multiplication retains a zero
trace where it exists, but it creates the body forcing (9.1).

There cannot be exact homogeneous solutions
e^{tau Phi}(U+r_tau) on the patch with r_tau ->0 in L^2_loc as tau->infinity.
Indeed, division by tau e^{tau Phi} in the equation gives

\[
 \tau^{-1}(\Delta+k^2)r_\tau
   +4\Phi'\partial_{\bar z}r_\tau
   +4\Phi'\partial_{\bar z}U=0.                                  \tag{9.2}
\]

In distributions the first two terms tend to zero if r_tau ->0 in
L^2_loc. Hence Phi' partial_barz U=0. On the open set where Phi' is
nonzero, U is holomorphic and therefore harmonic. Its Helmholtz equation
with k>0 forces U=0 there, and unique continuation is a contradiction.
No derivative bound on r_tau was silently used: distributional derivatives
of an L^2_loc sequence tending to zero tend to zero.

Thus a small-amplitude correction cannot turn the fixed actual U into
that CGO leading amplitude. This does not prohibit mathematical CGO test
functions, or a different exact integral identity using them. It identifies
the specific unpaid body term in this attempted transfer, rather than
adding a new physical illumination or assuming freely selectable input.

## 10. First open arrow and the next executable attack

The single first open arrow for this stage is:

> The complete original incoming condition (7.2), imposed simultaneously
> on both real phases and both complete walls, must supply an incompatibility
> with the positive comparison mass matrices (1.3)/(1.5). No such
> incompatibility has been derived.

The strongest immediately usable output is (6.2)--(6.3): any proposed
two-wall mechanism can be checked against this exact full-response matrix,
with b and q_+ kept distinct. It can reject a computed candidate class only
after complete actual norms and signs are paid. It does not itself certify
a root or a lower bound uniform over the original class.

The next general proof calculation is concrete: use the full real
Dirichlet eigenspace of a hypothetical complete annulus, continue only
those linear combinations that actually extend into G_-, and compute
their incoming coefficient map in the normalization (7.1). Separate its
two atomic coefficients at d and -d from its complete smooth incoming
remainder. The target is the full simultaneous equation (7.3), including
vanishing of that remainder, not square summability, a one-phase zero
wall, or a dimension count. Pair this map with the two-phase mass form
in (1.3), rather than replacing that mass by zero. For X2 perform this
separately for each actual U_j and retain the full hidden-fluid pieces.

More explicitly, for a real basis chi_l of this continuable subspace,
compute B_{nl}=b_n^{in}(chi_l) by (7.4) and its full mass Gram matrix
G_{lm}=int_A chi_l chi_m. The source equations are
sum_l(z_l B_{nl})=c_n/2 for all integers n, with both real components
of z_l retained. The two real coefficient vectors must be independent
in G and give the positive matrix (1.3). A result about only the atoms
must still pay the smooth remainder in (7.6). No arbitrary eigenfunction
is presumed continuable and no finite truncation of B is substituted.

This specifies an exact continuation/range calculation and the false
shortcut that must be avoided. It is not a claim that the calculation is
already closed, that arbitrary eigenfunctions continue, or that its
range has been characterized. The coordinator may instead choose a
different general route; no construction-seed review is being substituted
for P's responsibility.

## 11. Claim scope, limitations, and reproduction

| Item | Exact scope and present status |
|---|---|
| U | No complete original uniqueness proof |
| B | No exact original-plane equal-data pair |
| N | No certified non-diagonal near-root or controlled nonlinear sequence |
| P | No complete general N2 or X2 branch; no general promotion requested |
| D | Author-derived global gauge balance, phase-sensitive force formula, strict dilation-matrix constraint, exact off-root identity, and two failed-route diagnostics |
| N2 | OPEN; (1.3)/(1.4) are necessary conditions, not exclusion |
| X2 | OPEN; (1.5)/(5.5) keep all actual cells and hidden fluid |
| X0 / M | No new exclusion or promotion; inherited status unchanged |
| Finite fibers | Not used or re-proved; no injectivity inference |
| Whole verifier / Lean | Not submitted; no success claimed |

There is no computed numerical residual, candidate separation certificate,
or actual numerical field in this stage. Quantitative full-output residual,
root radius, and nonlinear contraction constants are UNKNOWN. The
diagnostic (8.1) has a qualitative positive separation proved by its
collars, but it is not a physical counterpair.

Reproduction is analytic:

1. Read the fixed problem and the three full comparison-domain proofs
   listed in section 2, with the errata.
2. Check (3.1)--(3.4) using H^1_0 tests, including the drift cross terms.
3. Recompute the two exterior Green identities and the 1/(4 pi) radiation
   coefficient; evaluate the bilinear one at -d to check (4.4).
4. Differentiate the Rellich vector, polarize, and keep the negative inner
   annular normal. For X2, sum over every full Q_j component.
5. Recompute the outer boundary flux (6.4), substitute q_+=b-Lambda T,
   and recover each term of (6.2), including both mixed matrices.
6. Check every integer incoming coefficient in (7.1)--(7.3), and the
   exact analytic zero-graph construction and optical failure in section 8.
7. Verify (9.1) directly and pass (9.2) to distributions. No external CGO
   existence theorem is needed for this obstruction.

No numerical claim relies on a program, sample, residual or hidden tail.
Hashes are file-integrity evidence only. No memory/search MCP operation,
nested role, Git operation, Goal operation, service repair, configuration
change, escalation, old-file edit or whole-proof verifier call was made.
The failed external download is preserved as a failure, not relabelled an
approval denial or successful retrieval. The result files are the authorized
stage record, not a claim of repaired native-memory persistence.

The stage is frozen before any current C exchange. Its end does not end
the round; controller stopping, any fresh nonauthor review, and archival
remain with main.
