# NPC41-1. Separating several paying centers by both ends of the axial kernel

Use the regular unmarked equations of NSC22-01, the control and identity hypotheses of N161, and the Lie space and defects of N258. Assume the diagram is balanced as in N266 and has a genuine control $L$ fixing all its coordinates with $LF_i=P\ne0$ the same two-vector after normalization. No rank of N266's cycle matrix is assumed. These are local hypotheses on actual equations. The conclusion is conditional and does not assert that any terminal collection has these properties.

Partition the coordinates $x_i$ into classes of proportional rows on the full Lie space $\mathcal L$. Retain a nonempty subset of edges between *different* classes. Let $e$ be its size, $n$ the number of vertices used, and $r$ the rank of the $n$ coordinate differentials on $\mathcal L$ over the germ field. Assume distinct opposite projected arguments at each vertex, as in N268. For the count the omitted edges can remain among the control identities.

For each adjacent class pair choose one side $I$ to pay, the other called $J$. For every other retained neighbor $H$ of $I$ require a field in $\mathcal L$ fixing $I,H$ and moving $J$. This is void in a two-class diagram. On the retained edges of each such pair at least one of the following tests suffices.

1. **No affine pair of centers.** Among the vertices of $I$ incident to these edges there are no distinct $i,l$ with $x_l=c x_i+b$ for constants $c\ne0,b$.
2. **No common algebraic relation.** There are no edges $(i,j),(l,h)$ with $i,l\in I$ distinct and $j,h\in J$ distinct such that the two ordered pairs $(x_i,x_l)$ and $(x_j,x_h)$ satisfy the same irreducible algebraic plane curve over the complex constants.
3. **Two edges.** There are at most two edges of the pair. For two disjoint ones, there is no simultaneous identity
\[
          x_l=\epsilon x_i+b,\qquad x_h=\epsilon x_j+b,\qquad
                                  \epsilon\in\{1,-1\}
\]
on the actual germ.

Then
\[
                             e\ \le\ n+r-1 .                         \tag{1}
\]
In particular the test is not restricted to a star. If just one of the classes has no affine pair among its participating vertices, it can pay for all the edges between the two, subject to the stated separating-field hypothesis. A retained edge in a larger graph only needs information about other retained edges. This permits use of (1) as a subset bound.

## 1. A sequence with simultaneous leading coefficients

Use the scalar projection $\ell$ with $\ell P\ne0$ and a genuine moving control $D$ with $a_i=Dx_i\ne0$ for all vertices. Use the supported subspaces $\mathscr S_I$ and their fixed low-order enlargements $\mathscr S_I^+$ of N268 §1. They consist of initial memory defects supported on the class, with current variations zero before the enlargement. In particular for a fixed finite list of fields $Y$ fixing $I$ we can use
\[
                       Y\mathscr S_I^+\subseteq \mathscr S_I^+        \tag{2}
\]
with differentiation at independent evaluation arguments. The low-dimensional enlargement is independent of the orders of subsequent differentiations and of the output jet order. We use the N268 proof of (2) with one fixed separating field per nuisance class and also a field fixing $I$ and moving $J$.

There is a useful stronger simultaneous prescription. For every large integer $N$ one can choose a tuple in $\mathscr S_I$ such that, at the initial state,
\[
 B_{i,N}(t)=\ell R_i(x_i,t)
       =a_i^N k_{i,N}(t)+\sum_{l<N,\ l\ge1} b_{i,N,l}\, k_{i,l}(t),
 \qquad k_{i,N}(t)=
       -\partial_s^N R(x_i,t;s,T_i)|_{s=x_i},\qquad i\in I .         \tag{3}
\]
No bound or common direction is asserted for the coefficients in the sum. Indeed $[L,D]$ has defect $K_{i0}P a_i$ at every vertex by the bracket formula. Bracket $N-1$ more times on the left with $D$. At order $N-1$ the vector is $a_i^N P$. In the stable range of N258 §1 the simultaneous leading space splits by class. Project onto $I$ at this degree; then remove lower degrees outside $I$ through the stable range by the descending elimination in N268 §1, preserving the entire top coefficient on $I$. The low errors outside $I$ and the current variables give a fixed finite-dimensional list. Among variations with only these bounded orders outside $I$, choose a basis for the image in that list and fixed representatives. Subtracting these representatives changes only bounded orders on $I$. Divide by $\ell P$. This proves (3) with the same normalization at each paying center.

