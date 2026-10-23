## II. Uniform finite-norm material regularity and the physical conormal

We now prove the additional regularity needed in the actual shape
topology. The rank statement is no longer a hypothesis: Part I contains
its entire argument. The estimates in this part also give a precise
finite-order implementation of the smooth-family differentiation used
in Part I §1.

### II.1. One fixed ambient neighborhood and the unchanged physical load

Fix one legal smooth obstacle \(D\), put \(\Gamma=\partial D\), and
write \(\nu\) for its material-outward normal. Choose an outer ball
\(B_R\) containing \(\overline D\) and a compact set \(K\Subset B_R\)
containing a neighborhood of \(\overline D\) and a tubular neighborhood
of the complete wall. Enlarge \(R\)
if a specified finite family has a larger compact support. Throughout
this part all displacements vanish outside \(K\), so an entire
neighborhood of the outer sphere \(S_R\) is fixed.

This fixed-support formulation also covers arbitrary smooth ambient
maps close to identity on a fixed neighborhood of \(\overline D\).
Multiply their displacement by a fixed smooth cutoff equal to one
on that neighborhood and supported in \(K\). The resulting small
map agrees on \(D\) and \(\Gamma\), has the same image obstacle and
the same scalar wall pullback, and its \(C^6\) norm is bounded by
a fixed multiple of the original local \(C^6\) norm. Thus behavior
of an arbitrary ambient map far from the obstacle is irrelevant.

Let \(E^6_K\) be the real Banach space of \(C^6\) vector fields on
\(\mathbb R^3\) supported in \(K\), with the supremum norms of their
derivatives through order six. For \(b\) in a sufficiently small open
ball \(\mathcal B\subset E^6_K\), set
\[
 \Phi_b(x)=x+b(x),\quad F_b=I+Db,\quad
 J_b=\det F_b,\quad A_b=J_bF_b^{-1}F_b^{-T}.
 \tag{R1}
\]
Shrink the ball so \(\|Db\|_\infty<1/2\). For each prescribed \(x'\),
the equation \(x=x'-b(x)\) has a unique solution by the contraction
principle. Thus \(\Phi_b\) is globally bijective; its derivative is
invertible, its inverse is \(C^6\), and \(J_b>0\). The paths
\(I+s b\), \(0\le s\le1\), have the same properties. For smooth \(b\)
they are smooth ambient isotopies. They map the entire material,
boundary, and exterior to their entire images, preserving every legal
CB condition and the ambient-isotopy class.

Put \(X=B_R\setminus\overline D\) and
\(\mathcal V=\{u\in H^1(X;\mathbb C):u|_\Gamma=0\}\). The full
outer-sphere outgoing operator \(T_R\), all of its modes, and the
invertibility of the reference form are proved in Part I §0. On this
same fixed space define
\[
 \begin{split}
 \mathfrak b_b(u,v)
 &=\int_X\big(A_b\nabla u\cdot\nabla\overline v
                    -k^2J_bu\overline v\big)
       -\langle T_R\gamma_Ru,\gamma_Rv\rangle,\\
 \ell_p(v)
 &=\langle \partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle .
 \end{split}
 \tag{R2}
\]
Here the duality on the outer sphere is linear in its first displayed
argument and conjugate linear in the test trace; the volume form uses
the same convention. Let \(\mathcal B_b:\mathcal V\to\mathcal V^*\)
be the operator of this form.

The load \(\ell_p\) is exactly fixed. In particular no incident
derivative is introduced when \(b\) changes. The pulled-back total
field has zero inner trace, whereas its difference from the physical
plane satisfies the outgoing outer relation. It is therefore the
solution
\[
 u_b=\mathcal B_b^{-1}\ell_p .
 \tag{R3}
\]
For smooth \(b\), change of variables in the full physical problem,
followed by its outgoing uniqueness, identifies this function with
\(U_{\Phi_b(D)}[p]\circ\Phi_b\). For general \(b\in\mathcal B\), (R3)
defines the Banach-space extension used to establish differentiability.
No theorem about merely \(C^6\) competitors is needed.

Because the coefficients in (R1) are obtained by finite matrix
products, determinants, and inverses away from zero determinant,
they depend smoothly on \(b\) in the appropriate finite \(C^j\)
norms. In particular, after a further shrink, with one constant \(C\),
\[
 \begin{gathered}
 A_b\xi\cdot\xi\ge\lambda|\xi|^2,\qquad
 \|A_b\|_{W^{3,\infty}(X)}+\|J_b\|_{W^{3,\infty}(X)}\le M,
                                                        \tag{R4}\\
 \|A_b-A_c\|_{W^{3,\infty}}+\|J_b-J_c\|_{W^{3,\infty}}
                  \le C\|b-c\|_{C^6},                  \tag{R5}\\
 \|A'_b[\eta]\|_{W^{3,\infty}}+\|J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6},                 \tag{R6}\\
 \|A_{b+\eta}-A_b-A'_b[\eta]\|_{W^{3,\infty}}
  +\|J_{b+\eta}-J_b-J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6}^2.               \tag{R7}
 \end{gathered}
\]
The derivative maps in (R6) are locally Lipschitz in \(b\), in
operator norm \(E^6_K\to W^{3,\infty}\). All these estimates follow
by differentiating the matrix expressions through three spatial
orders and twice in the displacement. Only finitely many products
occur; the inverses of \(F_b\) are uniformly bounded. No derivative
of a displacement above order six is involved. The integer six is a
conservative choice and is not asserted optimal.

The same calculation at order zero gives
\[
 \|\mathcal B_b-\mathcal B_c\|_{\mathcal L(\mathcal V,\mathcal V^*)}
                 \le C\|b-c\|_{C^1}.
 \tag{R8}
\]
Since \(\mathcal B_0^{-1}\) exists, a Neumann series proves uniform
invertibility on \(\mathcal B\). It follows directly from the inverse
identity and (R3) that \(b\mapsto u_b\) is continuously Fréchet
differentiable in \(H^1(X)\), and, writing
\(z_b[\eta]=du_b[\eta]\),
\[
 \mathcal B_b z_b[\eta]=-\mathcal B'_b[\eta]u_b .
 \tag{R9}
\]
On the chosen ball its \(H^1\) norms satisfy
\[
 \begin{aligned}
 \|u_b\|_{H^1(X)}&\le C,\\
 \|u_b-u_c\|_{H^1(X)}&\le C\|b-c\|_{C^6},\\
 \|z_b[\eta]\|_{H^1(X)}&\le C\|\eta\|_{C^6},\\
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^1(X)}
                  &\le C\|\eta\|_{C^6}^2,\\
 \|z_b[\eta]-z_c[\eta]\|_{H^1(X)}
                  &\le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \end{aligned}
 \tag{R10}
\]
For example the fourth line is obtained by substituting the inverse
resolvent identity twice and using the quadratic coefficient remainder.
The last line follows by subtracting (R9) at \(b,c\) and applying the
uniform inverse. These are estimates for arbitrary elements of the
displacement ball, not just for one smooth curve.

