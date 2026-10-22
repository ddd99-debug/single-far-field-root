# Proof of the response criterion and its ambient C1 consumer

Worker stage11n, continuation round19. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or made.**
All new arguments below are internal to this one proposed theorem.
Definitions and quantifiers are those of STATEMENT.md. Sesquilinear
forms are linear in the first variable. Distributional pairings
without a conjugate are bilinear.

## 0. Dependencies and the change of hypothesis

The native inputs are **4cd51a75ed22d09d**, part 1 (the nonzero complete
known-side variational restriction) and part 6 (hidden-fluid accounting);
**e069ec44db95bf21**, parts 1–3 (common unbounded fluid and exact original
CB N/X exhaustion); and **9777c4cd61c4e2fd**, first conclusion (the whole
outer wall of a strictly nested matched pair is analytic). Only the
optional spherical reference invokes **788781237016f43a**, part 3,
with its exact P1/P2 premises, to supply (W).

The proof architecture in Sections 1–5 below adapts Sections 3–6 of
the accepted 788781237016f43a proof, whose author is stage11a round16,
with its stage11a15 and stage11b7 sources. The mass, mask, full-gradient
and complete-component mechanisms originate in C043 phase032; the
outgoing confinement also appears in phase031. They are credited,
not claimed as new mechanisms. Every carrying argument under the new
hypotheses is given here. In particular, the capacity theorem is never
applied after substituting a different premise.

There are two genuine applicability obligations. First, the input ball
\(B_L\) is prescribed before the competitor confinement radius is known.
Actual outgoing propagation must transfer its field error to a larger
fixed ball. Second, the new geometric premise must imply continuity of
the actual original-p zero extensions independently of capacity.
Section 6 supplies that implication by a full weak-form pullback.

## 1. Propagation from the prescribed ball and confinement