For later use N161 (7) says $k_{i,N}$ is Laurent polynomial in $t-x_i$, with top orders $N$ at both $x_i$ and infinity. At infinity the coefficient of $t^N$ is the same nonzero $c_N=-(-k^2/4)^N/N!$ at every vertex. Near $t=x_i$ the coefficient of $(t-x_i)^{-N}$ is also common and nonzero. Higher and lower orders in (3) must be distinguished at **both** places. In particular $k>0$ is used.

## 2. From an output relation to a moving evaluation identity

Suppose the initial prescribed outputs in N268 (3) through some fixed time order have a nonzero row relation over the germ field on the direct sum of the enlarged spaces. Choose an edge of highest time order with nonzero coefficient, say $(i_0,j_0)$, and its paying side $I$. Restrict to $\mathscr S_I^+$. The selected incidence has a nonzero coefficient at the highest pure opposite derivative, by $Dx_{j_0}\ne0$ and the scalar incidence coefficient. As in N268 §2, use a field fixing $I,H$ and moving $J$ to eliminate the terms of neighbor $H$ by dividing by a nonzero coefficient and differentiating. Differentiating with the test functions held fixed is allowed by (2). A derivative at the selected incidence increases its highest pure opposite order by one. The two evaluation arguments for each term facing $H$ are fixed, so the elimination terminates. Repeat for the other nuisance classes. This argument does not require different centers in $I$ to have independent data.

Choose a single $Y\in\mathcal L$ fixing $I$ and moving $J$. Using the mixed equation at fixed source, express all remaining evaluation derivatives by pure $X$ and pure $t$ derivatives. Eliminate the positive pure $X$ derivatives by the same division and differentiation with $Y$. The derivative of $(\partial_X^a R_i)(x_i,x_j)$ for $a>0$, with the defect held fixed, is
\[
              (Yx_j)\partial_X^{a-1}(V(X-x_j)R_i(X,x_j))|_{X=x_i}.
\]
It involves only lower $X$ orders. Eliminate in descending order at all terms. Throughout, the pure opposite derivative of largest order at the selected incidence retains a nonzero coefficient. The highest total order in the original row test can have no other contribution to this pure derivative there. If there is only an order-zero relation the elimination is unnecessary.

Hence on a local $Y$ orbit we have identities with $x_i$ fixed on the orbit,
\[
       \sum_{(i,j),\,b} q_{ijb}\,\partial_t^b B_i(u_j)=0,
               \qquad u_j=x_j\text{ on the orbit},                   \tag{4}
\]
for all fixed initial tuples in $\mathscr S_I^+$, with at least one nonzero coefficient at the selected edge. In (4) $B_i(t)$ is the scalar defect evaluated at $X=x_i$, and the $q$ are meromorphic germs on the orbit. To check the use of an orbit, form successive derivatives of the relation with the defects held fixed by (2) and the product rule. Every Taylor coefficient at the starting state vanishes on each initial tuple. A representative of $Y$ is holomorphic near a generic state and fixes the first coordinates on its flow by their differentiated identities. This suffices for (4). No claim that $Y$ is a control satisfying the memory equation is made.

A useful feature of a single opposite class is that the graph of $(u_j,u_h)$ in (4) is the **actual** coordinate relation on the original germ. Indeed normalize $Yx_j=1$. For every Lie field $Z$ with $Zx_j=0$, proportionality and induction with $[Z,Y]$ give $ZY^a x_h=0$ for $a\ge0$, exactly as in N258 (2). Thus the derivatives $Y^a x_h$ are the actual derivatives with respect to $x_j$. Equivalently one can choose the same normalized representative along the germ before taking the flow. This argument is at ordinary points and uses no terminal limits. Algebraic relations over the complex constants between these moving functions, and the compact algebraic curves which they define, are therefore those of the original opposite coordinates. In particular they do not vary with the chosen ordinary initial point.

## 3. Reduction to an algebraic function field

