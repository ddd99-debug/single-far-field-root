# Inclusion bounds for sound-soft obstacles tested in individually chosen directions

## Statement

Fix \(k>0\) and a bounded nonempty connected open solid \(A\subset\mathbb R^3\) with compact connected smooth one-sided embedded full boundary and connected own exterior \(G_A=\mathbb R^3\setminus\bar A\). Use this class also for every competitor. For a solid \(D\), denote by \(U_D(x;d)=e^{ikd\cdot x}+s_D(x;d)\) its sound-soft total field with outgoing scattered wave, and by \(F_D(\theta;d)\) the full complex coefficient in \(s_D=e^{ikr}F_D/(4\pi r)+O(r^{-2})\). Let \(\mathcal C\) consist of the solids \(B\) for which there exists at least one \(d\in S^2\) with \(F_B(\cdot;d)=F_A(\cdot;d)\). The direction may change independently with \(B\). More generally the proof applies to a subcollection if only specified directions are allowed.

There is an open ball \(H\), depending only on \(A,k\), strictly containing the closures of all members of \(\mathcal C\). Write \(N(V)\) for the number of eigenvalues at most \(k^2\) of the Dirichlet Laplacian in a bounded open \(V\), with multiplicity and \(N(\varnothing)=0\). Put
\[
 L_A=\left\lfloor\tfrac12 N(H\setminus\bar A)\right\rfloor,\qquad
 L=\left\lfloor\tfrac12 N(H)\right\rfloor .
\]
Every strictly increasing inclusion chain in \(\mathcal C\) has at most \((L_A+1)(L+1)\) members. This includes arbitrarily intersecting \(A\) and \(B\), disconnected common fluid, and arbitrary genus, with no regularity, continuity or shared data assumed along the chain. In particular \(\mathcal C\) is the union of at most this many antichains. The conclusion bounds the number of distinct obstacles on any ordered family at which some single-plane experiment agrees with \(A\), even for independently retuned incidences.

For a chain on which **each** \(G_A\cap G_B\) is connected, the sharper bound is
\[
 1+\left\lfloor\frac{N(H\setminus\bar A)+N(A)}2\right\rfloor.
\]
For a chain of distinct \(B\)'s all containing \(A\), the bound is \(1+L_A\). These estimates permit an arbitrary gap between successive tested members. They give no exclusion of a single distinct rival.

## Proof

**Common enclosure.** Fix a sphere strictly enclosing \(\bar A\). The traces and normal derivatives of \(s_A(\cdot;d)\) on this sphere are bounded uniformly for \(d\in S^2\). Indeed the exterior Dirichlet solution operator on the fixed smooth obstacle is continuous on smooth boundary data at each positive real \(k\) (for instance by its combined layer representation), and the plane traces form a compact family of smooth data. The exterior Green representation on the sphere gives \(|s_A(x;d)|\le C/(1+|x|)\) sufficiently far out, uniformly in \(d\). Choose \(R\) larger than the enclosing sphere such that this bound is strictly less than one on \(|x|\ge R\). If a matching \(B\) has a farthest point \(y\) of \(\bar B\) at radius at least \(R\), then \(y\) lies on its wall. Beyond \(|y|\) the two fields coincide by Rellich's lemma. Continuity up to the wall along the exterior radial ray gives \(U_A(y;d)=U_B(y;d)=0\), contradicting \(|s_A(y;d)|<1=|e^{ikd\cdot y}|\). Take \(H\) slightly larger than \(B_R\).

**Domains carrying the eigenfunctions.** Write \(E_B\) for the unbounded component of \(G_A\cap G_B\), and set
\[
 X_B=G_A\setminus\overline{E_B},\qquad Y_B=G_B\setminus\overline{E_B}.
\]
Both are bounded open subsets of \(H\). On \(E_B\) the two fields for a witnessing direction \(d_B\) agree by Rellich and unique continuation. On \(\partial X_B\) the continuous own-exterior trace of \(U_A\) is zero. At a point of \(\partial A\) this is the original boundary condition. A boundary point in \(G_A\) must lie on \(\partial E_B\cap\partial B\), because a ball inside the common open fluid that meets \(E_B\) belongs to \(E_B\). Approach it from \(E_B\) and use the zero trace of \(U_B\). The identical reasoning gives zero trace for \(U_B\) on \(\partial Y_B\). No equality in any hidden component was used.

On \(X_B\), \(\Re U_A,\Im U_A\in H^1_0(X_B)\) and solve the real Dirichlet eigenfunction equation at \(k^2\). To justify the zero-trace space for arbitrary comparison boundaries, the own field is smooth up to its own compact smooth wall and smooth in its fluid, hence bounded with bounded gradient on the bounded region in question. For either real component \(u\), the functions \(\operatorname{sign}(u)(|u|-\varepsilon)_+\) have compact support in \(X_B\), belong to \(H^1(X_B)\), and tend to \(u\) in \(H^1\) by dominated convergence and the vanishing of the weak gradient on \(\{u=0\}\). Interior mollification and density give the assertion and extend the weak equation from compact tests. The same holds on \(Y_B\) for \(\Re U_B,\Im U_B\).

