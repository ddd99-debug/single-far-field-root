# A pure-plane test on two crossing sound-soft walls

Fix \(k>0\). Let \(A,B\) be distinct original smooth sound-soft materials with connected interiors, complete boundaries and own exteriors \(G_A,G_B\). Write \(E\) for the unbounded component of \(G_A\cap G_B\). Consider the nonnested case with \(A\cap B\ne\varnothing\) in which the intersections of the two walls on \(\partial E\) consist of finitely many transverse smooth circles. The historical exposed-contact theorem puts every possible nonnested equal-data pair in this class. The hidden wall intersections and all bounded components of \(G_A\cap G_B\) are unrestricted.

For each such fixed pair we construct three finite Hermitian matrices \(C_1,C_2,C_3\) from bounded Dirichlet eigenspaces and integrals of explicit single layers. For every prescribed unit direction \(d\), equality of the complete complex far fields for \(p_d(x)=e^{ikd\cdot x}\) is equivalent to
\[
                         \lambda_{\max}\left(\sum_{\ell=1}^3d_\ell C_\ell\right)=1.        \tag{1}
\]
An eigenvector at equality gives the two full true-wall densities and both physical total fields, including their separate values in each hidden fluid chamber. The zero-dimensional case has no matching directions. This gives an exact exclusion or construction for each supplied geometry once its interior integrals are known.

A separate consequence for **every** bounded smooth sound-soft body is that its complete scattering response is injective on finite complex angular measures supported on two parallel plane sections of \(S^2\). In particular any four distinct real plane directions have linearly independent scattered far fields on a fixed body. The second result needs neither a comparison body nor an algebraic boundary.

## The two complete wall layers

Put \(O=\mathbb R^3\setminus\bar E\), \(Q_j=O\cap G_j\), \(\Gamma_j=\partial j\), and \(\Sigma_j=\partial E\cap\Gamma_j\cap G_l\), with \(\{j,l\}=\{A,B\}\). Use \(n\) for the normal out of \(O\) on its open faces and \(\nu_j\) for the normal from material \(j\) to its own fluid. On \(\Sigma_j\) these normals agree. Set \(S_M f=\Phi^+*(f\,dS_M)\), with \(\Phi^+(x)=e^{ik|x|}/(4\pi|x|)\).

The bounded \(O\) is a connected Lipschitz domain. At each exposed crossing the smooth local material coordinates give two transverse coordinate half-spaces. The common-fluid quadrant is in \(E\), the other three quadrants with their internal interfaces give the connected local side \(O\), and \(Q_j\) occupies one exclusive quadrant. At a point of \(\Sigma_j\) there is just the smooth face. Every component of \(O\) meets \(A\cup B\). Otherwise it contains no true wall point either, as every wall point in the open component adjoins open material. Its boundary is in \(\partial E\), where each local connected \(O\)-side contains material. This contradicts the putative component. The connected overlapping materials \(A,B\) then give connectedness of \(O\).

Away from \(\partial E\) the boundary of \(Q_j\) is simply \(\Gamma_j\cap O\), including any hidden intersections with the other wall. Its remaining open faces are \(\Sigma_l\); the exposed edge is surface-null. Each nonempty component of \(Q_j\) touches a relatively open patch of \(\Sigma_l\), since its relative boundary in the connected \(G_j\) is nonempty and lies in \(\partial E\cap G_j\). There are finitely many such components. Cutting the compact other wall along the finitely many exposed circles gives finitely many surface components, and the condition of belonging to \(\partial E\cap G_j\) is open and closed on each of them. Each exposed open face adjoins just one component on its \(Q_j\) side. These face and edge charts make all nonempty chambers Lipschitz.