Group the nonconstant opposite functions $u_j$ by algebraic dependence over $\mathbb C$. Keep the group containing the selected argument. As in N161 §5 eliminate every other group by a finite composition of field derivations and scalar subtractions. Here is a detail of this reduction. For each nuisance group choose a derivation annihilating its algebraic field and sending the selected argument to $1$. This is possible by extending two independent elements to a transcendence basis and extending by separability. All coefficients for a given group remain in a fixed finite-dimensional span over its algebraic field after any fixed number of steps: each differentiated evaluation uses one further derivative in $t$ and the fixed germ $\partial u_j$. For the nuisance group one kills the finite coefficient list by successive operations $\partial-(\partial g)/g$, as the arbitrary evaluations of the Laurent polynomials and their derivatives are in the annihilated field. The selected term increases its highest order with nonzero coefficient. This gives a relation of the form (4) just on the retained group.

Write $K=\mathbb C(u_j:j\ \text{in this group})$, a finite algebraic extension of the rational field of the selected argument. Expand the finite coefficient list in a basis over $K$ and retain a scalar coordinate where the selected term is nonzero. We now have (4) with coefficients in $K$, hence an identity on the compact normalization of its algebraic curve, for every tuple (3). All $x_i,a_i,b_{i,N,l}$ are constants on the orbit in this argument. The functions $u_j$ and their joint normalization may be taken fixed across the ordinary initial points by §2. The particular coefficients $q_{ijb}$ need not be fixed across those points.

Genericities below involve finitely many coordinate subsets, their actual algebraic function fields and the finitely many poles and local degrees of their coordinate functions. A nonconstant center $x_i$ avoids the finitely many exceptional finite values unless explicitly required by a germ identity. We can take generic ordinary initial states on the original analytic germ by discarding discrete zero sets. This argument is not a terminal polarity test with arbitrary random constants.

## 4. Finite poles

At a point of the compact curve where $u_{j_0}=x_{i_0}$, no other $u_j$ can be infinite for a generic initial point. Such exceptional $x_{i_0}$ form a finite set. If no other participating edge $(l,h)$ has $u_h=x_l$ at the chosen point, that single edge gives an uncancellable pole for every sufficiently large $N$. Indeed for $v=u_{j_0}-x_{i_0}$ of order $m>0$, its action on $v^{-N}$ is
\[
                   v^{-N}\sum_b q_{i_0j_0b}(-N)_{\underline b}v^{-b}.
\]
Here $(s)_{\underline b}$ is the falling product. The lowest Laurent power of the sum has nonzero polynomial coefficient in $N$, since the nonzero terms at that power have distinct degrees $b$. Lower powers of $v^{-1}$ in (3) cannot attain that order for large $N$, and all other terms have bounded pole order. This is impossible.

If $h=j_0$ the conclusion $x_l=x_{i_0}$ contradicts distinct opposite arguments at the common vertex. If $l=i_0$ and $h\ne j_0$, the two opposite functions are distinct at this center and meet each other at only finitely many points of the algebraic curve. Again take a generic initial point. In the remaining case the actual irreducible algebraic relation of $(u_{j_0},u_h)$ must vanish at $(x_{i_0},x_l)$. A finite union of nonidentically zero germ tests can be avoided. Thus one such relation holds identically, proving sufficiency of test 2.

## 5. The pole at infinity even with several arguments at a single center

Choose a point on the normalization where at least one participating argument has a pole. Let $m$ be the largest pole order there. Use a local parameter $w$ chosen on that fixed curve. At a generic state no argument with a finite value there equals any of the centers, so negative powers in (3) cause only bounded pole orders at this point. For every function with pole order $m$ put $v_j=w^m u_j$ and $c_j=v_j(0)\ne0$. At a single center consider the functional
\[
                           L_i f=\sum_{j,b} q_{ijb} f^{(b)}(u_j).
\]
Retain first just the terms where $u_j$ has order $m$; denote the restriction by $L_i^*$. For monomials the normalized expressions are
\[
     w^{mN}L_i^*(t^N)=\sum_{j,b}q_{ijb}(N)_{\underline b}w^{mb}v_j^{N-b}.
                                                                    \tag{5}
\]
Each Laurent coefficient at a fixed power of $w$ is an exponential polynomial $\sum_j c_j^N P_j(N)$ for ordinary polynomials $P_j$, valid for all integers $N\ge0$. This follows by expansion of the local units $v_j^N$; the finitely many terms have a common lower bound on Laurent exponents independent of $N$.

