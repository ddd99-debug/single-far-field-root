# Proof of the original-source and full-resonance trace-cost theorem

Stage 20261014T075449Z; N round04. **AUTHOR_UNVERIFIED.**
This is one proof with internal steps. None of those steps is cited as
a separately accepted fact. The complete definitions are in STATEMENT.md.

## 0. Exact accepted entrance

The mathematical predecessors used are the following, at these scopes.

* **a47c11bc04d476f2**, assertion 5 and proof §§9.1–9.3: the actual
  smooth matching field has compactly supported Lipschitz
  \(\widetilde\rho\), with
  \[
  L\widetilde\rho=a\,dx+\sigma,\quad
  \sigma=2|a_{\mathcal R}|\mathcal H^2|_{\mathcal R}
          +|q|dS|_{\Gamma_-}+|r|dS|_{\Gamma_+}\ge0.       \tag{0.1}
  \]
  The volume density is integrable, the entire measure is finite, and
  its stated singular pieces are complete. In particular the remaining
  interior zero set has zero volume and carries no extra singular
  measure, and neither wall-critical set carries an extra measure.
  Its proof §0.3 supplies the complete real Dirichlet eigenbasis and
  its energy-norm completeness; no eigenvalue is removed.
* **ccec61f8b1a236b2**, statement and proof §§0.1–0.2, 0.5, 1, 2, 3,
  and 5 at the interfaces used here: the matching field is smooth on
  the closed shell, is the original \(U_-\) throughout \(G_-\), and
  equals \(U_+\) throughout \(G_+\). The complete own-fluid outgoing
  Dirichlet problem is uniquely solvable at every fixed real \(k>0\),
  with bounded \(H^{1/2}\)-to-local-\(H^1\) solution map and weak normal
  map. Its outgoing Green function is symmetric in its two variables.
  Homogeneous solutions are real analytic in open fluid, and smooth
  zero-wall eigenfunctions are smooth up to each complete wall. Zero
  Cauchy data on an open smooth wall patch allow zero extension and
  continuation. The actual \(q\) and \(r\) have no constant complex
  phase on any nonempty open patch where nonzero; their nonzero sets
  are dense on their walls. These conclusions require no analytic wall.
* **2abf707933a28273**, analytic addendum A–B, supplies the same
  exterior continuity, trace/lift, and local regularity framework at
  the explicit smooth-domain hypotheses above. Its operator named
  \(\Lambda\) in the main statement is a single-layer operator and is
  not the \(\Lambda_+^{\rm out}\) used here. Its finite-codimension
  inequalities are not used in this proof.

The full hypotheses of these inputs match the original nested pair in
STATEMENT.md. The proof does not import a regular-divisor hypothesis
from e1a550f65eb9c368, a source-variation estimate, or an analytic-wall
hypothesis from another fact. Standard analytic source locations and
their precise specializations are recorded in DEPENDENCIES.md and
SOURCE_READINGS.md. No new external theorem is used as an unverified
black box.

The shell is connected. For \(x\in\Omega\), choose a path in the connected
open \(G_-\) from \(x\) to a point outside \(\overline{D_+}\). Before
its first exit from \(D_+\) it lies in \(\Omega\). Near that exit it
meets the inward collar of \(\Gamma_+\). A sufficiently small entire
inward collar avoids \(D_-\) by strict nesting and is connected because
\(\Gamma_+\) is connected. Thus every shell point is connected to this
one collar. The field \(U\) is not identically zero on any open fluid
set: analyticity and the connected own exterior would otherwise give
\(U=0\) at infinity, whereas \(U=p+O(|x|^{-1})\).

The elementary identity
\[
|\nabla U|^2=|\nabla\rho|^2+\rho a
             =|\nabla\rho|^2+\mu                         \tag{0.2}
\]
holds off \(Z\), hence almost everywhere. It follows by applying
\(|U|^2|z|^2=|\operatorname{Re}(\overline Uz)|^2+
|\operatorname{Im}(\overline Uz)|^2\) to each derivative.
In particular \(\mu\) is a bounded nonnegative function.

## 1. The unique original weighted residual and its positive gap