### II.2. Uniform collar estimate with the coefficient norms specified

Take fixed complete wall collars
\[
 W_0\Subset_\Gamma W_1\Subset_\Gamma W_2
                      \Subset_\Gamma W_3\Subset_\Gamma X\cup\Gamma .
 \tag{R11}
\]
The notation means nested collars on the fluid side, all containing
the complete \(\Gamma\) in their boundary, with positive separation
between their artificial outer boundaries. Their closures are compact
in \(X\cup\Gamma\), away from \(S_R\). They admit one finite collection
of fixed smooth flattened boundary charts. Define the interior
differential operator
\[
 L_b w=\operatorname{div}(A_b\nabla w)+k^2J_bw .
 \tag{R12}
\]
A uniform local Dirichlet estimate, at each of the nested pairs, is
\[
 \|w\|_{H^4(W_i)}
 \le C\big(\|L_bw\|_{H^2(W_{i+1})}
                         +\|w\|_{H^1(X)}\big),
 \quad 0\le i\le2,
 \quad w|_\Gamma=0 .
 \tag{R13}
\]
It applies initially to \(H^1\) weak solutions with the displayed
local forcing; it asserts the stated higher regularity as well as
the bound. The constant depends on the fixed charts and collar
separations, \(k\), the lower ellipticity bound \(\lambda\), and the
finite bounds in (R4). It is uniform for every \(b\in\mathcal B\).

Here are the regularity details behind (R13). Flatten a boundary
chart to a half ball. The transformed leading coefficient is real
symmetric, uniformly positive, and bounded in \(W^{3,\infty}\);
the change of coordinates is fixed and smooth. With a smaller
cutoff, tangential difference quotients of the weak equation may
be tested against their negative opposite difference quotients.
These tests have zero trace on the flat face. The leading form
controls their full first gradients by ellipticity. A coefficient
commutator has the form
\[
  (\delta_\tau a^{ij})\,\partial_j w
\]
or its iterated product-rule version. Each is bounded by the
specified \(L^\infty\) coefficient derivatives times already
controlled Sobolev derivatives of \(w\). Cutoff terms are supported
in the larger chart and contribute its \(H^1\) or lower-order norm.
The Cauchy inequality absorbs the fraction of the leading gradient
norm that comes from the commutators and forcing.

