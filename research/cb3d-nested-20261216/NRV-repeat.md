# NRV-1. A terminal count with repeated opposite germs

This is a local result for the exact meridian PDE with $k>0$. It uses the regular-leg, chart, clock and countable restart hypotheses of N161 §§1,2 and N163. In particular a common $T$ and a **single** singular projected variable $a$ are required. A simultaneous singularity at the opposite endpoint is outside the theorem.

Partition any finite list of root histories into groups $g$ by equality of their opposite germs $b_g(a)$. All projected root coordinates are nonconstant. Each history carries the two scalar entries of its full weighted field, in the fixed branches of the chart. For all scalar entries at once write
\[
 Y_g(a,t)=L_g F(a)+M_g(a,t),\qquad
 M_g(x,t)=H_g(x,t)+\int_{a_0}^a K(x,t;s)L_g F(s)\,ds,
 \qquad Y_g(a,b_g(a))=0.                                      \tag{1}
\]
Here $Y_g$ is a column of scalar histories, $L_g$ a constant matrix, $F$ a column of scalar inputs, $K=-\partial_s R$ the regular common Riemann kernel of N161, and $H_g$ regular through the terminal polydisk. All entries solve $Y_{at}=VY$ with $V=(k^2+(a-t)^{-2})/4$. The two-entry hypotheses of N161 imply every group contains a nonzero field. We do not identify histories having the same value at one point.

Let $d_g$ be the dimension over the constants of the span of the **scalar two-variable germs** in group $g$. Suppose in every group at least one of $b_g$ and $L_g F$ does not extend regularly through the projected terminal point, with continuation understood on the given tail. Then, almost surely on the stated terminal events, every nonempty subfamily of such groups satisfies
\[
                  \boxed{\sum_g(d_g-1)\le m-1},                   \tag{2}
\]
where $m$ is the rank of the combined scalar rows. In the N163 two-entry model $F$ in (1) is obtained by listing the two entries of each input column. For endpoint coefficients $l_i$ acting in both entries this gives $m=2\operatorname{rank}\{l_i\}$. More generally, when the possible coefficients are two-by-two matrices on each label, $r$ different inputs still give $m\le2r$.

## Choosing rows and identifying the slice rank

One can first retain just a scalar basis of the field germs in each group, and use the smaller resulting row rank in (2). Indeed if $Y$ is deleted by a constant linear relation, the same combination $f$ of the input entries satisfies
\[
                    f(a)+\int_{a_0}^a K(a,t_0;s) f(s)\,ds
                         =\text{regular}
\]
for one fixed local $t_0$ in the common chart of the group. It follows by the ordinary local Volterra series on a small disk through the limit that $f$ extends. To restart, put the lower endpoint at an ordinary point on the final tail, absorbing the earlier fixed integral into the regular remainder. The disk may be taken small enough for the straight segment series, which continues uniquely along the tail. Thus deleting the dependent rows preserves the extension test. Only finitely many possible subsets need be tested, no random constants are used in the choice of charts, and a scalar basis can be selected as a subset.

Now the $d_g$ entries in a group are linearly independent as functions of $t$ on a generic fixed $a$ slice over the complex constants. For otherwise Taylor minors in $t$ would give a nonzero space of meromorphic coefficient rows $q(a)$ satisfying $qY_g=0$. Taking the mixed derivative gives $q'Y_{g,t}=0$. Integration in $t$ and the common zero at $b_g(a)$ give $q'Y_g=0$. A meromorphic basis of this relation space normalized to the identity on pivot coordinates must therefore have zero derivative, by vanishing there of the differentiated rows. This contradicts the chosen scalar independence. All these rank tests use ordinary points of the actual starting germ.

## Directions and transported variations

Suppose some family violates (2), choosing one minimal by groups. Restrict the input to $m$ independent scalar coordinates so the stacked $L_g$ have zero common kernel. This is just a constant row-space restriction. For root differentiation use N161 §2 in the form
\[
             L_g\, dF+C_g\,da+P_g\,db_g=0,\quad
             dM_g(x,t)=K(x,t;a)L_gF\,da,\qquad P_g=Y_{g,t}(a,b_g).
\]
Here $P_g$ is a nonzero vector germ. Otherwise $Y_g=0$ and both derivatives vanish on a noncharacteristic root arc, contrary to local Cauchy uniqueness. Choosing $m$ independent rows determines $dF$ from $da,db_g$ and gives the same bounded linear stopped system as in N161. The limit, polarity and finite-pivot argument there applies, with the countable scalar problem constants and minors taken before any generic orbit is chosen. If all velocities are determined, the holomorphic ordinary differential system extends every input and $b_g$, contrary to the terminal hypothesis.

Otherwise choose directions $L,D$ as in N163 §1 with $La=0$, $Da=1$, $L$ nonzero, annihilating the identities of the state germ. Write $A=LF\ne0$. On the flow of $L$ from a generic original point write $t_g=b_g(r)$, where $r$ is flow time. Groups with $Lb_g\equiv0$ on the original germ are frozen and others active. The active list is nonempty by the stacked row rank and $P_g\ne0$. As in N161 §4, the memory is fixed, and
\[
 {\cal W}=\operatorname{span}_{\mathbb C}\{F(r)-F(0)\},\qquad
 L_g(F(r)-F(0))=-Y_g(a,t_g(r))
\]
with the right side taken in the initial slice. For each active group the slice rank therefore gives $L_g{\cal W}=\mathbb C^{d_g}$. Here $t_g'(0)\ne0$ at the generic point. Distinct projected germs give distinct starting values after avoiding their isolated collisions.

