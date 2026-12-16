# NPC41-2. A balanced free terminal diagram has no complete four by four block with physical nonaffine edges

Use the actual two-entry unmarked equations of N266 and the regular germ and identity hypotheses of N161, NSC22-01 and N258. Suppose a complete bipartite block with four vertices on each side occurs. Assume the block is balanced and there is a genuine control $L$ fixing all the coordinates and moving the normalized common input, as in NPC41-1. The ambient diagram can be larger, provided the control hypotheses and supported variations apply to it and the balanced normalization on the selected vertices makes $LF_i$ the same nonzero vector. Assume distinct opposite arguments at each vertex, and that every actual edge of the block excludes
\[
                             x_i\pm x_j=\mathrm{constant}.             \tag{0}
\]
This last hypothesis holds on branches continuing back to a real analytic open arc of the complete outer wall as in NSC22-01. Indeed continuation of such an affine graph identity back to that arc puts it on a plane or a cylinder, incompatible with continuation over the whole compact analytic meridian. It must be checked separately for branches not so connected. Throughout, coordinates are $a,c$ of N129 and the axial kernel remains $V(v)=(k^2+v^{-2})/4$.

**Claim.** Under these hypotheses the block is impossible. No generic rank of the cycle matrix, independence of triples, or absence of edges internal to a proportionality class is assumed. In particular the strict edge count holds for unmarked diagrams on at most eight vertices under these hypotheses, since a simple bipartite graph on at most seven vertices has fewer than twice its vertex count, and eight vertices with sixteen edges require this block.

This is a local obstruction. It does not bound all larger, sparse or high-girth diagrams or handle the absence of the free variation.

## 1. Payment lemmas

Here $r$ denotes the rank of the selected coordinate rows on the full Lie space, $n$ the number of selected vertices. They can be evaluated on the larger diagram. In the following tests only the selected equations are retained, and the original identities and variations are still available.

**Single centers.** Suppose edges can be deleted successively in groups, each group consisting of all remaining selected incidences of a class at just one center of that class, with no retained internal edge in the group. All other selected incidence terms of that class must already have been removed. Then the selected scalar prescribed terms of N268 have rank $e(M+1)-O(1)$ through time order $M$. Hence $e\le n+r-1$.

For proof, restrict a row relation to the variations supported at the first paying class. Only its one indicated scalar memory matters. At that center we can prescribe arbitrary scalar sequences modulo finite codimension by N268 §1 or triangular elimination in NPC41-1 (3). On unrestricted sequences the evaluation functionals are independent by the distinct opposite argument pole test of NSC22-02 §2. To obtain the rank assertion, at each selected paying class add all its bounded low orders to its supported sequence space. This fills the projection to the one scalar center exactly: by (3) one removes any highest term, descending until bounded order. Now a row relation forces zero coefficients on the first group. Continue with the remaining groups and finally remove those fixed finite-dimensional additions. The retained variables and reparametrization are those of NPC41-1 §7. No separation of three coordinate rows is required.

**Distinct translation differences.** Suppose on classes $I,J$ that
\[
          x_i=X+b_i\quad(i\in I),\qquad x_j=Y+c_j\quad(j\in J)
\]
with constant shifts. Suppose also that each retained class pair can choose a paying side with the separating fields of N268 (fix that side and any other neighboring class, move the target class). Retain only one edge with each distinct $b_i-c_j$ in each pair. Then the same bound $e\le n+r-1$ holds. Indeed the proof of NPC41-1 §§1–2 gives, after eliminating other neighbor classes and positive first-slot evaluation derivatives, a relation involving pure opposite derivatives with the paying coordinates fixed and the opposite arguments all moving by the same translation. The functions in (3) of that note are Laurent polynomials. The selected edge has a private pole at $Y=X+b_i-c_j$ in the moving variable. As in NPC41-1 §§3–4 expand the finite coefficient list in a basis over $\mathbb C(Y)$ on the orbit, retaining a coordinate with the selected nonzero term. At its private pole the leading power on (3) has nonzero polynomial coefficient in the order, and no other term has unbounded order there. This rules out any row relation. The same proof works with the roles of $I,J$ reversed.