For each nonzero $L_i^*$ at least one Laurent coefficient is not identically zero as a sequence in $N$. Otherwise this functional would annihilate all monomials over the local Laurent field. Distinct opposite functions at the center and polynomial Hermite interpolation contradict that assertion. Here being distinct as functions, even with equal leading Laurent terms, suffices. Take the smallest exponent $\delta$ with a nonzero sequence at any of the centers. All more singular terms vanish for **every** degree. Let $E_i(N)$ be the coefficient at that exponent, understood as zero at the other centers. Terms of pole order strictly below $m$ in the argument are immaterial at this level for sufficiently large $N$, even for all lower monomials of degrees $\le N$. Lower polynomial degrees at the order-$m$ arguments cannot reach $-mN+\delta$ either by the just proved uniform bound on (5). This is why arbitrary correlated coefficients of lower kernels in (3) cause no difficulty.

Comparing that power of $w$ in (4) on (3), and dividing out $c_N\ne0$ from §1, gives for every sufficiently large $N$
\[
                               \sum_i a_i^N E_i(N)=0 .              \tag{6}
\]
Exponential polynomials with distinct nonzero bases are linearly independent over polynomial coefficients, as follows by applying powers of the shift minus each unwanted base. Thus for at least two distinct centers with nonzero sequences there are bases satisfying
\[
                               a_i c_j=a_l c_h .                   \tag{7}
\]
The constants $c_j,c_h$ here are leading units on the fixed algebraic curve, regardless of the state-dependent $q$ and $\delta$. There are finitely many possible ratios. Since $a_l/a_i$ for a pair in $I$ is the actual derivative $dx_l/dx_i$, at generic states (7) forces at least one constant derivative ratio as a germ. Thus two paying centers are affinely related. This proves sufficiency of test 1.

## 6. Two edges

A single active edge cannot occur by §4. With two edges and distinct centers and opposite vertices put $v=u_j-x_i,\ z=u_h-x_l$. For generic states the zeros of either function are disjoint from all poles of the other. At every zero, both vanish to the same positive degree, since different degrees contradict the leading order in §4. At a pole they have identical pole orders by the same comparison using $t^N$ at infinity. The one-edge leading calculation at infinity is immediate from (5), with the polynomial of highest contributing Laurent order nonzero. Consequently $z/v$ has no pole or zero on the compact curve and is a constant $\rho\ne0$.

Comparison at a zero gives $a_i=a_l/\rho$ and at a pole $a_i=a_l\rho$. Indeed the additional factors from the coefficient germs and the differential orders at the first contributing Laurent power are nonzero polynomials in $N$ at each edge. Lower kernel coefficients cannot affect the leading power. Equality for all large $N$ forces equality of the bases. Hence $\rho=\pm1$ and the two indicated affine identities follow on the original germ, by §2 and $a_l/a_i=dx_l/dx_i$. This proves test 3, also covering the shared-center cases already excluded in §4 or §5.

## 7. Jet count

There is no output relation, so by removing the finite-dimensional enlargements the true prescribed scalar terms through order $M$ have rank at least $e(M+1)-O(1)$. As in N268 §3 the imposed variations have current scalar jets $\ell\delta F_i$ and coordinate jets $\delta x_i$. Only $r$ coordinate jets need be kept. Express the coordinate rows on $\mathcal L$ by a basis of $r$ of them. Each resulting one-form annihilating $\mathcal L$ still annihilates it under iterated Lie derivative by the genuine time control, since $\mathcal L$ is bracket-closed. Hence the row identities hold through every time order for transported variations. The linearized integrated defect is determined by the scalar current jets at lower orders, as in NSC22-02 (3). Simultaneous reparametrization $\delta x_i=x_i'\varphi,\ \ell\delta F_i=(\ell F_i)'\varphi$, $\varphi(0)=0$, gives a kernel of dimension $M$ compatible with all row identities. Thus
\[
            e(M+1)-O(1)\ \le\ (n+r)(M+1)-M,
\]
proving (1). No claim of independence is made for internal edges of a class. The use of balanced free control in (3) is essential to the multiple-center argument. Multiplicities of the actual odd and even labels, or the integration of such a count against terminal measures, are not addressed by this local result.