At the first step this gives all second derivatives with a
tangential index. The strong equation then reads
\[
 a^{33}\partial_{33}w
 =f-\sum_{(i,j)\ne(3,3)}a^{ij}\partial_{ij}w
       -\sum_{i,j}(\partial_i a^{ij})\partial_jw-cw ,
 \tag{R14}
\]
where \(f\) is the flattened forcing and \(c\) the bounded
zeroth-order coefficient. Since \(a^{33}\ge\lambda'>0\), it gives
the missing second normal derivative in \(L^2\). For the next
step, differentiate once tangentially, keeping the differentiated
zero Dirichlet trace. The commutator forcing is in \(L^2\):
its divergence expansion contains derivatives of \(a\) through
order two and of \(w\) through order two. Apply the preceding
second-derivative estimate. Differentiate (R14) in the normal
direction to recover the remaining third normal derivative.
The terms with two normal indices and at least one tangential
index have already been controlled.

At the final step, differentiate once tangentially again and use
the third-derivative estimate. Equivalently apply the induction to
each first tangential derivative with forcing in \(H^1\).
Expanding all commutators requires at most three derivatives of
\(a\), two of \(c\), and the already obtained three derivatives of
\(w\). This controls fourth derivatives with a tangential index.
Differentiating (R14) twice normally recovers the pure fourth
normal derivative; its other fourth derivatives have a tangential
index. The forcing now needs two derivatives. Repeated slightly
smaller cutoffs eliminate the lower-order local norms in favor
of the original \(H^1\) norm and the \(H^2\) forcing norm.
Interior charts use the same quotient estimates without a
boundary face. A finite covering yields (R13).

These estimates for complex \(w\) hold for its real and imaginary
parts; the coefficients are real. The zeroth-order term does not
need a favorable sign, since it enters the induction at lower
order and the initial \(H^1\) norm is retained. Difference
quotients justify the derivatives first for weak solutions;
passing to their limits gives the claimed weak derivatives and
the same bound. Thus no smoothness or geometry-independent
resolvent has been assumed in (R13).

For a coefficient pair \(a,n\), the ordinary Leibniz rule also gives
\[
 \|\operatorname{div}(a\nabla w)+k^2 n w\|_{H^2(W)}
 \le C\big(\|a\|_{W^{3,\infty}(W)}
             +\|n\|_{W^{2,\infty}(W)}\big)\|w\|_{H^4(W)} .
 \tag{R15}
\]
Indeed an \(H^2\) derivative of the divergence differentiates the
product at most three times, using at most four derivatives of \(w\).
This is the estimate for each of the difference sources below.

This local argument is the fixed-chart shift mechanism used in
Part I §0 and historical C054 Appendix F. It is also consistent
with the primary nonlimiting material-field result of P.
Escapil-Inchauspé and C. Jerez-Hanckes, *Shape differentiability of
Helmholtz scattering problems via explicit shape calculus*,
arXiv:2011.10344v1 (2020), Theorem 3, first line of (7),
with §5.1 and §6.1. Its precise specialization is: for the
sound-soft branch \(\beta=0\), a \(C^{3,1}\) wall, incident traces
of regularity index \(q_{\rm src}=3\), and displacements in a small
\(W^{4,\infty}\) neighborhood, the pulled-back material solution
depends continuously Fréchet differentiably into local \(H^4\);
its derivative is bounded by the displacement norm. The indices
are \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\), where the last
symbol is a regularity index and is not the physical wavenumber.
The paper's \(D^c\) is our complete exterior; its \(U\) is the
total field and only \(U-U_{\rm inc}\) is outgoing. Its \(H^s\)
notation includes exterior local or weighted spaces. We use only
the fixed bounded collar interpretation. Our wall and fixed
entire plane satisfy the indicated assumptions. We have proved
the required finite-norm statement by (R2)–(R15) and the
remainders below, rather than depending on that paper's separate
Cauchy-data notation or an unproved passage from directional to
Fréchet differentiability.

### II.3. H4 differences, Fréchet remainder, and derivative continuity