**Private cycle edges.** On a connected selected subdiagram with no internal edges choose a spanning tree and retain $p$ additional edges, called pivots. Here it is enough that each pivot has a paying class with a *single* opposite class in the selected subdiagram, the two classes having the above translation form. Its difference $b_i-c_j$ must be distinct from that at every other selected edge of this class pair, including the tree. Then
\[
                                      p\le r.                        \tag{1}
\]
For detail, keep a single scalar projection $\ell$ as in NPC41-1. In the time-jet variation along a genuine moving control, the projected current input variations $f_i=\ell\delta F_i$ enter an edge as $f_i-f_j$. In addition to coordinate variations, the other terms are the initial defects evaluated on moving arguments plus the integrated variations of NSC22-02 (3). An integrated variation through order $h$ only uses current jets of orders strictly below $h$. Thus the tree determines $f_i$ through each order successively, given the root scalar jets, the coordinate jets, and the initial data on the tree. In the resulting pivot equations the terms depending on initial defects through order $h$ are combinations of evaluations and evaluation derivatives of order at most $h$ on the pivot and tree. In particular at a selected pivot of maximal nonzero order in a row relation, the highest pure opposite derivative at its paying center survives, since no tree expression uses that pivot. All expressions are scalar because the kernel and incidences act by the same scalars on each entry.

Apply the preceding private-pole proof to this relation, restricting to supported variations on the chosen class. Positive first-slot derivatives are removed by (2) and the mixed equation of NPC41-1 §2. There is no other incident class to eliminate. Thus the prescribed terms have rank $p(M+1)-O(1)$. The unknown scalar jets are just the root scalar and $r$ coordinate variations, and simultaneous time reparametrization contributes $M$ independent homogeneous directions. This proves (1).

These tests use the genuine memory equation, including lower terms of all kernels, not independently fitted functions of a moving argument.

## 2. The coordinate cycle matrix and the free orbit

Write $\mathcal A$ for the matrix (2) of N266 restricted to the block. Its columns use the original coordinate velocities. The alternating vector $\sigma$, equal to $+1$ on the first side and $-1$ on the other, is in its kernel. Write $\mathcal R$ for the image of the Lie fields in the eight coordinate velocities. Then
\[
                             \mathcal R\cap\ker\mathcal A\ne0 .        \tag{2}
\]
In fact along the free control orbit all positions and all memories are fixed. Normalize a genuine moving control $D$ to have first velocity one. The vector of its velocities along the orbit lies in the initial $\mathcal R$, since each Taylor derivative is the coordinate vector of an iterated bracket with $L$, by $Lx_i=0$. Choose a scalar entry $f$ of the normalized common input moving on the orbit. By the cycle calculation (6) of N266 those vectors solve
\[
                              (f\mathcal A+B)v=0
\]
with $\mathcal A,B$ fixed on the orbit. In any fixed basis of $\mathcal R$ at the initial state, if $\mathcal A$ were injective there, a maximal column minor in this pencil would have nonzero leading coefficient. It cannot vanish for a nonconstant open range of $f$. This gives (2), equally a germ statement by the usual minor test. A nonzero vector in (2) can be chosen by minors as the coordinate part of a Lie field.

## 3. The full-rank case

Suppose first $\operatorname{rank}\mathcal A=7$. Then $\sigma\in\mathcal R$. Any proportional coordinate pair on the Lie space must have the ratio given by $\sigma$. Opposite sides cannot have a proportional pair by (0), and each class within a side consists of translations on the actual germ. This comparison of derivatives uses the actual coordinate velocity in the control space; no identification of two solution germs on a nonphysical sheet is needed.

List the possible partitions on a side as
\[
           A=(4),\quad B=(3,1),\quad C=(2,2),\quad
                    D=(2,1,1),\quad E=(1,1,1,1).
\]
If the numbers of classes on the two sides are $a,b$, then $r\le a+b$. The following cases cover unordered pairs of partitions.

