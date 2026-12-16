# N163. A sharp strict rank inequality at a common one-sided singular input

Use N161 §§1,2,4, including the exact three-dimensional meridian potential, the two entries, the regular Riemann legs from a common $T$ and the Brownian chart hypotheses. There may now be any finite number of opposite charts with distinct opposite germs. In (1) of N161 allow $l_i\in\mathbb C^n\setminus\{0\}$, possibly proportional, and a two-by-$n$ input $F$. Restrict to the column span of the chosen family whenever necessary. The rank below is the ordinary complex rank of the constant columns, not a number of sheets counted with multiplicity. Assume (2) of N161. Use the terminal, regular-remainder and countable restart hypotheses as there, for every finite subfamily being used. In particular a fixed chart is available on which the forms (1) hold, not a limiting chart obtained by arbitrary rearrangement of the legs.

For a set of indices $I$ put $r(I)=\dim\operatorname{span}\{l_i:i\in I\}$. The following two statements hold.

* If $|I|=2r(I)$ and $|J|\le2r(J)$ for every subset $J\subset I$, then all $b_i$ and $F l_i$, $i\in I$, extend through the common terminal point over the first projection, almost surely on the stated events.
* Consequently for a family all of whose effective inputs $Fl_i$ genuinely fail to extend there, almost surely
\[
                         |I|\le 2r(I)-1                               \tag{1}
\]
for every nonempty subfamily. In fact it suffices that for each index at least one of $b_i$ and $F l_i$ fails to extend. Choose an inclusion-minimal violation of (1). Removing one column and using minimality shows that its size is exactly twice its rank, and all its subsets satisfy the weak inequalities.

The local three-on-two example NCY-18-3 attains the count in (1) as an analytic input system. That example does not address the global origin of the profiles. This result makes no assertion of a comparable obstruction for two simultaneous moving singular coordinates in the same root equation.

## 1. A vertical flow and variations at all orders

Prove the first assertion with $n=r(I)$. Use equations (1)–(3) of N161 for the selected system. The limit and pivot argument is unchanged, using $n$ independent columns. If all velocities over $da$ are determined after adjoining the algebraic differentials of identities as in N161 §2, the resulting holomorphic ordinary differential equation proves the result. Otherwise choose a nonzero remaining vertical direction $L$ with $La=0$ and a horizontal direction $D$ with $Da=1$. Fix those fields by finite pivots. We need no assertion of one-dimensionality of the vertical space. Write $A=LF$. The columns span and $P_i\ne0$, so $A\ne0$.

As in N161 §§4,6 integrate the local flow of $L$ with time $r$ from a generic state on the original analytic germ. Generic means clearing the countably many pivots and choosing maximal ranks along the original germ for all finite lists of Taylor coefficients used below. There is a choice outside a countable exceptional set in the first chart. Write $t_i=b_i(r)$. Separate the indices into $I_0$ on which $Lb_i=0$ identically on the original germ and $I_1$ on which it is nonzero generically. On this flow the first coordinates $t_j$ for $j\in I_0$ are constant as functions of $r$, and the others have nonzero derivative at the chosen state. For $j\in I_0$ we have $A l_j=0$. Put $n_0=r(I_0)$, using zero when empty. In particular $I_1$ is nonempty.

The memory is frozen along the flow. Equations (4)–(7) of N161 apply verbatim with two-by-$n$ matrices,
\[
 \mathcal W=\operatorname{span}_{\mathbb C}\{F(r)-F(0)\},\quad
 B_m(t)=k_m(t)W+\sum_{h<m} k_h(t) W_{mh},\quad W\in\mathcal W ,
\]
where $k_m=-\partial_s^m R(a,t;s,T)|_{s=a}$. For each $W,m$ the variation transported from a single initial bracket vector satisfies
\[
             (\delta F)l_i+P_i\,\delta t_i+B_m(t_i)l_i=0               \tag{2}
\]
along the whole flow. In particular $B_m$ has **constant** matrix coefficients on this orbit. The $\delta t_j$ on the frozen indices are constant in $r$: apply the initial vector to the flow identities $L^h b_j=0$ for every $h\ge1$ as in §6 there. Thus $\delta F$ on the span of the frozen columns is constant in $r$ for each variation. Its values there need not be zero. On each active index $\mathcal W l_i=\mathbb C^2$ by (2) of N161 and two derivatives of the root with frozen memory.