The equation \(L_bu_b=0\), (R10), and (R13) on \(W_2\subset W_3\)
give
\[
 \sup_{b\in\mathcal B}\|u_b\|_{H^4(W_2)}<\infty .
 \tag{R16}
\]
For \(w=u_b-u_c\), the exact local equation is
\[
 L_bw=-(L_b-L_c)u_c,\qquad w|_\Gamma=0 .
 \tag{R17}
\]
Combining (R5), (R10), (R13), (R15), and (R16), now on
\(W_1\subset W_2\), gives
\[
 \|u_b-u_c\|_{H^4(W_1)}\le C\|b-c\|_{C^6}.
 \tag{R18}
\]
There is no unknown high-order norm on the right: (R16) supplies
the norm of \(u_c\) in the larger collar uniformly.

The \(H^1\) derivative in (R9) has homogeneous inner trace and obeys
\[
 L_bz_b[\eta]=-L'_b[\eta]u_b,\qquad
 L'_b[\eta]w
  =\operatorname{div}(A'_b[\eta]\nabla w)+k^2J'_b[\eta]w .
 \tag{R19}
\]
The same estimate proves
\[
 \|z_b[\eta]\|_{H^4(W_1)}\le C\|\eta\|_{C^6}.
 \tag{R20}
\]
To verify a genuine Fréchet expansion in the strong space, put
\[
 r=u_{b+\eta}-u_b-z_b[\eta],\quad
 \Delta L=L_{b+\eta}-L_b,\quad
 R_L=\Delta L-L'_b[\eta].
\]
The exact remainder equation, including both coefficient and
solution remainders, is
\[
 L_br=-\Delta L\,(u_{b+\eta}-u_b)-R_Lu_b,\qquad
 r|_\Gamma=0 .
 \tag{R21}
\]
The first source is \(O(\|\eta\|_{C^6}^2)\) in \(H^2(W_1)\)
by (R5), (R15), and (R18). The second has this same bound by
(R7), (R15), and (R16). Its global \(H^1\) norm is already
quadratic by (R10). Applying (R13) on \(W_0\subset W_1\) yields
\[
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^4(W_0)}
                         \le C\|\eta\|_{C^6}^2 .
 \tag{R22}
\]

For completeness, the derivative is continuous in the required
operator norm as well. Subtracting (R19) at \(b,c\), with the
same direction \(\eta\), gives
\[
 \begin{split}
 L_b\big(z_b[\eta]-z_c[\eta]\big)
 ={}&-(L_b-L_c)z_c[\eta]\\
    &-(L'_b[\eta]-L'_c[\eta])u_c
      -L'_b[\eta](u_b-u_c).
 \end{split}
 \tag{R23}
\]
Use (R20) for the first source, the Lipschitz derivative bound
following (R7) for the second, and (R18) for the third. Each is
bounded in \(H^2(W_1)\) by
\(C\|b-c\|_{C^6}\|\eta\|_{C^6}\). Together with the last line of
(R10), (R13) gives
\[
 \|z_b[\eta]-z_c[\eta]\|_{H^4(W_0)}
              \le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \tag{R24}
\]
Equations (R18), (R20), (R22), and (R24) prove that
\[
 \mathcal B\longrightarrow H^4(W_0),\qquad b\longmapsto u_b,
 \quad\text{is continuously Fréchet differentiable}.
 \tag{R25}
\]
The \(H^4\) assertion here is not obtained by differentiating a
norm whose finiteness was assumed: (R16) and (R20) establish that
finiteness from the weak inverse first. Only one fixed complete
wall is covered; there is no compactness assumption on a class of
obstacles.

If higher smooth seminorms along a specified smooth family are
needed for Part I §1, the identical argument uses the Dirichlet
\(H^s\) estimate with forcing in \(H^{s-2}\), coefficient bounds
through \(s-1\), and a sufficiently high finite displacement norm.
For each fixed integer \(s\), a smooth finite family has those
uniform bounds locally. Repeating (R17)–(R24) at that fixed \(s\)
gives the corresponding differentiability. No single estimate
uniform in \(s\) is required or asserted.

### II.4. Correct physical normal factor and joint parameter regularity

The material-outward unit normal of \(\Phi_b(D)\) satisfies
\[
 \nu_{\Phi_b(D)}(\Phi_b(y))
       =\frac{F_b(y)^{-T}\nu(y)}{a_b(y)},\qquad
 a_b(y)=|F_b(y)^{-T}\nu(y)|>0 .
 \tag{R26}
\]
Since \(u_b|_\Gamma=0\), its tangential gradient on the reference
wall is zero, so \(\nabla u_b=(\partial_\nu u_b)\nu\) there.
The gradient transform and (R26) therefore give the exact identity
\[
 \begin{split}
 q_{\Phi_b(D)}(\Phi_b(y))
 &=\frac{F_b^{-T}\nu\cdot F_b^{-T}\nabla u_b}{a_b}\\
 &=a_b\,\partial_\nu u_b .
 \end{split}
 \tag{R27}
\]
This is a scalar material pullback. There is no surface-area
Jacobian or normalization by a phase.