* If one side is $E$, use the single centers on that side, giving $16\le8+r-1\le15$.
* For $AA,AB,BB$, restrict to three vertices in each of two large classes. Here $r\le2$. Order the three shifts on each side by a generic real linear projection, indexed increasingly. Delete edge $(3,2)$. The pivots $(3,1),(1,3),(2,1)$ are private differences. Indeed the first two are strict extremes, and after the deletion the third is the unique next largest. The remaining $(1,1),(1,2),(2,2),(2,3),(3,3)$ form a tree. Thus $3\le2$ by (1).
* For $AC$, let each two-vertex class pay for the two opposite extreme differences in its own block against the four-vertex class. After removing these four pivots the graph is connected: each pair of paying vertices still shares the two middle opposite vertices, and each extreme opposite vertex remains attached. Take a spanning tree there and discard unused edges. This gives $4\le r\le3$, impossible.
* For $AD,BD,DD$ take all singleton-incident edges, respectively $8,10,12$ edges. Add respectively $4,3,2$ edges from one remaining center on the two-vertex side to the remaining opposite class. They are paid after the singleton groups. The total is at least $8+a+b$, impossible by the single-center bound.
* For $CD$, the same procedure gives $8$ singleton-incident edges and another $4$ from one remaining center on the $D$ side. This suffices for $r\le4$. For $r=5$ all class rows are independent and the distinct-difference test below applies.
* For $BC,CC$ with $r\ge3$, there are four distinct class rows up to proportionality. At most one of their triples is dependent, since two such triples sharing two independent rows would put all four in a common two-space. Therefore each class pair has a paying side for which the triple consisting of that side and the two opposite classes is independent. This gives the separating fields required by the distinct-difference test. The same test applies in the remaining $CD$ case. A pair of groups of sizes $a',b'$ has at least $a'+b'-1$ distinct differences. This follows by the strictly increasing projected sequence obtained by first increasing one index and then decreasing the other. Summing over pairs gives at least $4(a+b)-ab$ edges, which is at least $8+a+b$ in all these cases.
* Finally for $BC,CC$ with $r\le2$, take the two classes of size two on side $C$ and just two vertices of one opposite class. There are two blocks of size two by two. Use as pivots both extremes in the first block and one extreme in the second. The remaining five edges form a tree. The first block still attaches its two vertices to the two opposite ones and the second connects those two opposite vertices. Both paying classes have just one opposite class. This contradicts (1).

This completes the full-rank case.

## 4. Exact interpolation in the rank-deficient case

Set $\kappa=k^2>0$ and change signs for this calculation only. Write the four coordinates on the first side as $z_i=x_i$ and on the second as $t_j=-x_j$. Thus $z_i+t_j\ne0$ and the four values on each side are distinct. For a vector $v\in\ker\mathcal A$ interpolate its signed velocities by cubics $f(z_i)=v_i,\ g(t_j)=-v_j$. Vanishing cycle sums mean that the edge values are potential differences: summing on a tree supplies the potentials, and the other edges are precisely the cycles. Absorb the factor four and interpolate these potentials by cubics $p(z),q(t)$. The identity on the grid is
\[
 (p(z)-q(t))(z+t)=(1-\kappa(z+t)^2)(f(z)-g(t)).                     \tag{3}
\]
Let $P_z(Z)=\prod_i(Z-z_i)$ and $P_t(T)=\prod_j(T-t_j)$. Use $S_z,E_{2z},E_{3z},E_{4z}$ for the elementary symmetric functions of the four $z_i$ and likewise on the other side.

Subtract the right side of (3) from the left and reduce modulo the two monic quartics. The remainder is zero by interpolation. The mixed coefficients of degrees $(3,2),(2,3)$ force the cubic terms of $f,g$ to vanish. Reduction of a pure higher power or a term of type $(4,1),(1,4)$ cannot affect these coefficients. Next $(2,2)$ forces
\[
                  f(z)=Az^2+bz+d,\qquad g(t)=At^2+ct+e .
\]
The remaining mixed coefficients give
\[
 p_3=q_3=-2\kappa A,\quad p_2=-\kappa(2b-c),\quad
 q_2=\kappa(b-2c),\quad p_1-q_1=-2\kappa(d-e).
\]
The original difference is now precisely $-\kappa A P_z(z)+\kappa A P_t(t)$. The pure cubic, quadratic, linear and constant coefficients yield
\[
 \begin{split}
 c-b&=A S_z=-A S_t,\qquad A(E_{2z}-E_{2t})=0,\\
 b+c&=-\kappa A(E_{3z}+E_{3t}),\qquad
                   -(d-e)=\kappa A(E_{4t}-E_{4z}).                  \tag{4}
 \end{split}
\]
In particular $A=0$ gives just the alternating line, and the kernel has dimension at most two.

Suppose the rank is below seven as a germ. The nonalternating solution of this interpolation forces $S_z=-S_t$ and $E_{2z}=E_{2t}$ as identities on the original germ. Every Lie vector annihilates them. The alternating vector in the original variables gives velocity $+1$ at every $z_i,t_j$, and does not annihilate $S_z+S_t$. Thus (2) gives a nonalternating Lie direction $T$ in the kernel, which we may normalize to $A=1$.

Put $m=S_z/4=-S_t/4$ and center both quadruples by $u_i=z_i-m,\ w_j=t_j+m$. Their sums are zero and their sums of squares agree. For each fixed state the interpolation in (3) is unchanged by this opposite shift of the arguments. The interpolated values are still the original signed velocities $Tz_i,Tt_j$, so the two linear coefficients in centered coordinates are equal by (4). Differentiating the equality of the two centered square sums by $T$ gives equality of the cube sums. Differentiating that identity gives equality of the fourth sums: the constant terms of $Tu_i,Tw_j$ are equal because these two quadruples of velocities each sum to zero and their quadratic and linear coefficients and sums of squares agree. Therefore the two centered point sets coincide by Newton identities. Locally a fixed permutation matches the distinct values. Relabel them accordingly.