On every nonempty open subset of the respective own fluid the two real components of its total field are linearly independent over \(\mathbb R\). If \(\Re(\alpha U_D)=0\) on a ball for some \(\alpha\ne0\), unique continuation gives it throughout the connected \(G_D\). Along a sequence on the positive \(d_B\)-ray tending to infinity on which \(\Re(\alpha e^{ikd_B\cdot x})=|\alpha|\), the scattered wave tends to zero. This contradiction applies separately on either solid, including on every open ball in either private region.

**Dirichlet count on increasing sets.** Suppose \(V\subset W\) are bounded open sets and \(W\setminus\bar V\) contains a nonempty open set \(J\). Suppose at level \(k^2\) the real Dirichlet eigenspace on \(W\) contains \(r\) elements whose restrictions to \(J\) are linearly independent. Then
\[
                         N(W)\ \ge\ N(V)+r.                 \tag{1}
\]
Use the real quadratic form \(q(w)=\int(|\nabla w|^2-k^2 |w|^2)\). By zero extension, the space of Dirichlet modes at or below \(k^2\) on \(V\) is a nonpositive space in \(H^1_0(W)\), of dimension \(N(V)\). The indicated \(W\)-modes belong to the radical of the bilinear form against all of \(H^1_0(W)\) and their span intersects the old space trivially by restriction to \(J\). Adding them gives (1) by the min-max principle. Zero extension into a surrounding cube gives the compact embedding for arbitrary bounded open sets. In each use of (1) below we have \(r=2\) from the two physical quadratures on the larger open set. They need not come from the plane used on the smaller one.

**Changing and unchanged unbounded fluids.** For \(B_1\subsetneq\cdots\subsetneq B_m\) in \(\mathcal C\), the sets \(E_i=E_{B_i}\) decrease, since their unbounded parts lie in the corresponding earlier connected components. The sets \(X_i=X_{B_i}\) increase and lie in \(H\setminus\bar A\). Each \(E_i\) is regular open. Indeed a ball in \(\overline{E_i}\) cannot meet either closed material, since each closed material is the closure of its interior and its interior misses \(\overline{E_i}\). The ball therefore belongs to the common fluid and, being connected and meeting \(E_i\), lies in \(E_i\). At every strict drop \(E_{i+1}\subsetneq E_i\) there is thus a ball in \(E_i\setminus\overline{E_{i+1}}\), contained in \(X_{i+1}\setminus\overline{X_i}\). Formula (1) gives an increment of at least two. There are at most \(L_A\) such drops.

Split the chain into its consecutive constant-\(E_i\) blocks. Within any block, \(Y_i=G_{B_i}\setminus\bar E_i\) decreases. A strict inclusion of smooth solids gives an open ball in \(B_{i+1}\setminus\bar B_i\) by regular openness. This ball misses \(\bar E_i=\overline{E_{i+1}}\) since it lies inside \(B_{i+1}\), so it belongs to \(Y_i\setminus\overline{Y_{i+1}}\). Apply (1) in the reverse direction. Each block has at most \(L+1\) members, which proves the first bound. Giving a member the largest possible length of a chain ending there assigns distinct ranks to comparable members, proving the antichain partition. Uniform bounds on finite chains apply to arbitrary totally ordered subcollections.

**Connected common fluids.** In this case \(E_i=G_A\cap G_{B_i}\), and regular openness of each solid gives exactly \(X_i=G_A\cap B_i\), \(Y_i=G_{B_i}\cap A\). To see the first identity, a point in \(G_A\) can be tested in a ball wholly in \(G_A\), where \(\overline{E_i}\) agrees locally with \(\overline{G_{B_i}}\); the second identity is identical with roles exchanged. Thus \(X_i\) increases and \(Y_i\) decreases throughout the chain. A nonempty open ball in \(B_{i+1}\setminus\bar B_i\) has a subball either in \(G_A\) or in \(A\), since \(\partial A\) has empty interior. The relevant increment of \(N(X)\) or decrement of \(N(Y)\) is at least two by (1), and the other count is monotone in the indicated sense. Summing yields the sharper estimate. If all \(B_i\) contain \(A\), one has \(E_i=G_{B_i}\), \(Y_i=\varnothing\), and each strict inclusion increases the \(X\)-count by at least two.

The distinction from the archived single-column results is the order of the quantifiers. At a fixed \(d\) the archive bounds the entire set of realizers of one datum. Here comparisons along the chain need share neither incident direction nor measured amplitude. The local crossing-neighborhood result for ordered deformations concerns nearby pairs, whereas (1) accounts for arbitrary successive jumps and changes of the unbounded fluid.