Let \(m_a=\vartheta_*(a\,dx)\), a finite measure on the circle. Pullback
\(\varphi\mapsto\varphi\circ\vartheta\) is an isometry from \(L^2(m_a)\)
onto \(T_a\), so \(T_a\) is closed. Its orthogonal projection \(P_a\)
exists by the Hilbert projection argument. The projection commutes with
conjugation. It is also an \(L^\infty\) contraction. For a real bounded
\(g\), orthogonality against the indicator of a measurable phase set
shows \(P_ag\le\|g\|_\infty\): otherwise testing on the set where that
inequality fails contradicts the equality of the integrals of \(g\)
and \(P_ag\) on that set. The lower bound is identical. Applying this
to \(\operatorname{Re}(e^{-i\alpha}g)\) for a countable dense set of
angles \(\alpha\) gives \(|P_ag|\le\|g\|_\infty\) for complex \(g\).
Representatives can be chosen bounded also on exceptional phase sets.

We need a local consequence of the actual conormal phase. There is
a nonzero inner-wall patch on which a real local argument of \(q\)
has a nonzero tangential derivative at some point. Indeed a nonzero
patch exists by dense nonvanishing; if every derivative of its local
argument were zero on a connected smaller patch, that argument would
be constant there, contrary to ccec61f8b1a236b2.

In inward shell normal coordinates \((y_1,y_2,n)\) at such a point,
\[
U(y,n)=nA(y,n),\qquad
A(y,n)=\int_0^1\partial_nU(y,sn)\,ds,\qquad A(y,0)=q(y).
\]
After shrinking, \(A\ne0\), and its argument \(\theta\) is smooth up to
\(n=0\). The nonzero tangential derivative allows the coordinates
\((\theta,y_2,n)\) on a product box \(I\times J\times[0,n_0)\).
Here \(a=\rho|\nabla\theta|^2>0\) when \(n>0\).

Suppose a smooth shell field \(g\) equals a measurable function of
\(\vartheta\) in \(H_a\). On this box the equality holds Lebesgue
almost everywhere. Choose a smooth unit-integral averaging weight
on a smaller rectangle in \((y_2,n)\), with \(n\) bounded away from
zero. Fubini identifies the phase function for almost every
\(\theta\in I\) with the average of the smooth function
\(g(\theta,y_2,n)\). This supplies a smooth representative on \(I\).
The equality with \(g\) then holds everywhere in the interior box by
continuity, and up to \(n=0\) by its smooth extension.

Apply this to \(g=e\in\mathcal E\cap T_a\). Its zero wall trace makes
that smooth phase representative zero throughout \(I\), hence \(e=0\)
on an open interior box. Analytic continuation in the connected shell
gives \(e=0\) everywhere. Thus
\[
\mathcal E\cap T_a=\{0\}.                               \tag{1.1}
\]
The map \((I-P_a)|_{\mathcal E}\) is injective and has finite-dimensional,
closed image. Projection of \((I-P_a)p\) onto that image gives an
existing and unique \(e_a\). Since \(p-e_a\) is bounded on the closed
shell, the contraction just proved gives bounded \(\phi_a,\psi_a\).
The normal equations, first against \(T_a\) and then against
\((I-P_a)\mathcal E\), give
\[
F_a(e)=0\quad(e\in\mathcal E),\qquad
P_a\psi_a=0,\qquad F_a(p)=F_a(p-e_a-\phi_a)=\delta_a^2.   \tag{1.2}
\]
If \(e_j\) is a real-valued basis of the real eigenspace, its complex
span is the whole \(\mathcal E\). Put \(u_j=(I-P_a)e_j\). The matrix
\(C_{ij}=\int a u_i u_j\) is positive definite by (1.1), and
\[
e_a=\sum_j(C^{-1}\beta)_j e_j,\qquad
\beta_i=\int a[(I-P_a)p]u_i.                            \tag{1.3}
\]
This fixes every original minimizing coefficient. This matrix \(C\)
is distinct from the possibly singular nodal Gram matrix later.