Choose once and for all radii
\[
 R<r_-<\rho<r_+<L.
\]
All constants in this section depend only on these fixed radii and on
\(k\), unless reference data are explicitly added. If \(C\) is an
admissible obstacle with \(\overline C\subset B_R\), the actual
\(s_C=u_C-p\) solves Helmholtz on the fixed annulus
\(B_L\setminus\overline{B_R}\) and is outgoing outside it.
Interior elliptic estimates on nested fixed annuli, followed by the
three-dimensional Sobolev embedding for an integer order at least
three, give
\[
 \|s_C\|_{C^1(S_\rho)}
 \le C\|s_C\|_{H^1(B_L\setminus\overline{B_R})},
 \qquad S_\rho=\partial B_\rho.                            \tag{5}
\]
For completeness, localizing with finitely many fixed cutoffs in the
annulus gives the interior estimates
\(\|z\|_{H^{m+2}(A')}\le C_m\|z\|_{H^m(A)}\) for Helmholtz
solutions and fixed \(A'\Subset A\). Iteration starting from \(H^1\)
and restriction to \(S_\rho\) gives (5). No chart of \(\partial C\)
occurs in this estimate.

With \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\) and \(\nu_y\) pointing out
of \(B_\rho\), the complete outgoing representation is
\[
 s_C(x)=\int_{S_\rho}
 \bigl[s_C(y)\partial_{\nu_y}\Phi_k(x-y)
             -\Phi_k(x-y)\partial_{\nu_y}s_C(y)\bigr]\,dS_y,
 \qquad |x|>\rho.                                         \tag{6}
\]
This is the exterior Green identity with the outgoing condition at
infinity; its sign uses the normal out of the ball, opposite to the
inner normal of the exterior integration region.

If \(\|u_C-u_0\|_{H^1(B_L)}<1\), (5) bounds both Cauchy data in (6)
by a number depending only on \(A_0,k,d,R,L\). For \(|x|\ge2\rho\),
both kernels in (6) are bounded by a constant times \(|x|^{-1}\).
Consequently there is one \(C_{\rm tail}<\infty\), chosen for this
whole response neighborhood before \(C\) or any competitor, such that
\[
 |s_C(x)|\le C_{\rm tail}/|x|\quad(|x|\ge2\rho).
\]
Fix
\[
 M>\max\{R,2\rho,2C_{\rm tail}\},\qquad
 T>\max\{L,M\}+1.                                        \tag{7}
\]
The coefficient-one incident field has \(|p|=1\), so
\[
 |U_C(x)|\ge\tfrac12\quad (|x|\ge M).                     \tag{8}
\]

We also need propagation of the error, not just a bound. If
\(z=s_C-s_{A_0}\), then \(z=u_C-u_0\) on the fixed outer annulus,
and \(z\) is an outgoing Helmholtz solution there and beyond. Applying
(5) to \(z\) bounds its full Cauchy data on \(S_\rho\) by
\(C\|u_C-u_0\|_{H^1(B_L)}\). Apply (6) to \(z\). For
\(r_+\le |x|\le T\), the kernels and their first x-derivatives are
uniformly bounded, since \(|x-y|\ge r_+-\rho>0\).
Integration over this fixed region, together with the given error on
\(B_L\), proves
\[
 \|u_C-u_0\|_{H^1(B_T)}
 \le C_T\|u_C-u_0\|_{H^1(B_L)}.                            \tag{9}
\]
The larger ball may contain both materials; its new portion outside
\(B_L\) is entirely fluid, and the smaller-ball norm already includes
the two materials. The same argument works for every fixed finite
\(T\). This is where using the actual outgoing responses, rather than
arbitrary approximating functions in \(H^1(B_L)\), is essential.

Now take any matched legal CB pair \((D,B)\) with
\(\overline D\subset B_R\) and \(\|u_D-u_0\|_{H^1(B_L)}<1\).
Fact e069ec44db95bf21, part 1, gives \(U_D=U_B\) on \(E=E(D,B)\).
Let \(r_*\) be the maximum of \(|x|\) on \(\overline B\).
If \(r_*\ge M\), choose a maximizing point \(x_*\in\partial B\).
The point is on the boundary because an interior ball would permit a
strictly larger radius. Since \(r_*>R\), \(x_*\) is in \(G_D\).
For every \(t>0\), \((1+t)x_*\) lies outside both closed obstacles;
the whole outward ray connects to infinity in their common fluid.
It is therefore in \(E\). Sending \(t\downarrow0\), smooth-wall
continuity and the actual zero trace of \(U_B\) imply
\(U_D(x_*)=0\), contradicting (8). Thus
\[
 \overline B\subset B_M.                                  \tag{10}
\]
The entire connected exterior of \(\overline{B_M}\) belongs to \(E\),
so, with \(\mathcal K=\mathbb R^3\setminus E\),
\[
 \mathcal K\subset\overline{B_M},\qquad
 \overline{O_D}\subset\overline{B_M}\Subset B_T.             \tag{11}
\]
This includes all hidden common fluid and all other filled portions.
There is no norm bound on \(U_B\) in (5)–(11).

## 2. Complete one-sided restrictions and their original amplitude

If \(O_D\ne\varnothing\), fact 4cd51a75ed22d09d, part 1, gives
\[
 U_D|_{O_D}\ne0,\qquad U_D|_{O_D}\in H^1_0(O_D),\qquad
 \int_{O_D}\nabla U_D\cdot\nabla\overline\varphi
       =k^2\int_{O_D}U_D\overline\varphi
 \quad(\varphi\in H^1_0(O_D)).                             \tag{12}
\]
It applies to this complete filled open set even when its boundary is
rough or it has arbitrarily many components. Extend the restriction
by zero, using the definition of \(H^1_0\). Then
\[
 \begin{split}
 w_D&=\mathbf1_{O_D}u_D\in H^1_0(B_T),\qquad w_D\ne0,\\
 \nabla w_D&=\mathbf1_{O_D}\nabla u_D\quad\hbox{a.e.},\\
 \|\nabla w_D\|_2^2&=k^2\|w_D\|_2^2,
 \qquad\operatorname{supp}w_D\subset\overline{B_M}.
 \end{split}                                               \tag{13}
\]
The last equality tests (12) by the restriction itself. All norms here
are those of its original physical amplitude.

There is still an interface source. For every
\(\varphi\in C_c^\infty(\mathbb R^3)\), its full expression is
\[
 \langle(\Delta+k^2)w_D,\varphi\rangle
 =-\int_{O_D}\nabla U_D\cdot\nabla\varphi
     +k^2\int_{O_D}U_D\varphi.                             \tag{14}
\]
We do not set (14) to zero for unrestricted tests. No distribution at
a nodal set or at a material wall is removed.

To specify the hidden-fluid content, put
\(H=(G_D\cap G_B)\setminus\overline E\) and \(M_D=B\cap G_D\).
Up to null original walls, \(O_D=M_D\sqcup H\); its field on every
hidden component is its own \(U_D\). A portion of \(\partial B\)
interior to \(O_D\) is not excised as an artificial boundary.
If \(O_B\) and \(w_B\) are defined in the same way, fact
4cd51a75ed22d09d, part 6, gives
\[
 u_D-u_B=w_D-w_B\quad\hbox{a.e.}                           \tag{15}
\]
The field used in the proof is \(w_D\), which in X need not be
\(u_D-u_B\). No estimate or convergence of the latter difference, of
\(u_B\), or of both physical wall sources is inferred from (13).

## 3. Positive exterior mass in a hypothetical failing sequence

We prove that positive joint thresholds exclude \(O_D\ne\varnothing\).
If no such thresholds exist, for each positive integer \(n\) choose a
matched legal pair \((D_n,B_n)\) with
\[
 \overline{D_n}\subset B_R,\quad O_n:=O_{D_n}\ne\varnothing,
 \quad \|u_{D_n}-u_0\|_{H^1(B_L)}<1/n,
 \quad |D_n\triangle A_0|<1/n.                             \tag{16}
\]
After deleting finitely many indices, (7)–(11) give the same \(M,T\)
for all pairs. Set \(u_n=u_{D_n}\), \(\chi_n=\mathbf1_{O_n}\), and
\(w_n=\chi_nu_n\). In particular, (9) gives
\[
 u_n\longrightarrow u_0\quad\hbox{strongly in }H^1(B_T).     \tag{17}
\]

Let \(C_S\) be a fixed Sobolev constant in
\(\|v\|_6\le C_S\|\nabla v\|_2\) for compactly supported complex
\(H^1\) functions on \(\mathbb R^3\). By Hölder and (13),
\[
 \|w_n\|_2\le |O_n|^{1/3}\|w_n\|_6
        \le C_S k |O_n|^{1/3}\|w_n\|_2.
\]
The field is nonzero, so cancellation gives the amplitude-independent
support-volume bound
\[
 |O_n|\ge v_k:=(C_Sk)^{-3}>0.                              \tag{18}
\]
This cancellation does not replace the physical field by a normalized
eigenfunction.

The reference material has positive volume and \(u_0=0\) on it.
The relevant error is paid explicitly by
\[
 O_n\cap A_0\subset A_0\setminus\overline{D_n},\qquad
 |O_n\cap A_0|\le |D_n\triangle A_0|\longrightarrow0.       \tag{19}
\]
Write \(Q=B_T\setminus\overline{A_0}\) and
\(Z_0=\{x\in G_0:U_0(x)=0\}\). The actual \(U_0\) is nontrivial
and real analytic on connected \(G_0\). Nontriviality follows from
\(U_0=p+O(|x|^{-1})\) and \(|p|=1\). Analyticity can be seen by
applying harmonic analyticity to the real and imaginary parts of
\(e^{ks}U_0(x)\) on \(G_0\times\mathbb R_s\), since its
four-dimensional Laplacian is zero.

We record the zero-volume consequence without a regularity hypothesis
on \(Z_0\). The real analytic function \(h=|U_0|^2\) is nontrivial.
At any zero of \(h\), some derivative of positive finite order is
nonzero, since an infinite-order zero would give a zero neighborhood
and then identical vanishing on connected \(G_0\). If
\(\partial^\beta h\ne0\) is of minimal order there, choose
\(j\) with \(\beta_j>0\) and put \(\alpha=\beta-e_j\). Then
\(\partial^\alpha h=0\) and
\(\nabla\partial^\alpha h\ne0\) at that point. It follows that
\[
 Z_0\subset\bigcup_{\alpha\in\mathbb N_0^3}
 \{x\in G_0:\partial^\alpha h(x)=0,
                    \ \nabla\partial^\alpha h(x)\ne0\}.
\]
Every regular zero set on the right has a countable smooth-graph
cover by the implicit function theorem and hence has volume zero.
Thus \(|Z_0|=0\). This does not establish (W) and does not make a
possible interface distribution vanish.

Since \(Q\) has finite measure, there is \(a>0\) with
\[
 |\{x\in Q:|U_0(x)|<a\}|<v_k/4.
\]
By (19), for large \(n\), \(|O_n\cap A_0|<v_k/4\).
The smooth reference boundary has measure zero. From (18),
\[
 |O_n\cap Q\cap\{|U_0|\ge a\}|\ge v_k/2.
\]
Consequently (17) gives the original-amplitude lower bound
\[
 \|w_n\|_2
 \ge\|\chi_nu_0\|_2-\|u_n-u_0\|_{L^2(B_T)}
 \ge a\sqrt{v_k/2}-o(1).                                  \tag{20}
\]
This is positive mass in the reference exterior. No uniform lower
pointwise bound for the moving response near its wall is used.


## 4. The full binary mask, entire gradient, and complete components

The identities (13) and convergence (17) bound \(w_n\) in \(H^1_0(B_T)\).
After taking one common subsequence, Rellich compactness gives
\[
 \begin{split}
 w_n&\rightharpoonup w\quad\hbox{in }H^1_0(B_T),\\
 w_n&\to w\quad\hbox{in }L^2(B_T)\hbox{ and a.e.},\\
 u_n&\to u_0\quad\hbox{a.e.}
 \end{split}                                               \tag{21}
\]
The supports of \(w_n\), hence of the zero extension of \(w\), lie in
\(\overline{B_M}\).

At almost every \(x\in Q\setminus Z_0\), the nonzero limit
\(u_n(x)\to U_0(x)\) permits division for all sufficiently large \(n\).
Thus
\[
 \chi_n(x)=\frac{w_n(x)}{u_n(x)}
       \longrightarrow \theta(x):=\frac{w(x)}{U_0(x)}
       \in\{0,1\}.                                       \tag{22}
\]
Define \(\theta=0\) on \(A_0\), its boundary, \(Z_0\), and outside
\(B_T\). The assignments on the two null sets are only measurable
representative choices, not trace conditions. In \(A_0\),
\(|w_n|\le |u_n|\) and (17) give \(w=0\). Since \(|Z_0|=0\),
dominated convergence on \(Q\), and then (19) on \(A_0\), prove
\[
 \chi_n\longrightarrow\theta\quad\hbox{in }L^1(B_T).        \tag{23}
\]
No division was performed in the material or on the complex zeros.

On all of \(Q\), the exact identity for the entire gradient is
\[
 \nabla w_n-\theta\nabla U_0
 =\chi_n(\nabla u_n-\nabla u_0)
        +(\chi_n-\theta)\nabla U_0.                        \tag{24}
\]
The first term tends to zero in \(L^2\) by (17). The squared modulus
of the second is dominated by \(4|\nabla U_0|^2\in L^1(Q)\) and
tends to zero almost everywhere by (22), apart from the null
\(Z_0\). It therefore tends to zero in \(L^2\).
In particular the fixed dominating function has zero integral on
\(Z_0\); every moving-field error near that set is already included
in the first term of (24). This uses volume-zero of \(Z_0\), not
capacity-zero or removability of a source supported there.

On \(A_0\), \(\nabla u_0=0\) almost everywhere and
\[
 \|\nabla w_n\|_{L^2(A_0)}
 \le\|\nabla u_n-\nabla u_0\|_{L^2(A_0)}\longrightarrow0.
\]
The smooth reference wall has volume zero. Identifying the weak
gradient in (21) therefore gives
\[
 \begin{gathered}
 w_n\to w\quad\hbox{strongly in }H^1(B_T),\\
 w=\theta U_0,\qquad \nabla w=\theta\nabla U_0
                   \quad\hbox{a.e. on }Q,\\
 w=\nabla w=0\quad\hbox{a.e. in }A_0.                       \tag{25}
 \end{gathered}
\]
The common zero collar outside \(\overline{B_M}\) makes the zero
extensions converge strongly in \(H^1(\mathbb R^3)\) as well.
From (20),
\[
 \|w\|_{L^2(G_0)}
 =\|w\|_{L^2(\mathbb R^3)}
 \ge a\sqrt{v_k/2}>0.                                    \tag{26}
\]
Thus the limiting mass has not migrated into the reference material.

Define \(\Theta=w/U_0\) only on the full nonzero exterior
\(\mathcal O_0\). On every compact subset there, \(U_0^{-1}\) and
its first derivatives are bounded. The Sobolev product rule and
(25) imply \(\Theta\in H^1_{\rm loc}(\mathcal O_0)\) and
\[
 \nabla\Theta=\frac{\nabla w}{U_0}
                    -\frac{w\nabla U_0}{U_0^2}=0.         \tag{27}
\]
For points outside \(B_T\) the quotient is zero; the collar between
\(B_M\) and \(S_T\) ensures that no artificial jump was introduced.
Equation (27) never extends the reciprocal across \(Z_0\).

Poincaré's inequality makes \(\Theta\) almost everywhere constant on
each ball compactly contained in \(\mathcal O_0\). Any two points in
one connected open component can be joined by a finite chain of such
overlapping balls. Consequently \(\Theta\) has one constant value
\(a_C\in\{0,1\}\) almost everywhere on each complete component \(C\).
There are at most countably many components, since each contains a
rational point. These componentwise statements therefore hold
simultaneously almost everywhere on the whole nonzero exterior.

By (W), every \(C\) is unbounded. It contains a point outside
\(\overline{B_M}\), and a small ball there still inside \(C\).
On this ball \(w=0\) and \(U_0\ne0\), forcing \(a_C=0\).
Thus \(w=0\) almost everywhere on \(\mathcal O_0\). It is already
zero in \(A_0\); the remaining reference wall and \(Z_0\) have
measure zero. This contradicts (26).

The contradiction proves that there are \(\varepsilon_H,\varepsilon_V>0\)
excluding nonempty \(O_D\) for every matched pair satisfying (1).
They can be decreased so that \(\varepsilon_H<1\), as required in
Section 1. For example, the impossibility of (16) implies that for
some integer \(n_0\), the joint bounds \(1/n_0\) exclude every such
pair, and both thresholds can be taken to be \(1/n_0\), decreased
if necessary. This is an existence proof of fixed thresholds from
independent response and measure inputs, not a definition of a
budget by the desired contradiction.

## 5. Original CB branches and the analytic-wall exit

Let \(D\ne B\) be any matched legal CB pair under these thresholds.
Fact e069ec44db95bf21, parts 1–3, exhausts the original pair by
\[
 \overline D\Subset B,\qquad
 \overline B\Subset D,\qquad
 \text{X with a nonempty exposed transverse intersection}. \tag{28}
\]
The first branch has \(E=G_B\) and
\(O_D=B\setminus\overline D\ne\varnothing\).

In X, part 2 of that fact supplies a coordinate box at an exposed
intersection with \(G_D=\{a>0\}\), \(G_B=\{b>0\}\), and the whole
quadrant \(\{a>0,b>0\}\) in \(E\). The nonempty open sector
\(\{a>0,b<0\}\) lies in \(G_D\) and in the interior of \(B\);
it is disjoint from \(\overline E\) and therefore is in \(O_D\).
Thus X also has \(O_D\ne\varnothing\). Both branches are excluded
by Section 4. The remaining branch is exactly \(\overline B\Subset D\).

There is no fourth contact branch being suppressed here.
The cited accepted theorem propagates same-side exposed coincident
patches to equality in the CB class, rules out opposite-side exposed
contacts, and asserts strict N/X exhaustion for every distinct
original matched pair. It does not require a classification or
deletion of hidden contacts. This proves part 1 of the statement.

If \(\partial D\) has a genuinely nonanalytic point, the remaining
branch is impossible as well. Apply the first conclusion of
9777c4cd61c4e2fd to the original inner obstacle \(D_-=B\) and
outer obstacle \(D_+=D\). Its smoothness, connected material and
complete wall, connected own exterior, strict nesting, same original
\(k,d,p\), outgoing conditions and equality of complete complex FF4
data are precisely present. It states that the entire outer wall
\(\partial D\) is real analytic. This contradicts the chosen wall
point. The accepted assertion includes critical zeros and does not
require a nonzero outer conormal at that point. Only its first
conclusion is invoked; its shape-lifting and jet-source conclusions
play no role. This proves part 2.

## 6. Independent C1 stability of the actual response

This section proves part 3 without capacity. It uses a fixed inner-zero,
outer-free variational space and the physical outgoing boundary
operator. The method is the fixed-domain variational pullback already
present in Kirsch's 1993 proof and in C137's independent response budget.
The new use here is a qualitative C1 consumer for a one-known-body,
arbitrary-competitor theorem, including Eulerian zero extensions.

### 6.1 The full fixed outgoing problem

On the prescribed ball let
\[
 H=H^1(B_L;\mathbb C),\qquad
 V_0=\{v\in H:v=0\text{ a.e. in }A_0\}.                   \tag{29}
\]
This is a closed subspace. For this smooth volume obstacle it is
exactly the space of zero extensions of exterior \(H^1\) functions
with zero trace on the complete inner wall. To check the correspondence,
the two traces of a whole-ball \(H^1\) function agree across a smooth
wall, so a material-side zero value gives the exterior zero trace.
Conversely a zero exterior trace allows zero extension across the
wall in local smooth charts, with the weak gradient extended by zero.
The outer trace \(\gamma:H\to H^{1/2}(S_L)\) is free; (29) is not
\(H^1_0(B_L\setminus\overline{A_0})\).

Let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
Dirichlet-to-Neumann map for the exterior of the ball, with normal
pointing out of the ball. The fixed form and original load are
\[
 \begin{split}
 a_{\rm id}(v,w)
 &=\int_{B_L}\left(\nabla v\cdot\nabla\overline w
                              -k^2v\overline w\right)
          -\langle T_{k,L}\gamma v,\gamma w\rangle,\\
 f_p(w)&=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
 \end{split}                                               \tag{30}
\]
The boundary pairing is linear in its first argument and antilinear
in its second. Thus \(f_p\) belongs to the continuous antidual \(V_0'\).

We recall the complete fixed-sphere facts used to prove invertibility,
also supplied in 788781237016f43a, proof Section 1.2, independently of
its capacity argument. In all spherical harmonic degrees
\(\ell=0,1,\ldots\) and all their orders, the DtN multiplier is
\[
 t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
\]
Writing \(h_\ell^{(1)}=j_\ell+i y_\ell\), the real Wronskian
\(j_\ell y_\ell'-j_\ell' y_\ell=(kL)^{-2}\) at the argument \(kL\)
shows that no denominator vanishes and
\(\operatorname{Im}t_\ell=1/(kL^2|h_\ell^{(1)}(kL)|^2)>0\).
The fixed-argument large-degree expansion is
\(t_\ell=-(\ell+1)/L+O((\ell+1)^{-1})\).
It implies boundedness on the stated trace spaces. With \(T_{0,L}\)
having multipliers \(-(\ell+1)/L\), it also implies compactness of
\(T_{k,L}-T_{0,L}:H^{1/2}\to H^{-1/2}\), by truncating its diagonal
in the weighted harmonic norms. Every low mode is retained.

The form
\[
 b(v,w)=\int_{B_L}(\nabla v\cdot\nabla\overline w+v\overline w)
                    -\langle T_{0,L}\gamma v,\gamma w\rangle
\]
is bounded and coercive on \(H\), hence on \(V_0\), because the
boundary term has nonnegative real quadratic form. The difference
\(a_{\rm id}-b\) is compact: its volume term uses the compact
embedding into \(L^2(B_L)\), and its boundary term uses the compact
operator just described. Thus the operator
\(\mathcal A_{\rm id}:V_0\to V_0'\) of \(a_{\rm id}\) is Fredholm of
index zero.

If \(a_{\rm id}(v,w)=0\) for every \(w\in V_0\), taking \(w=v\) and
imaginary parts shows \(\operatorname{Im}\langle
T_{k,L}\gamma v,\gamma v\rangle=0\). The convergent harmonic sum has
strictly positive coefficients in each degree, so \(\gamma v=0\).
Its exact outgoing exterior extension is zero. The variational
identity gives the matching conormal on \(S_L\); extending by that
outgoing solution gives a weak homogeneous Helmholtz solution on
all connected \(G_0\). Unique continuation from the exterior of
the ball makes it zero on \(G_0\). Membership in \(V_0\) makes it
zero in \(A_0\), too. Hence the kernel is zero, and
\[
 \mathcal A_{\rm id}\text{ is invertible},\qquad
 M_0:=\|\mathcal A_{\rm id}^{-1}\|_{V_0'\to V_0}<\infty.    \tag{31}
\]
No interior or shell nonresonance enters this exterior argument.
There is no asserted positive lower bound uniform in \(\ell\) for
the imaginary DtN coefficients.

Green's identity for the actual reference field gives
\[
 a_{\rm id}(u_0,w)=f_p(w)\quad(w\in V_0).                  \tag{32}
\]
The same identity holds on the corresponding inner-zero space for
each admissible obstacle in \(B_R\). Its outer boundary relation is
\(\partial_r U-T_{k,L}\gamma U=\partial_r p-T_{k,L}\gamma p\).
It is \(U-p\) that extends outgoing. This exact relation identifies
the variational field with the actual total field for the unchanged
coefficient-one incident wave.

### 6.2 Pullback and uniform coefficient perturbation

Let \(\Phi\) be as in the statement, write \(\Psi=\Phi^{-1}\), and
temporarily suppose \(t=t(\Phi)<1/2\). Define, on the fixed ball,
\[
 J(x)=D\Phi(x),\qquad j(x)=\det J(x),\qquad
 A(x)=j(x)J(x)^{-1}J(x)^{-T}.                             \tag{33}
\]
The derivative closeness makes \(j>0\). Invertibility and identity
outside \(B_S\) imply \(\Phi(B_L)=B_L\): an interior point could not
map outside the ball, where its image is already its own preimage.
The map is the identity on an entire neighborhood of \(S_L\).

For small enough \(t\), the displacement bound and the positive
distance from \(\overline{A_0}\) to \(\mathbb R^3\setminus B_R\)
give \(\overline{\Phi(A_0)}\subset B_R\). The image \(D=\Phi(A_0)\)
is admissible. Smooth one-sided embedded walls and connected full
exteriors are preserved by a global diffeomorphism.

Set \(v_\Phi=u_D\circ\Phi\) on \(B_L\). This composition includes
the material zero extension, so \(v_\Phi\in V_0\).
Changing variables \(y=\Phi(x)\) in the full physical variational
identity gives
\[
 a_\Phi(v_\Phi,w)=f_p(w)\quad(w\in V_0),                   \tag{34}
\]
where
\[
 a_\Phi(v,w)
 =\int_{B_L}\bigl(A\nabla v\cdot\nabla\overline w
                         -k^2jv\overline w\bigr)
       -\langle T_{k,L}\gamma v,\gamma w\rangle.           \tag{35}
\]
Indeed \(\nabla_y u_D(\Phi x)=J^{-T}\nabla_x v_\Phi\).
The transformed test is \(w\circ\Psi\); on the outer collar it equals
\(w\). Thus neither the complete outer DtN operator, the surface
measure, nor \(f_p\) changes. There is no replacement by a load for
a freely chosen or rescaled incident field.

The finite-dimensional matrix inverse and determinant on
\(\|J-I\|_{\rm op}<1/2\) satisfy
\[
 \|A-I\|_\infty+\|j-1\|_\infty\le C t.
\]
For example, \(\|J^{-1}\|\le(1-t)^{-1}\) and
\(\|J^{-1}-I\|\le t/(1-t)\); the determinant polynomial and the
product in (33) give the displayed bound. Therefore
\[
 \|\mathcal A_\Phi-\mathcal A_{\rm id}\|_{V_0\to V_0'}
                  \le C_a t,                            \tag{36}
\]
with \(C_a\) fixed by \(k\) and the chosen norms. Only first
derivatives of \(\Phi\) occur. No coefficient is differentiated.

For \(M_0C_at<1\), the Neumann inverse on this one fixed space gives
\[
 \|\mathcal A_\Phi^{-1}\|
       \le \frac{M_0}{1-M_0C_at}.
\]
Subtracting (32) from (34) gives the exact equation
\(\mathcal A_\Phi(v_\Phi-u_0)
       =(\mathcal A_{\rm id}-\mathcal A_\Phi)u_0\), hence
\[
 \|v_\Phi-u_0\|_{H^1(B_L)}
 \le \frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}.        \tag{37}
\]
The right side is fixed-reference data times a prescribed map norm.
It is independent of any matching hypothesis or competitor.
This proves response continuity on the fixed reference domain, with
the actual physical outer condition retained.


### 6.3 Return to the physical coordinates, including the zero extension

Estimate (37) is not yet the Eulerian norm required in (1).
We provide that step explicitly. The inverse map obeys
\[
 \|\Psi-\mathrm{id}\|_\infty\le t,\qquad
 \|D\Psi-I\|_\infty\le t/(1-t).                            \tag{38}
\]
For the first inequality write \(x=\Phi(y)\), so
\(\Psi(x)-x=y-\Phi(y)\); the second follows from the inverse
matrix bound at \(y=\Psi(x)\).

Composition by \(\Psi\) is uniformly bounded on \(H^1(B_L)\) for
\(t<1/2\). In fact, change of variables and the Sobolev chain rule give
\[
 \begin{split}
 \|f\circ\Psi\|_2^2
    &=\int_{B_L}|f(y)|^2j(y)\,dy
       \le(1+t)^3\|f\|_2^2,\\
 \|\nabla(f\circ\Psi)\|_2^2
    &\le (1-t)^{-2}(1+t)^3\|\nabla f\|_2^2.
 \end{split}
\]
Thus one fixed \(C_{\rm comp}\) bounds the composition norms for all
these maps. The chain rule follows first for smooth functions and
then by approximation and these same estimates.

For each fixed \(f\in H^1(B_L)\), the compositions also converge
strongly to \(f\), uniformly over maps with \(t(\Phi)\to0\).
Here is the needed uniform argument. Take any smooth \(g\) on a
neighborhood of \(\overline{B_L}\). Such functions are dense in
\(H^1(B_L)\). For this fixed \(g\), the mean value theorem applied
to \(g\) and \(\nabla g\), followed by (38) and the chain rule, gives
\[
 \|g\circ\Psi-g\|_{H^1(B_L)}\le C_g t.
\]
The constant uses only this fixed smooth approximant and the ball;
it puts no bound on a second derivative of the map. Consequently
\[
 \|f\circ\Psi-f\|_{H^1(B_L)}
 \le(C_{\rm comp}+1)\|f-g\|_{H^1(B_L)}+C_g t.              \tag{39}
\]
First choose \(g\) so that the first term is small, then choose \(t\)
so that the second is small. This is fixed-vector strong continuity,
not convergence in operator norm of composition to the identity.

Apply (39) to the fixed zero-extended reference \(f=u_0\). Since
\(u_D=v_\Phi\circ\Psi\) on the entire ball, including \(D\),
\[
 \begin{split}
 \|u_D-u_0\|_{H^1(B_L)}
 &\le C_{\rm comp}\|v_\Phi-u_0\|_{H^1(B_L)}
                    +\|u_0\circ\Psi-u_0\|_{H^1(B_L)}\\
 &\le
 C_{\rm comp}\frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}
 +(C_{\rm comp}+1)\|u_0-g\|_{H^1(B_L)}+C_g t.             \tag{40}
 \end{split}
\]
All quantities on the last line are fixed-reference objects or
prescribed map bounds. For every \(\eta_H>0\), choose \(g\) and then
a positive \(t\)-threshold making this bound less than \(\eta_H\).
This proves exactly the field assertion in (4), uniformly over all
smooth maps satisfying that C1 threshold. Smoothness of the zero
extension across the reference wall was never assumed. The proof
does not claim an Eulerian Lipschitz rate from (37).

### 6.4 The material measure and the final thresholds

Let \(D=\Phi(A_0)\). If \(x\in D\setminus A_0\), write
\(x=\Phi(y)\) with \(y\in A_0\); then \(|x-y|\le t\) and the segment
from \(y\) to \(x\) meets \(\partial A_0\). If \(x\in A_0\setminus D\),
then \(y=\Psi(x)\notin A_0\), \(|x-y|\le t\), and the same segment
argument applies. Thus
\[
 D\triangle A_0
 \subset\{x:\operatorname{dist}(x,\partial A_0)\le t\}.    \tag{41}
\]
The fixed compact smooth wall has a tubular neighborhood. In its
normal coordinates the volume Jacobian is bounded on a sufficiently
small fixed tube; integrating over the wall and a normal interval of
length \(2t\) gives constants \(t_0,C_{A_0}>0\) with
\[
 |D\triangle A_0|\le C_{A_0}t\quad(0<t<t_0).              \tag{42}
\]
Only the fixed reference's tubular neighborhood is used.

Given \(\eta_H,\eta_V>0\), choose one \(\delta>0\) smaller than:
the fixed displacement margin ensuring \(\overline D\subset B_R\);
\(1/2\); \(t_0\); a Neumann margin such as
\(1/(2M_0C_a)\); the threshold supplied by (40) for \(\eta_H\);
and \(\eta_V/C_{A_0}\). Increasing \(C_a\) if necessary makes it
positive. Every map with \(t(\Phi)<\delta\) then satisfies (4).
This proves the whole geometric continuity assertion, with no
small-capacity step.

When \(A_0\) is legal CB, a global diffeomorphism preserves material
path connectedness, complete-boundary connectedness and full-exterior
connectedness. Hence every resulting \(D\) is legal CB. Use (4) with
\(\eta_H=\varepsilon_H\) and \(\eta_V=\varepsilon_V\) from Sections
3–4. The resulting fixed \(\delta_*>0\) proves the geometric part of
(2); Section 5 gives (3) for those known walls with a genuinely
nonanalytic point. No analogous condition is imposed on the unknown
wall.

## 7. Sphere input and precise scope of the new consumer

For the optional spherical reference, part 3 of accepted
788781237016f43a proves path connectedness and unboundedness of its
full complex nonzero exterior under exactly that fact's P1/P2
analytic premises. This supplies (W) in the statement here. No sphere
series or critical-zero bridge is repeated, and no C142 conclusion
is used or changed.

The proof of the response criterion uses only the actual response
error and material-measure error as continuity inputs, plus the fixed
enclosing ball. In the C1 consumer, the precise differentiability
requirement is the uniform control of \(D\Phi-I\) in (33)–(36) and
the uniformly bounded change of variables in (38)–(40). Smooth
members are required to remain in the original admissible class,
but their second and higher derivatives have no common bound.
The measure assertion needs only displacement control at the fixed
smooth reference. No curvature estimate on the moving known wall
or on the competitor has been introduced.

This is not a proof that C1-small symmetric differences have small
Newtonian capacity. The closure of a thin displaced-wall layer can
retain a fixed positive-capacity surface patch as its thickness tends
to zero. None of (29)–(42) uses such an implication.

C137's full historical theorem retains its stated C4 map neighborhood,
its two controlled walls, whole reference-kernel test, and strict
source-error budget. Its independent fixed-load exterior response
calculation already has the first-derivative weak-form mechanism
used here. We do not lower the regularity of C137's entire theorem
or claim that routine pullback continuity is new. The present
proposition instead supplies a C1 geometric realization of the
one-known-body response criterion under (W), against every legal
CB competitor, and uses the accepted whole analytic-wall obstruction
to close the smaller-competitor branch for specified nonanalytic
known walls. W and genuine wall nonanalyticity remain explicit
hypotheses; no density, genericity, frequency-uniform, or general-CB
conclusion follows without them.