We will prove that the active functionals
\[
       Z\longmapsto \det(P_i,Zl_i),\quad i\in I_1,\quad
       Z\in\mathcal V=\{Z\in\mathbb C^{2\times n}: Zl_j=0,\ j\in I_0\} \tag{3}
\]
are independent over the meromorphic functions of the flow parameter, extending scalars on $\mathcal V$. This suffices. They have the nonzero common kernel vector $A(r)$, so independence gives $|I_1|\le2(n-n_0)-1$. But $|I_0|\le2n_0$ and $|I|=2n$, a contradiction.

## 2. Simultaneous freedom on each algebraic class

Partition the active indices by algebraic dependence of the nonconstant $t_i$ over $\mathbb C$ in the germ field. It is an equivalence relation by transitivity of algebraic extensions. For each class $C$ we claim
\[
                   U=\{(Wl_i)_{i\in C}: W\in\mathcal W\}
                          =(\mathbb C^2)^C .                           \tag{4}
\]
Individual projection is already onto. Let $p=(p_i)$ be any constant covector annihilating $U$. On the vertical orbit $\sum_{i\in C}p_i F(r) l_i$ is constant. The space of such relations has a basis given by the minors of the Taylor coefficients of the $F l_i$ as in N161 §6. For every $i$ other than a selected representative $i_*$ use the least-degree polynomial relation between $t_{i_*}$ and $t_i$, with nonzero partial derivative in $t_i$ as a germ. These relations also use finite minors. At a generic initial state all the higher Taylor rows are identities along the actual initial germ. Consequently these assertions may be varied by the transported bracket directions, differentiating the coefficients at the start as in N161 §6.

Subtract a multiple depending on $r$ of the vertical flow velocity so that $\delta t_{i_*}=0$. It changes neither the memory nor the differentiated relations. Then each $\delta t_i$, $i\in C$, ranges in a fixed finite-dimensional space over the constants, by the differentiated polynomial relations. Applying (2) and varying the constant relation involving the $p_i$ shows that all
\[
                          \sum_{i\in C} p_i B_m(t_i)l_i                \tag{5}
\]
lie in a fixed finite-dimensional space of germs over the constants, independently of $m,W$. Indeed all other terms are constant multiples of the finitely many components of $F(r)$, of 1 and of the prescribed finite spaces multiplied by the fixed $P_i$. A basis of covectors suffices, hence every annihilator works. As (5) lies in the one-variable algebraic function field generated by the $t_i$ of this class, its pole orders are uniformly bounded on the compact normalization of that field. This last fact only uses a finite basis of the span of (5) itself inside the subfield.

### Separating the principal parts

We give the local proof that (5) forces $U$ invariant under all the individual index projections. Fix any point of the compact curve with parameter $z$. For indices taking the value $a$ there use $u_i=(a-t_i)^{-1}$, and for indices with a pole use $u_i=t_i$. Both have a pole of some positive order $d_i$. No other indices contribute a pole. First restrict to $p$ supported on an available block, initially the entire class. Suppose the projection onto that block preserves $U$, so all projections of annihilators onto it are again annihilators.

Take $d=\max d_i>0$ in the block. The coefficients of the powers $z^{-md+q}$, $0\le q<d$, in (5) are zero for all sufficiently large $m$. By (7) of N161 only the **leading matrix** $W$ and the extreme powers $u_i^m$ with $d_i=d$ enter: every remaining order is at most $(m-1)d$ for large $m$. Write
\[
             u_i=\alpha_i z^{-d}(1+c_{i1}z+c_{i2}z^2+\cdots).
\]
For a fixed $q$ the coefficient from $i$ is $p_i W l_i$ times $\alpha_i^m$ times the universal leading number for its end from (7), times a polynomial in $m$. The latter polynomial is 1 if $q=0$. For $q>0$ it is $m c_{iq}$ plus a polynomial determined by $c_{i1},\ldots,c_{i,q-1}$.

The sums for the two types of ends vanish separately for each distinct $\alpha_i$. To see this, divide by the leading number at $a$ if that type occurs. The other number divided by it has $m$th root of its absolute value tending to zero. A finite sum of polynomial times nonzero exponential sequences with this decay vanishes identically, with all polynomial coefficients zero. Its generating series would be entire, whereas each nonzero term contributes a pole at the reciprocal exponential base which cannot cancel with a different base. Apply this first to the $a$ terms and then to the infinity terms. If only one type occurs, ordinary linear independence suffices.