We next prove the strict gap, using the original plane. If
\(\delta_a=0\), then \(g=p-e_a\) is a phase function in \(H_a\). The
same box argument gives \(g=h(\theta)\) smoothly there. Its wall
trace is \(p\), so \(|h(\theta)|=1\) throughout \(I\), hence
\(|g|=1\) on an open interior box. The real analytic function
\(|g|^2-1\) vanishes throughout the connected shell. On a small ball
choose a real argument \(\eta\) of \(g\). From
\(L(e^{i\eta})=0\) we obtain
\[
\Delta\eta=0,\qquad |\nabla\eta|^2=k^2,\qquad
0=\Delta|\nabla\eta|^2=2|\operatorname{Hess}\eta|^2.
\]
Therefore on that ball \(g=c e^{i\xi\cdot x}\), with real \(\xi\),
\(|\xi|=k\), and \(|c|=1\). Analytic continuation extends this fixed
plane to the shell. Its complete outer trace equals \(p\).
If \(\xi-kd\ne0\), the continuous function
\((\xi-kd)\cdot x\) on the connected wall would lie in one discrete
coset of \(2\pi\mathbb Z\), hence be constant. The entire wall would
lie in an affine plane. A compact embedded surface without boundary
cannot do that: its local surface charts would be open subsets of
that plane, so its nonempty compact image would be both open and
closed in the plane. Thus \(\xi=kd\), \(c=1\), and \(e_a=0\).