The transported brackets of N161 §4, constructed from $\operatorname{ad}_L^j D$ and then repeated brackets with $D$, now yield for every $W\in{\cal W}$ and $n\ge1$
\[
 L_g\delta F+P_g\delta t_g+ L_g B_n(t_g)=0,\qquad
 B_n(t)=k_n(t)W+\sum_{h<n} k_h(t)W_{nh}.                           \tag{3}
\]
Every $W_{nh}$ is constant along the flow, $k_n=-\partial_s^nR(a,t;s,T)|_{s=a}$. This follows componentwise because the same scalar kernel multiplies every input, and the whole orbit is obtained by pushing one initial bracket vector through a memory-preserving flow. On frozen groups $\delta t_g$ is constant by applying that initial vector to $L^j b_g=0$ for all $j\ge1$. Thus $L_g\delta F$ there is constant in $r$ for each variation. No control of its magnitude with $n$ is used.

## Simultaneous freedom and counting

For each algebraic dependence class $C$ among the active $t_g$ the map
\[
             {\cal W}\longrightarrow\bigoplus_{g\in C}\mathbb C^{d_g},
                        \qquad W\longmapsto(L_g W)_{g\in C}             \tag{4}
\]
is onto. For precision, apply N163 §2 with the block $L_g W$ in place of $Wl_i$. Given a constant annihilator $p=(p_g)$ of the image, the relation $\sum p_gL_gF(r)=\text{constant}$ is varied by the initial brackets using a basis given by finite Taylor minors. Likewise vary one minimal polynomial relating each $t_g$ to a representative of its class. Subtract the orbit velocity times a meromorphic scalar from the variations to keep the representative fixed. Each $\delta t_g$ in this class then ranges in a fixed finite-dimensional space over the constants by differentiation of the polynomial, and the variations of the annihilator coefficients are constants. Consequently
\[
                           \sum_{g\in C}p_g L_g B_n(t_g)
\]
lies in a fixed finite-dimensional space over the constants and has bounded pole orders on the compact curve of the class. The principal-part separation of N163 §2 depends only on the scalars $p_gL_gW$ and the two leading coefficients of $k_n$ in N161 (7). It is unchanged for arbitrary block dimensions. Specifically, at maximal pole order $d$ of $t_g$ or $(a-t_g)^{-1}$, the first $d$ Laurent terms at order $nd$ see only the leading vector $W$. The two types separate by their different factorial rates. Exponential-polynomial independence separates leading coefficients and then the remaining polar parts by successive spectral projections. Thus projection onto each set of common principal parts preserves the image. Two inseparable functions would have constant difference and the same nonempty preimage of $a$, forcing equality. This proves individual block invariance and then (4) by the slice rank.

Let $m_0$ denote the rank of the frozen rows and $V_0$ their common kernel. For each active group take a meromorphic basis $q_{gj}(r)$ of the $d_g-1$ rows annihilating $P_g(r)$. All the rows $q_{gj}L_g$ restricted to $V_0$ are independent over the meromorphic field of the orbit. Indeed a relation gives rows $R_g(r)$, not all zero, with $R_gP_g=0$ and $\sum R_gL_g|_{V_0}=0$. Equation (3) puts $\sum R_g L_g B_n(t_g)$ in a fixed finite-dimensional space over the constants, because $\delta F$ is constant modulo $V_0$. For a chosen class with a nonzero row, use N163 §3 to eliminate the other classes and the constant finite-dimensional remainder. In detail the classes have pairwise algebraically independent representatives, so a derivation can be chosen to differentiate the selected representative and kill one other field. Monic operators eliminate successively the finite sets of coefficient functions over the other fields. The selected space over its own field then has coordinates satisfying a homogeneous differential system with identity leading matrix. Thus, in each basis coordinate over that field, the resulting class sum has bounded pole orders by the ordinary-point initial data argument.

Choose a coordinate with some nonzero algebraic row. At a pole of an involved $t_g$ or $(a-t_g)^{-1}$ choose maximal pole order $d$ among indices with a nonzero row, breaking ties by maximal row order $p$. By (4) choose $W$ giving zero on all other groups of this class and a nonzero pairing with the leading row at the selected group. This basis coordinate of the sum has pole order $nd+p$ for large $n$, since every lower $W_{nh}$ uses only $h\le n-1$. This contradicts bounded poles and proves independence.

The nonzero $A(r)$ lies in $V_0$ and is annihilated by all these active rows. Hence $\sum_{\rm active}(d_g-1)\le m-m_0-1$. The frozen groups contribute at most $m_0$ by minimality, including the empty case. This contradicts the assumed violation and proves (2).

## Scope

Two scalar entries of one physical history are independent by continuation back to the opposite pure planes. A repeated group with $s$ histories is therefore charged at least $s$ units in (2) whenever its scalar field span has dimension at least $s+1$. Measuring a span does not count a copy of the same field twice, even if two topological states realizing it are distinct. The proof uses the actual $k^2$ and radial pole in $V$, but by itself also applies to local systems with mixed incidence and no special influx. It is not a strict nesting verdict.