For $q=0$ we conclude that for each block of common type, order $d$ and leading coefficient, $\sum p_i W l_i=0$ over that block, for every $W$ and every original annihilator restricted as above. Hence projection onto that block preserves $U$, by finite-dimensional duality. So does projection onto the remainder. Iterate there to handle all smaller orders. Within each separated block apply the identity for $q=1$ if $d>1$. It says that the diagonal scalar map with entries $c_{i1}$ on that block, zero off the block, preserves $U$. Its polynomial spectral projections on the block therefore preserve $U$ as well, including the zero eigenvalue using the identity on the block. Continue through $q=d-1$, using the already equal lower coefficients and the zero sum from $q=0$ to remove the common polynomial. This separates the complete polar principal parts within a block. At each step restriction of the covectors is justified by the already proved projection property; lower matrices in (5) need not preserve any block.

In particular any two indices which cannot be separated by these projections at any point have identical pole principal parts for $t_i,t_j$ everywhere. Their difference is constant on the compact curve. Their sets where $t_i=a$ and $t_j=a$ also coincide and are nonempty, so the constant is zero. This cannot hold for distinct initial germs at a generic state. Projections are commuting coordinate maps and there are finitely many indices, so products of the separating projections and complements give every individual projection. Individual surjectivity proves (4).

## 3. Independence of the active rows

Suppose a relation of the functionals in (3) exists with coefficients $\lambda_i(r)$, not all identically zero. From (2),
\[
        \sum_{i\in I_1} \lambda_i\det(P_i,B_m(t_i)l_i)
\]
belongs to a fixed finite-dimensional space of germs over the constants for all variations. In fact $\delta F$ differs from a matrix constant in $r$ by a matrix in $\mathcal V$ because it is constant on the frozen columns. Taking determinants eliminates all $\delta t_i$ and uses this constant matrix for the only possible remainder.

Fix a class $C$ where some $\lambda_i$ is nonzero. Write $K_C=\mathbb C(t_i:i\in C)$. For each class the corresponding partial sum lies in a fixed finite-dimensional space over its $K_C$, generated by the coefficient functions in the pairings. The partial sums for our chosen class must actually lie in a finite-dimensional space **over the constants**. Here are details of the elimination in this generality.

Take $t_*$ from the chosen class. For each other class use a field derivation sending $t_*$ to 1 and killing that other class's field, by independence of the two representatives and algebraicity over them. Its restriction to $K_C$ is the usual meromorphic derivative with respect to $t_*$ by uniqueness in algebraic extensions. Kill the other summands one class at a time by monic operators in those derivations on their finitely many generators as in N161 §5. Each intermediate space stays finite over its own field: the derivative of a coefficient in that field is its derivative with respect to its representative times one fixed germ. Eliminate the constant finite-dimensional remainder as well, using any derivation taking $t_*$ to 1. In a basis for the chosen space over $K_C$, projection to the leading coefficients gives a linear ordinary differential system with identity leading matrix, as in N161. The coefficients now belong to $K_C$; take initial data at an ordinary unramified point on its compact curve. Thus all coordinates in that basis lie in a fixed finite-dimensional space over the constants, with uniformly bounded poles on the curve.

Choose one basis coordinate with a nonzero row in the partial sum. That coordinate has the form
\[
                           \sum_{i\in C} R_i B_m(t_i)l_i               \tag{6}
\]
with fixed two-entry covectors $R_i$ in $K_C$, not all zero. Choose a point where some $t_i$ with $R_i\ne0$ has a pole or takes the value $a$. Among these relevant indices with a pole of $t_i$ or $(a-t_i)^{-1}$ at the point choose one of maximal order $d$, and among those choose $i$ with greatest pole order $p$ of the coefficient row (possibly negative). By (4) take $W$ with $W l_j=0$ for all other $j\in C$, and $Wl_i$ not annihilated by the leading row. Then (6) has pole order exactly $md+p$ for all sufficiently large $m$. The lower matrices have orders at most $(m-1)d+p$ for the tied indices and strictly smaller than $md+p$ for the rest, for large $m$. This contradicts the bounded poles just proved. There can be no relation, proving (3), and hence the theorem.

## What this leaves

This argument uses the common Riemann leg and the strict three-dimensional pole as well as the term $k^2>0$. It does not count coincident projected germs repeatedly. It neither makes a fixed set of continuing lifts available on every terminal tail nor solves the problem of two simultaneously nonregular opposite projections. In particular the rank bound is not an automatic upper bound on the total charge of even marks. It applies also to local input systems with nonconstant projective derivatives arising from more general illuminations; pure-only constraints are still necessary elsewhere. The actual nested question is open.