In the centered interpolation (4) now gives $d=e$ also for the original signed velocities, since the two fourth elementary symmetric functions agree. The centered sets are equal, so $Tz_i=Tt_i$ and $Tm=0$. In the original variables we obtain four pairs
\[
   x_{i,+}=m+u_i,\qquad x_{i,-}=m-u_i,\qquad
   Tu_i=R_i:=u_i^2-\kappa E_3(u)\,u_i-\tfrac14\sum_j u_j^2 .         \tag{5}
\]
The function $m$ must be nonconstant on the actual germ by (0). In particular there is a Lie field $W$ with $Wm\ne0$. Equation (5) does **not** say that $m$ is constant on the original germ. The direction $T$ is an auxiliary Lie direction.

## 5. No constant relation between the reciprocal velocities

At generic states each $R_i$ is nonzero and the four $1/R_i$ have no nonzero constant linear relation as functions of the local $T$ time. We give the calculation because (5) alone would not justify ignoring proportional velocities.

Start at a generic state with distinct values $u_i$ where no $u_i+u_j$ for $i\ne j$ equals $\pm1/k$. The latter finite exceptions are avoided by (0) on the cross edges $x_{i,+}-x_{j,-}$. Relations holding as germs are carried along the $T$ flow by their differentiated identities. Choose distinct complex numbers $a_i$ so that at $h=0$ the values $q_i=(h-a_i)^{-1}$ have $q_i-\mu=u_i$ with $\mu=\tfrac14\sum q_i$. Indeed add the same generic constant to all initial $u_i$ and take minus the reciprocals. Write $Q=\prod_i(h-a_i)$ and $N_i=Q/(h-a_i)-Q'/4$, of degree at most two. Locally (5) is parametrized by
\[
   u_i=A_0(q_i-\mu),\qquad \dot h=-A_0,\qquad
   \dot A_0=-2A_0^2\mu-\kappa A_0^4 E_3(q-\mu),\qquad A_0(0)=1 .
\]
Substitution verifies the ODE. Here a dot is the $T$ time derivative; a prime below is in $h$. Direct expansion gives
\[
 Q E_3(q-\mu)=\big(Q''/6-(Q')^2/(8Q)\big)' .
\]
Since $(Q A_0^{-2})'=-2\kappa Q E_3(q-\mu)$, a constant $C$ gives
\[
 u_i=N_i/\sqrt{\mathscr D},\qquad
      \mathscr D=CQ-\kappa Q Q''/3+\kappa(Q')^2/4.                 \tag{6}
\]
The degree-five and degree-six terms cancel. Regard $\mathscr D$ as a homogeneous quartic on the parameter sphere, $Q$ as a quartic and the $N_i$ as quadratics, including possible zeros at infinity. In particular
\[
                 \mathscr D(a_i)=\kappa Q'(a_i)^2/4\ne0 .
\]
The quartic is not a square. If $\mathscr D=B^2$ for a quadratic, then $B(a_i)=\epsilon_i k Q'(a_i)/2$, with $\epsilon_i=\pm1$. Cubic interpolation expresses $B$ as $(k/2)\sum_i\epsilon_i Q/(h-a_i)$. Its cubic coefficient forces $\sum\epsilon_i=0$, two signs of each kind. Hence (6) gives $u_i+u_j=\pm1/k$ for the two positive indices, contrary to the initial choice. In particular for any $i\ne j$,
\[
              \mathscr D-\kappa(N_i+N_j)^2=c_{ij}Q,\quad c_{ij}\ne0, \tag{7}
\]
because the difference vanishes at all four $a_l$ and cannot vanish identically.

Write $S_i=N_i'\mathscr D-N_i\mathscr D'/2$, sections of degree four, since the degree-five term cancels. More precisely under $h=1/v$ with the quadratic and quartic local representatives multiplied by $v^2,v^4$ the same expression becomes $-v^4 S_i(1/v)$. None is identically zero, by nonsquareness and $N_i\not\equiv0$. Remove from every $S_i$ the common divisor of multiplicity $d-1$ at each zero of $\mathscr D$ of multiplicity $d$. The remaining sections $S_i^*$ have the same positive degree (the number of distinct zeros of the quartic). We claim their zeros are pairwise disjoint.

* At a zero of $\mathscr D$, $S_i^*$ vanishes only if $N_i=0$. Two $N_i$ cannot vanish together there since $N_i-N_j=(a_i-a_j)Q/((h-a_i)(h-a_j))$ is nonzero away from the roots of $Q$, also at infinity in its quadratic chart.
* At a root of $Q$, two derivatives $(N_i/\sqrt{\mathscr D})'$ cannot vanish together, because (7) gives a simple zero of $1-\kappa(u_i+u_j)^2$ and its derivative cannot vanish.
* Elsewhere the four $u$ values in (6) are distinct, and $S_i=S_j=0$ would give $R_i=R_j=0$ by (5)–(6). The identities between derivatives are meromorphic identities, valid also in the chart at infinity since $\dot h=-Q/\sqrt{\mathscr D}$ transforms to a nonzero velocity in that chart. Put $s=u_i+u_j,\ q=u_i-u_j,\ w=u_l-u_b$ for the two remaining indices $l,b$. Direct expansion gives
\[
        R_i+R_j=\tfrac14(q^2-w^2)(1-\kappa s^2),\qquad
        R_i-R_j=q(s-\kappa E_3),\qquad E_3=s(q^2-w^2)/4 .
\]
The second factor $1-\kappa s^2$ in the sum is nonzero by (7). Thus $q^2=w^2$ and $s=0$, which would repeat two values of $u$.

Each positive-degree section now has a zero private to it. As $R_i$ is a common meromorphic factor times $S_i^*$, a constant relation on the reciprocals would give the same relation on $1/S_i^*$. This is impossible at the private zeros, working in any common local trivialization. This proves the assertion about the reciprocals. All differentiations of actual germ identities here concern rational expressions in the positions, or expressions of the admissible calculus, so no claim that the whole state follows the flow $T$ is used.

## 6. The diameter graph and count in the deficient case

Form a new graph on the proportionality classes of the eight coordinate rows. Place one link for each of the four pairs in (5), joining the class containing $x_{i,+}$ to the class containing $x_{i,-}$. These four links are used only for this combinatorial test. At a generic state all $R_i$ are nonzero by §5. For a field $W$ with $Wm\ne0$, the ratio $Wx/Tx$ is a well-defined common scalar $q_I$ in each class. Thus on an oriented link from the plus class to the minus class,
\[
                              q_+-q_-=\frac{2 Wm}{R_i}.             \tag{8}
\]
A cycle, including a loop or two parallel links, would give a nonzero signed relation among the reciprocals, impossible by §5. Indeed the resulting rational position identity holds on the germ and can be differentiated by $T$. The link graph is a forest. If it has $c$ components, it has $4+c$ class vertices and at least $2c$ leaves. Each leaf corresponds to a singleton coordinate class. Equation (8) applied to arbitrary Lie fields, including those with $Wm=0$, shows $r\le c+1$: knowing $Wm$ and the ratio at one class per component determines every coordinate variation. This bound concerns the original eight coordinate rows.

All selected edges touching a singleton can be counted first by the single-center test. If $l_+,l_-$ are the singleton counts on the two original sides, there are $4(l_++l_-)-l_+l_-$ such edges. With $c\ge2$ this is at least $12$ for $c=2$, $15$ for $c=3$, and $16$ for $c=4$. In each case it is at least $8+r$, impossible. When $c=1$ we have $r\le2$. At least three singleton vertices already give ten edges, again impossible.

Only the path of four links remains, with two singleton vertices and three double classes. If the singletons are on the same original side, they give eight edges. Select a nonsingleton center on that same side and add two edges from it to the opposite side outside its own class; at least three choices are available. If the singletons lie on opposite sides, they give seven edges. Pick one double class and a center in it. At least two of the three remaining opposite-side nonsingleton vertices lie outside that class. Select two such edges. Among the four vertices of the other two double classes there is at least one cross edge between those classes. Indeed both original sides still occur among the four, so such an edge exists. Add one such edge. In both constructions delete singleton groups first, then the group at the chosen center, and finally the last edge if needed. The single-center test gives a contradiction from ten edges. This completes the deficient case and the proof.

## Scope

The argument excludes a specific dense block under the free-variation and nonaffine-edge hypotheses. It does not make a spanning-tree hypothesis for arbitrary terminal diagrams. A finite simple bipartite graph can have at least twice as many edges as vertices without containing this block. If no free variation exists the pencil argument (2) is unavailable. A constant-shift coincidence between nonadjacent vertices has not been excluded by the physical exterior argument at infinity: bounded comparison cells of N264 and the material through-returns in NRM40 are left intact. Only the adjacent affine graph (0) was excluded. All uses of the PDE are compatible with mixed illuminations that have the same independence and regularity properties. The incidence and free-control hypotheses have not been deduced for the full nested pure problem.