We would consequently have \(p=h(\theta)\) on the phase box.
Differentiating \(p\) shows \(\nabla\theta\) is parallel to \(d\)
there: \(h'(\theta)\ne0\), since \(\nabla p=ikpd\ne0\).
The analytic vector \(J\times d\) is zero on that box and therefore
throughout \(G_-\).

Choose \(R\) so large that the whole obstacle lies in \(B_R\) and
\(|U/p-1|<1/2\) whenever \(|x|>R\). For each real \(t\), the points
\(x=td+y\), \(y\perp d,\ |y|>R\), lie in the open fluid. The principal
argument of \(U/p\) is well defined there. Its transverse derivatives
are zero because \(J\times d=0\). The exterior of a disk in the
two-dimensional plane \(d^\perp\) is connected; its argument is
constant in \(y\), and tends to zero as \(|y|\to\infty\).
Thus \(U/p\) is real on this open region. Its imaginary part is real
analytic, so \(H=U/p\) is real throughout the connected \(G_-\).
The demodulated equation
\[
\Delta H+2ik\,d\cdot\nabla H=0
\]
then gives \(\Delta H=0\) and \(d\cdot\nabla H=0\).
From every point in a sufficiently high forward half-space, the
forward ray stays in fluid. On that ray \(H\) is constant and tends
to one by the outgoing asymptotic. Hence \(H=1\) on that half-space
and, by continuation, throughout \(G_-\). This contradicts the zero
trace of \(U\) on the nonempty inner wall, since \(p\) never vanishes.
We have proved
\[
\delta_a^2>0.                                          \tag{1.4}
\]
No phase function was differentiated before the local averaging
argument made it smooth, and no global argument of \(U\) was chosen.

## 2. Full positive-measure traces and the literal source

Write \(M_0=\|\widetilde\rho\|_\infty\) and
\(M_1=\|\nabla\widetilde\rho\|_\infty\). For
\(h\in C_c^\infty(\mathbb R^3;\mathbb C)\), (0.1) gives
\[
\begin{split}
\int |h|^2d\nu
&=-2\operatorname{Re}\int\overline h\,
                 \nabla\widetilde\rho\cdot\nabla h
                   +k^2\int\widetilde\rho|h|^2\\
&\le2M_1\|h\|_2\|\nabla h\|_2+k^2M_0\|h\|_2^2
 \le C\|h\|_{H^1(\mathbb R^3)}^2.                       \tag{2.1}
\end{split}
\]
Positivity gives the same bound for both submeasures \(a\,dx\) and
\(\sigma\). Completion from smooth functions defines their continuous
\(H^1\) traces into the corresponding weighted \(L^2\) spaces.
The \(a\,dx\) trace is the ordinary Lebesgue representative: from
smooth approximants choose an almost-everywhere Lebesgue-convergent
subsequence and a weighted-\(L^2\) almost-everywhere-convergent
subsequence. Absolute continuity of \(a\,dx\) identifies the limits.
On every compact regular sheet patch, and on each smooth physical
wall, the ordinary local surface trace estimate gives the same
limit. Weights are bounded on each such compact patch; the accepted
classification leaves no additional singular piece to interpret.

A bounded \(H^1\) extension from the smooth shell is obtained by
reflection in finitely many wall charts, a partition of unity, and a
compact cutoff. It is only a Sobolev extension, with no PDE assertion
in material. The resulting measure traces are extension independent.
Indeed if \(h=0\) almost everywhere in \(\Omega\), then
\(\nabla h=0\) there almost everywhere. Identity (2.1), including its
equality, extends by density to \(H^1\), and its right side is zero
because \(\widetilde\rho,\nabla\widetilde\rho\) are supported in the
closed shell and the integrals are volume integrals. Thus
\(\operatorname{Tr}_\nu h=0\). Apply this to the difference of two
extensions. This proves the full shell bound and trace independence
claimed in A.

Since \(\psi_a\) is bounded and \(a\in L^1\), \(f_a=a\psi_a\in L^1\).
For all \(w\in H^1(\Omega)\),
\[
\int_\Omega |a\psi_a\overline w|
 \le\|\psi_a\|_{L^2(a\,dx)}\|w\|_{L^2(a\,dx)}
 \le C\delta_a\|w\|_{H^1(\Omega)}.                      \tag{2.2}
\]
The same ambient inequality on compactly supported tests proves that
the zero-extended density is in \(H^{-1}(\mathbb R^3)\), with compact
support in \(\overline\Omega\). This is one literal functional on
all \(H^1\), not just an unspecified extension from \(H^1_0\), and it
has no surface delta.

For completeness recover the full ball bound, also present in the
accepted amplitude proof. Choose a smooth \(0\le\chi\le1\), equal to
one on \(B_1\) and supported in \(B_2\). Testing (0.1) with
\(\chi((\,\cdot-x)/s)\), using positivity and then the absolute
gradient bound, gives uniformly in \(x\) and \(0<s\le1\),
\[
\nu(B_s(x))\le
 M_1s^2\|\nabla\chi\|_{L^1}
   +k^2M_0s^3\|\chi\|_{L^1}\le C_0s^2.                 \tag{2.3}
\]
Thus \(|f_a|\,dx\le\|\psi_a\|_\infty\nu\) yields the same
\(C_as^2\) estimate for the variation of the actual source.
It has no atoms. Layer integration, first excluding a ball of
radius \(\eta>0\) and then letting \(\eta\downarrow0\), gives
\[
\int_{|x-y|<s}\frac{|f_a(y)|}{|x-y|}\,dy
 \le \frac{|f_a|(B_s(x))}{s}
       +\int_0^s\frac{|f_a|(B_u(x))}{u^2}\,du
 \le2C_as.                                             \tag{2.4}
\]
This bound holds at all centers, including every critical point on
either wall. It does not assert that \(a\) or \(f_a\) is bounded.

## 3. The actual outgoing response and its complete-wall modulus

First construct \(W=\Phi_k*f_a\) in local \(H^1\). On any fixed bounded
target region cut off \(\Phi_k\) by a smooth compact function equal to
one on a ball containing all differences between that region and
\(\operatorname{supp}f_a\). The truncated kernel \(K\) is integrable,
and \(LK=-\delta_0+g\), where \(g\) is smooth, compactly supported and
away from the origin. Its Fourier transform is bounded at finite
frequency since \(K\in L^1\). At large frequency
\[
(k^2-|\xi|^2)\widehat K=-1+\widehat g
\]
gives \(|\widehat K|\le C(1+|\xi|^2)^{-1}\).
Hence multiplication by \(\widehat K\) maps \(H^{-1}\) to \(H^1\),
by the defining weighted Fourier norms. This proves the local
\(H^1\) assertion without dividing by the real-frequency denominator
near \(|\xi|=k\). The compact \(L^1\) source also gives the outgoing
asymptotic directly from the kernel.

The trace of \(W\) on the complete inner wall belongs to \(H^{1/2}\).
The accepted outgoing solution operator therefore constructs
\[
v_a=W-K_-(\operatorname{Tr}_-W),\quad Lv_a=-f_a,\quad
\operatorname{Tr}_-v_a=0.                              \tag{3.1}
\]
The difference of two such responses would be an outgoing homogeneous
zero-Dirichlet field in connected \(G_-\), hence zero. This proves
existence and uniqueness with the actual outgoing boundary condition.

The integral defining \(W(x)\) is absolutely finite at every point,
and uniformly bounded, by (2.4) for its near part and finite total
source mass for its far part. Let \(h=|x-x'|\le1/8\). On the union
of the \(3h\)-balls about \(x,x'\), both singular integrals are \(O(h)\)
by (2.4), enlarging the relevant radius to \(4h\) when necessary.
On the complement, the segment joining \(x,x'\) stays at a distance
comparable to \(|x-y|\) from \(y\), and the mean-value estimate gives
\[
|\Phi_k(x-y)-\Phi_k(x'-y)|
 \le C h\big(|x-y|^{-2}+k|x-y|^{-1}\big).               \tag{3.2}
\]
For \(3h\le|x-y|\le1\), each dyadic annulus contributes \(O(h)\)
to the inverse-square part by (2.3); there are
\(O(1+|\log h|)\) annuli. The inverse-distance part contributes
\(O(h)\) after summing its geometric series. For distances at least
one, the derivative of the kernel is bounded and the finite source
mass contributes \(O(h)\). Thus
\[
|W(x)-W(x')|\le C h(1+|\log h|).                       \tag{3.3}
\]
The constants can be fixed for the source. This is a potential
difference estimate, not an estimate of its gradient.

The correction \(K_-(\operatorname{Tr}_-W)\) is a homogeneous
\(H^1_{\rm loc}\) Helmholtz field throughout the open \(G_-\).
Accepted interior regularity makes it smooth on every slightly
enlarged compact subset of \(G_-\). Its local Lipschitz bound combines
with (3.3) to give the asserted modulus for \(v_a\).
Strict nesting puts the compact complete \(\Gamma_+\), with a full
neighborhood on both sides, inside \(G_-\). Hence the estimate includes
the entire outer wall. It gives no regularity through the inner
material, and no global \(C^1\) estimate at nodes.

Here is a literal Green representation with the entire source retained.
Write \(G_-(x,y)=\Phi_k(x-y)-H_-(x,y)\). For \(x\) in a compact
\(K\Subset G_-\), symmetry gives \(H_-(x,y)=H_-(y,x)\).
As a function of \(y\), the latter is the homogeneous outgoing
solution with the smooth inner-wall data \(\Phi_k(y-x)\).
Because \(x\) stays a positive distance from \(\Gamma_-\), accepted
boundary and interior estimates bound \(H_-(x,y)\) and the needed
\(x\)-derivatives uniformly for \(y\in\overline\Omega\).
In particular \(\int H_-(x,y)f_a(y)\,dy\) is absolutely convergent.

To identify it with the correction in (3.1), first cut \(f_a\) off
within distance \(1/j\) of \(\Gamma_-\). Denote the resulting density
by \(f_j=a\psi_a\eta_j\), with \(0\le\eta_j\le1\) and
\(\eta_j\to1\) in \(\Omega\). Then \(f_j\to f_a\) in \(L^1\)
and in ambient \(H^{-1}\): inequality (2.2) applied to
\(\psi_a(1-\eta_j)\) bounds the latter norm by its \(L^2(a\,dx)\)
norm, which tends to zero. For \(f_j\), separation from the wall
justifies exchanging its integral with the bounded outgoing
Dirichlet operator, so its correction equals \(\int H_-f_j\).
These integrals converge uniformly on \(K\) by the preceding kernel
bound and \(L^1\) convergence. The operator construction converges
in local \(H^1\) by the \(H^{-1}\)-to-\(H^1\) estimate and the accepted
exterior map. The limits agree. Together with (2.4) this proves the
literal absolutely convergent formula \(\int G_-f_a\).
It is not an \(H^{-1}\) pairing against a pole kernel presumed to be
in \(H^1\).

## 4. Full Green law, resonant compatibility, and signed complement

For zero-trace \(w\), the weak equation is \(Q(v_a,w)=F_a(w)\).
Because \(F_a\) is defined on all \(H^1(\Omega)\), the continuous
functional \(Q(v_a,w)-F_a(w)\) descends to the complete two-wall
trace space. A bounded lift defines \(q_{v_a},r_{v_a}\in H^{-1/2}\)
and gives exactly (A), with the inner minus sign from
\(n_\Omega=-\nu_-\). This also proves independence of the lift.
The global source in \(G_-\) is only the volume density \(f_a\);
there is no delta on \(\Gamma_+\). Testing across that wall shows
that the shell conormal equals the exterior conormal. Therefore
\(r_{v_a}=\Lambda_+^{\rm out}t_a\).

For \(z\in\mathcal E\), (1.2) gives \(Q(v_a,z)=F_a(z)=0\).
Alternatively integrate by parts on the smooth \(z\), using \(Lz=0\):
\[
Q(v_a,z)=\int_{\Gamma_+}t_a\overline{r_z}\,dS
          -\int_{\Gamma_-}\operatorname{Tr}_-v_a\,
                                      \overline{q_z}\,dS
        =\int_{\Gamma_+}t_a\overline{r_z}\,dS.           \tag{4.1}
\]
Thus all the conormal compatibility conditions are retained. Testing
(A) with \(v_a\) and taking real parts gives the complete energy
identity in A. In particular its outer Hermitian work has not been
set to zero.

For an explicit full spectral description, choose the complete real
\(L^2\) orthonormal Dirichlet basis \((e_j,\lambda_j)\) from
a47c11bc04d476f2, and put \(f_j=F_a(e_j)\). The reduced solution is
\[
w_0=\sum_{\lambda_j\ne k^2}
             \frac{f_j}{\lambda_j-k^2}e_j\in H^1_0(\Omega).
                                                               \tag{4.2}
\]
Its convergence follows from
\(\sum_j|f_j|^2/\lambda_j<\infty\), which is the dual energy expansion.
The ratios \(\lambda_j^2/(\lambda_j-k^2)^2\) are bounded off the
finite eigenspace at \(k^2\). There is no positive-sign assertion for
the denominators: **every eigenvalue below \(k^2\) remains**.
The omitted resonant coefficients in this particular inverse are
retained separately below; their source coefficients vanish by (1.2).

For an arbitrary bounded \(H^1\) lift \(\ell\) of \((0,t_a)\), the
functional \(H_\ell(w)=Q(\ell,w)\) on \(H^1_0\) annihilates
\(\mathcal E\) by (4.1). Let \(R_D\) be the full reduced inverse
defined by (4.2) for any such compatible functional, and let
\(\Pi_{\mathcal E}\) be the \(L^2\) projection onto the whole
\(\mathcal E\). Then
\[
h_{t_a}=\ell-R_DH_\ell-\Pi_{\mathcal E}\ell
\]
is homogeneous, has traces \((0,t_a)\), and is \(L^2\)-orthogonal to
\(\mathcal E\). The definition is independent of the lift: for a
zero-trace difference \(\eta\),
\(R_D[Q(\eta,\cdot)]=\eta-\Pi_{\mathcal E}\eta\), by the complete
spectral expansion. Consequently
\[
v_a|_\Omega=w_0+h_{t_a}+e_v,\quad e_v\in\mathcal E,\qquad
r_{w_0}+r_{h_{t_a}}+r_{e_v}=\Lambda_+^{\rm out}t_a,
\quad q_{v_a}=q_{w_0}+q_{h_{t_a}}+q_{e_v}.              \tag{4.3}
\]
The source functional used for \(w_0\)'s conormals is the same \(F_a\).
The outgoing response determines \(t_a\) and \(e_v\) through the full
coupling, rather than selecting a zero resonant representative.
This is only bookkeeping for the already unique response, and is
not an inversion of a resonant real-frequency shell problem.