Let \(\mathcal E_j=\ker(-\Delta_{Q_j,\mathrm{Dir}}-k^2)\) over \(\mathbb C\), the direct sum over its components, and set \(\mathcal E=\mathcal E_A\oplus\mathcal E_B\). An empty summand is zero. No scattering solution enters these bounded eigenspaces. For \(e=(e_A,e_B)\in\mathcal E\), define
\[
 \begin{split}
 r_e|_{\Sigma_j}&=\partial_n e_l,\\
 q_{j,e}|_{\Sigma_j}&=r_e,\qquad
 q_{j,e}|_{\Gamma_j\cap O}=\partial_{\nu_j}e_j .
 \end{split}                                                                    \tag{2}
\]
In the first line \(e_l\) is taken on the \(Q_l\) side. In the second line \(\partial_{\nu_j}e_j\) is the negative of the chamber-outward derivative. These densities belong to \(L^2\). Indeed a Dirichlet eigenfunction has zero boundary trace and its Laplacian is in \(L^2\), so the Rellich–Nečas trace theorem gives an \(L^2\) full normal derivative on each bounded Lipschitz chamber. Restriction to the individual faces is consequently legitimate even at the edges. [Nečas, *On the solution of elliptic differential equations*, Rellich inequality](https://dml.cz/bitstream/handle/10338.dmlcz/702176/Equadiff_01-1963-1_10.pdf), [Chandler-Wilde, Graham, Langdon and Spence, Theorem A.5](https://www.personal.rdg.ac.uk/~sms03snc/chandlerwilde120405X.pdf).

Extend \(e_j\) by zero from \(Q_j\) to \(\tilde e_j\in H^1(\mathbb R^3)\). Green's formula gives the exact distributional identity
\[
  (\Delta+k^2)\tilde e_j=q_{j,e}\,dS_{\Gamma_j}-r_e\,dS_{\partial O}.
\]
The \(\Sigma_j\) contributions on the right cancel, and the remaining \(\Sigma_l\) contribution has the negative chamber-outward derivative. The fundamental solution therefore gives
\[
             S_{\Gamma_j}q_{j,e}=S_{\partial O}r_e-\tilde e_j
                     \qquad\text{on }\mathbb R^3 .                              \tag{3}
\]
The identity follows directly by convolution against the compact distribution. The layer potentials are locally \(H^1\) and their two Dirichlet traces agree. For instance the surface sources lie locally in \(H^{-1}\) by the Lipschitz trace inequality, and local elliptic regularity applies to their distributional potentials. They are smooth in the open complement of their supports and outgoing outside a ball.

Define \(T e=(S_{\partial O}r_e)|_O\) and \(W=T\mathcal E\). This map is injective. If \(T e=0\), the envelope layer has zero interior trace. Its outgoing restriction to connected \(E\) is zero by exterior Dirichlet uniqueness. It vanishes globally, and (3) makes \(S_{\Gamma_j}q_{j,e}=-\tilde e_j\). This vanishes inside \(j\), so its outgoing restriction to the connected \(G_j\) is zero as well. Both \(e_j\) vanish.

For any entire Helmholtz incident wave \(I\) for which the exterior Dirichlet problem is defined with an outgoing correction, the full matching criterion is
\[
        F_A[I]=F_B[I]\quad\Longleftrightarrow\quad I|_O\in W .                 \tag{4}
\]
For necessity the two physical totals agree on \(E\) by Rellich and continuation. Their respective restrictions \(e_j=U_j|_{Q_j}\) have zero trace on their own wall faces and on \(\Sigma_l\) by the common exterior field, so lie in \(\mathcal E_j\). Continuation of \(U_l\) through \(\Sigma_j\) shows that (2) gives the true exterior conormal there. Elsewhere on \(\Gamma_j\) the own restriction supplies the conormal. The usual whole-wall identity \(S_{\Gamma_j}q_{j,e}=I-\widetilde U_j\) follows by extending \(U_j\) by zero inside \(j\), applying the distributional equation, and using entire outgoing uniqueness on the difference. On the nonempty open \(j\), (3) gives \(T e=I\). Unique continuation on connected \(O\) completes this direction.

Conversely, if \(T e=I|_O\), the field \(I-S_{\Gamma_j}q_{j,e}\) vanishes in the open \(j\) by (3). Its exterior trace is therefore zero on the full true wall. In \(G_j\) it has the prescribed incident wave and an outgoing correction, so it is the physical total. By (3) both corrections equal \(-S_{\partial O}r_e\) on \(E\). The hidden common fluid lies in \(Q_A\cap Q_B\), where the resulting physical fields are \(e_A,e_B\), respectively. Formula (3) determines their actual discrepancy on each such component. Equivalently,
\[
 U_A-U_B=e_A-e_B\qquad\text{there}.
\]
In particular (4) does not introduce an identification of these two branches.

## Testing an original plane with three Hermitian matrices

Choose any ball \(P\Subset O\). In \(W\) use the inner product with squared norm
\[
              \|g\|_*^2=\int_P\big(|\nabla g|^2+k^2|g|^2\big)\,dx .
\]
Analytic continuation makes it a norm. In a \(*\)-orthonormal basis \(g_1,\ldots,g_m\), put
\[
 (C_\ell)_{ab}=\frac{k}{i}\int_P
        \big(\bar g_a\,\partial_\ell g_b-(\partial_\ell\bar g_a)g_b\big)\,dx .
\]
These matrices use only the single layers from (2). For \(g=\sum_b c_b g_b\) and \(|d|=1\),
\[
  c^*\left(\mathbf1-\sum_\ell d_\ell C_\ell\right)c
                =\int_P|\nabla g-ikd\,g|^2\,dx.                                \tag{5}
\]
Thus a null vector yields \(g=a p_d\) in \(P\). The scalar \(a\) is nonzero for a nonzero vector and rescaling by \(a\) restores the prescribed coefficient one. Unique continuation and (4) prove (1) and its converse. At a matching direction the nullity is exactly one, by the same identity and injectivity of \(T\).

The compact convex hull of \(\{(c^*C_1c,c^*C_2c,c^*C_3c):c^*c=1\}\) lies in the closed unit ball by (5), applied in every unit direction. Its contacts with the unit sphere are precisely the matching directions. In fact at a contact a maximizing eigenvector attains the supporting value one, and the unit ball's supporting plane touches only at that point. This pencil tests arbitrary nonsymmetric geometries with possibly many hidden fluid components. Each entry still involves the exact bounded spectral subspaces and integrals on \(P\).

## A restriction from time reversal

Starting with \(W_0=W\), form the descending sequence
\[
 W_{s+1}=\{g\in W_s:\partial_1g,\partial_2g,\partial_3g\in W_s\}
 \quad\text{on }P .
\]
The sequence stabilizes after at most \(m\) strict decreases, giving the largest differentiation-invariant subspace \(V\subset W\). Each step uses finite Gram matrices of the listed functions and their derivatives on \(P\). On \(V\) the three derivatives are commuting matrices. Solving this finite constant first-order system from an interior point gives an entire extension with finite-dimensional span of all its real translates. Every matched \(p_d\) belongs to \(V\), since its line is differentiation-invariant.

Complex conjugation of \(e\) defines an antilinear involution \(J\) on \(W\) by injectivity of \(T\). If \(g=T e\) is a finite linear combination of matched planes, then on \(O\)
\[
              Jg=\bar g+h,\qquad
        h=(S^+_{\partial O}-S^-_{\partial O})\bar r_e .                        \tag{6}
\]
Here \(S^-\) uses the incoming free fundamental solution. The difference kernel is entire and real-analytically regular at the diagonal. Its value is \(i\sin(k|x|)/(2\pi|x|)\) on real space, so \(h\in C_0(\mathbb R^3)\). The plane-wave integral for this kernel shows \(h=0\) exactly when the Fourier transform of \(\bar r_e\,dS\) vanishes on the wavenumber sphere, equivalently when the far field \(F[g]\) of the matched outgoing correction vanishes. Indeed the density in this entire Herglotz wave is a nonzero constant times that Fourier restriction, and the Fourier transform is injective on distributions supported on the sphere.

If \(Jg\in V\), then \(h\) is a difference of two entire functions with finite-dimensional translation spans. A nonzero \(h\in C_0(\mathbb R^3)\) has infinite-dimensional translation span. Otherwise its translates, uniformly bounded in supremum norm, would be relatively compact in their finite-dimensional space, whereas translates escaping to infinity converge locally to zero with unchanging positive supremum norm. Hence
\[
    [Jg]=0\text{ in }W/V \quad\Longrightarrow\quad F[g]=0 .
\]
For the space \(M\) spanned by all matching real planes this yields
\[
       \dim\operatorname{span}\{F[p_d]:p_d\in M\}\ \le\ \dim W-\dim V.        \tag{7}
\]
The matching directions are finite since distinct plane exponentials are linearly independent on a ball and \(M\subset V\). For a single matching plane the physical far field is nonzero by Rellich and its nowhere-zero incident trace. Thus \(V\) must contain its plane and \(W/V\) must contain the nonzero class of its time-reversed partner.

In fact any nonzero \(W\) has \(V\ne W\). Otherwise both \(T e\) and \(T\bar e\) have finite-dimensional translation spans for every \(e\). Formula (6), which still holds on \(O\) with the entire extension of \(g\), then forces every \(h\) to vanish. The corresponding outgoing envelope layer has zero far field and vanishes in \(E\). Every member of \(W\) therefore has zero trace on \(\partial O\). If \(V=W\), all its first derivatives belong to \(W\) and also have zero trace. Their entire extensions imply zero Cauchy data on an open smooth envelope face and hence \(W=0\), a contradiction. Testing \(V=0\) rules out all original plane directions. When \(V\ne0\) its commuting derivative matrices give another exact direction test. Their joint eigenvalue \(ikd\) occurs precisely if \(p_d\) is in \(W\), by the three first-order equations in (5).

## Two longitudinal frequencies on any smooth closed wall

Let \(n\) be any unit vector, take real \(\alpha\ne\beta\), and write \(x=y+tn\), \(y\in n^\perp\). Suppose a nonzero entire Helmholtz incident has the form
\[
              I(y+tn)=a(y)e^{i\alpha t}+b(y)e^{i\beta t}                       \tag{8}
\]
with analytic coefficients. A finite angular measure supported where \(k\,n\cdot\omega\in\{\alpha,\beta\}\) has this form, and nonzero measures give nonzero waves by Fourier injectivity. The same proof treats an absent coefficient. Then \(I\) cannot vanish on the complete boundary of any original smooth bounded body \(D\).

Indeed, choose a unit \(m\perp n\), and let \(h_D(m)=\max_{\bar D}m\cdot x\). The open planar projection of \(D\) contains a sequence \(y_s\) with \(m\cdot y_s\to h_D(m)\), chosen to be regular values of the projection \(\partial D\to n^\perp\) and with \((a(y_s),b(y_s))\ne(0,0)\). Sard's theorem gives the first choice, and the common zero set of the analytic coefficients has empty interior, so the permitted regular values are dense there. Each such line meets \(D\) in a nonempty union of bounded intervals. Choose one. Its bottom and top endpoints extend to smooth graph heights \(t_-(y),t_+(y)\) on a small planar ball, by transversality and compactness of the wall. The coefficients stay jointly nonzero after shrinking. Under the putative zero boundary condition a single nonzero exponential coefficient could have no endpoint zero, so both coefficients are nonzero. Evaluating (8) at both roots gives
\[
              t_+(y)-t_-(y)\in \frac{2\pi}{|\alpha-\beta|}\mathbb N .
\]
The difference is locally constant. The endpoint gradients therefore coincide, and the outward unit normals of the top and bottom graphs are opposite. Pass to a subsequence of both endpoints. Their limits on the compact smooth wall maximize \(m\cdot x\), since the endpoints project to the same \(y_s\). At every such maximum the material-outward unit normal is \(m\). Continuity of both normal limits contradicts their opposition. This also covers projections with multiple chords, vertical boundary segments and critical values elsewhere.

If the scattered response of \(D\) under (8) vanishes, its outgoing part vanishes throughout \(G_D\) by Rellich, contradicting the wall conclusion. This proves the asserted injectivity on the two sections. Four distinct directions always admit such a height pair. Pair the directions into two pairs and take a unit \(n\) perpendicular to both pair differences. A single common height is included, and fewer than four directions are covered by adding distinct directions or choosing \(n\) directly. Consequently for any family of matching directions supported on two parallel sections, of cardinality \(s\), the complete matched columns are independent and
\[
                       s\le \min(\dim V,\,\dim W-\dim V).
\]
The distinctness for one prescribed direction still requires strict inequality in (1) for that direction on every distinct geometry.

## Relation to the earlier arguments

The exposed geometry is supplied by Pharos fact e069ec44db95bf21. The bounded chambers and hard fills are treated in all-chambers-relative-phase-multiplicity.md, and angular-rank.md gives the single-layer/time-reversal argument for a strictly nested pair. Here (3) assembles both full true walls by the opposite visible conormals, yielding sufficiency even with disagreed hidden fields. The three current matrices distinguish the prescribed pure plane from entire mixed inputs. The two-frequency obstruction uses only smooth global support normals, and applies independently of previously established restrictions for algebraic wall patches. This reduction gives no universal strict gap for the pencil and no pair attaining a contact.