On the fixed smooth wall, the trace theorem and the
two-dimensional Sobolev embedding give
\[
 H^4(W_0)\ \xrightarrow{\ \partial_\nu|_\Gamma\ }\ 
 H^{5/2}(\Gamma)
 \ \hookrightarrow\ C^{1,\alpha}(\Gamma),
               \qquad 0<\alpha<\tfrac12 .
 \tag{R28}
\]
One may obtain the first map by flattening to a half space:
the \(H^3\) trace of a first derivative is \(H^{5/2}\); a
partition of unity gives the global trace. In two tangential
dimensions the Fourier Sobolev inequality gives
\(H^{5/2}\hookrightarrow C^{1,\alpha}\) for every
\(\alpha<5/2-1-2/2=1/2\). The smooth fixed normal is a
bounded multiplier.

The map \(b\mapsto a_b\) is continuously Fréchet differentiable
into \(C^5(\Gamma)\), by (R26), the \(C^6\) matrix bounds, and
the lower bound on \(a_b\). Multiplication by \(C^5\) functions
is bounded on \(H^{5/2}(\Gamma)\): in local charts the integer
derivatives through order two use Leibniz, and the remaining
half derivative is controlled by the difference-quotient
seminorm and the bounded third derivatives of the multiplier.
This also gives continuous dependence of that multiplier
operator on its \(C^5\) argument.

Consequently (R25)–(R28) prove
\[
 \mathcal Q_D:\mathcal B\longrightarrow C^1(\Gamma;\mathbb R^2),
 \qquad
 \mathcal Q_D(b)=q_{\Phi_b(D)}\circ\Phi_b,
 \quad\text{is }C^1 .
 \tag{R29}
\]
For nonsmooth elements of \(\mathcal B\), the right side means
the extension \(a_b\partial_\nu u_b\); it agrees with the actual
physical quantity on every smooth displacement. This proves
continuity for arbitrary smooth ambient maps small in \(C^6\),
which is the needed topology assertion.

In particular, for any finite smooth fields \(V_1,\ldots,V_N\)
supported in \(K\), take \(b_t=\sum_jt_jV_j\) with \(t\) in a
small open ball in \(\mathbb R^N\). Then
\[
 Q(t,y)=\mathcal Q_D(b_t)(y)
 \tag{R30}
\]
is jointly \(C^1\) in \(t,y\). In local wall coordinates its
parameter derivatives are evaluation of the \(C^1\)-valued
derivatives in (R29); its spatial derivatives are the
continuous first derivatives of \(\mathcal Q_D(b_t)\).
Their joint continuity follows from the \(C^1\) norm, on the
compact reference wall. This is stronger than the existence
of separate directional derivatives.

### II.5. The usual smooth shape charts are covered

For a smooth real normal graph \(f\) on \(\Gamma\), use one fixed
two-sided tubular neighborhood and set
\[
 b_f(y+r\nu(y))=\chi(r)f(y)\nu(y),
 \tag{R31}
\]
where \(\chi\) is smooth, equals one near zero, and vanishes
strictly before the collar edges. Extend it by zero. This is a
bounded linear map \(C^6(\Gamma)\to E^6_K\), with bound depending
only on the reference collar. For sufficiently small \(C^6\)
norm it realizes the prescribed boundary graph by an ambient
isotopy. Thus (R29) applies to a full shape neighborhood in the
normal-graph chart, not just to finitely many directions.

These charts describe the topology specified in S.md. To see
the role of reparameterization, compose a sufficiently close
embedding with the nearest-point projection onto \(\Gamma\).
This is a \(C^6\)-close diffeomorphism of \(\Gamma\); after its
inverse reparameterization the embedding is exactly a normal
graph. The projection, composition, and inverse are continuous
in \(C^6\) near the fixed identity (the inverse derivative
formulas and compactness control every derivative through six).
The analogous assertion holds at any finite order and hence in
the smooth topology. Tangential reparameterization changes
the differential of a scalar map by composition with an
invertible tangent map, so it does not change transversality.
This proves that the continuity above descends to the actual
shape space.


