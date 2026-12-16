# NFL34-3. Positive absorbed tests cannot localize to a true wall, even modulo arbitrary finite-order free terms

This is a negative result about a proposed physical bridge, not a solution of N. It uses the actual smooth walls, not a finite-dimensional model of them. The attempted bridge is to preserve the sign of the imaginary-parameter Gram in NFL34-1, or of the double factors in NFL34-2, while using linear combinations to concentrate the tests on the actual vanishing walls. Even allowing arbitrary fixed-order homogeneous corrections, a nonzero wall form cannot occur this way. A finite number of negative directions has a precise rank limitation.

## Tests and their exchange form

Work on the interior of the real quadrant of NFL34-1. Put
\[
 L=A_x+A_v=\partial_x x\partial_x+\partial_v v\partial_v
                                +\frac{k^2}4(x+v).
\]
The physical meridional wall arcs off the axis are smooth embedded disjoint curves there, and $L$ is elliptic and formally selfadjoint for $dx\,dv$. Use any open set $O$ in this quadrant and the portions $\Sigma$ of either or both true walls in $O$. In particular $O$ may contain a whole toroidal meridian. Work on tests $\mathscr D=C_c^\infty(O)$ with conjugation on the first argument of pairings. For a Hermitian form $B$ on these tests define the Hermitian exchange form
\[
            D_B(f,g)=\frac{B(f,Lg)-B(Lf,g)}{ik}.                   \tag{1}
\]
There is no boundary condition on tests at $\Sigma$. These are full projections of the zero-extended fields, before wall restriction.

For example let $M_j(f;v)=\int\phi_j(x)f(x,v)\,dx$ and integrate $M(f;v)^* C M(g;v)$ in $v$ for a constant finite Hermitian matrix $C$. Integration by parts and $A_x\phi_j=ik(j+1/2)\phi_j$ show that (1) is that same quadratic pairing with the matrix
\[
                         [(j+l+1)C_{jl}]_{j,l}.                   \tag{2}
\]
The transverse $A_v$ terms cancel. Thus if (2) is positive semidefinite then $D_B\ge0$. This is exactly the sign condition obtained by combining the crossed pressure identities (4) of NFL34-1 on the actual fields. For the joint moments $M_{jl}(f)=\iint\phi_j(x)\phi_l(v)f\,dx\,dv$, the same formula holds with multiplier $(j+l+1)+(a+b+1)$ on the entry indexed by $(j,l),(a,b)$. Both orientations, positive sums and limits are included. Real separated spectral components can also be admitted whenever the resulting exchange form keeps the asserted sign. If the matrix depends on the transverse variable, derivatives of it remain in (1), and dropping those terms would not verify the sign.

Fix any nonnegative integer $m$. The regular plane, its conjugate and all other same-frequency free Helmholtz solutions after axial reduction are annihilated by $L$ in $O$. More generally, for any distribution $u$ with $L^m u=0$, its pairing with $f=L^m g$, $g\in\mathscr D$, vanishes. This includes all fixed finite-order generalized solutions with this annihilator, without limiting their number. We allow test convergence or the exchange sign to be asserted only on
\[
                            \mathscr D_m=L^m\mathscr D .
\]
This space is invariant under $L$. For $m=0$ use all tests. We also allow passing to any larger test space containing $\mathscr D_m$ on which the necessary assertions hold.

## Nonlocal wall forms

Let $T f=f|_\Sigma$ and let $b$ be a Hermitian sesquilinear form on the compact smooth wall tests. It can use arbitrary off-diagonal kernels on one or both walls, including couplings between them. Suppose $B_n$ are Hermitian forms such that
\[
  B_n(f,g)\ \longrightarrow\ b(Tf,Tg)\qquad(f,g\in\mathscr D_m).    \tag{3}
\]
Thus terms pairing against the indicated homogeneous distributions may be added freely if they disappear on these tests. Pointwise convergence on each pair suffices, in particular distributional convergence of the two-point kernels suffices. If the maximal dimension of a strictly negative subspace of $D_{B_n}$ on $\mathscr D_m$ is at most $R<\infty$ for all $n$, then
\[
                             \operatorname{rank} b\le R .         \tag{4}
\]
Specifically, if every $D_{B_n}$ is nonnegative, then $b=0$. This includes the proposed rank-one wall test $b(h,h)=|\int_\Sigma \bar q h\,dS|^2$ for any nonzero actual pressure on an open arc, as well as local wall norms. It neither assumes nonvanishing of $q$ everywhere nor imposes a sign on it.

Here is the proof. For compactly supported smooth data on the indicated arcs one can prescribe $Tf$ and $T(Lf)$ independently with $f\in\mathscr D_m$. In a smooth collar with a normal variable $s$, the highest pure normal term in $L$ is $a\partial_s^2$, $a>0$. The coefficient of $\partial_s^{2m}$ in $L^m$ is $a^m$ and all remaining terms have fewer normal derivatives. Set the earlier normal jets of $g$ to zero, solve for $\partial_s^{2m}g$ to prescribe $Tf$, where $f=L^m g$, then solve for $\partial_s^{2m+2}g$ to prescribe $T(Lf)$, choosing the intervening jet freely. All jets are smooth and compactly supported. A finite Taylor polynomial in $s$ multiplied by a smooth cutoff realizes them. One may work in a tubular neighborhood of the compact data, or sum finitely many chart constructions by a partition of the data. More generally this proves that every finite normal jet of $f$ can be prescribed by a triangular recursion.

On a finite wall subspace where $b$ has nonsingular matrix of size $r$, diagonalize it with diagonal entries $\epsilon_i=\pm1$ by congruence. For the corresponding basis vectors $h_i$ choose $f_i\in\mathscr D_m$ with
\[
                T f_i=h_i,\qquad T(L f_i)=-ik\,\epsilon_i h_i .
\]
Then (1) and (3) imply $D_{B_n}(f_i,f_j)\to -2\delta_{ij}$. For large $n$ this gives a strictly negative $r$-dimensional space, hence $r\le R$. Every finite lower bound on the rank of a Hermitian form occurs on a finite nonsingular subspace: take finitely many independent rows, finitely many columns witnessing independence, and diagonalize on their joint span. This proves (4), also for indefinite $b$. For a positive wall norm there are arbitrarily large such negative blocks. A finite number of exceptional directions cannot account for them.

## Higher wall derivatives

In the nonnegative case the same obstruction holds for arbitrary finite normal jets. Write $J_s f$ for the vector of normal derivatives through order $s$, in fixed collar coordinates, and replace (3) by $B_n(f,g)\to b(J_s f,J_s g)$ for a Hermitian form on wall jets. Tangential derivatives and any surface weights can be included in $b$. The limiting exchange form on $\mathscr D_m$ is nonnegative by (1). If $J_s f=0$, its diagonal entry at $f$ is zero. Cauchy-Schwarz for a nonnegative form then gives
\[
                         b(J_s(Lf),J_s g)=0
                 \qquad (g\in\mathscr D_m,\ J_s f=0).
\]
For $s\ge1$, the two top components of $J_s(Lf)$ can be prescribed arbitrarily while all earlier entries are zero. Indeed the free jets of $f$ of orders $s+1,s+2$ enter them triangularly with nonzero leading coefficients. For $s=0$ the single component is arbitrary. Since $J_s g$ ranges over all smooth compact wall jets, the top rows and by Hermitian symmetry the top columns vanish. Descending by two orders proves $b=0$.

The same obstruction applies in the original three-dimensional variables for the exchange generator $\Delta+k^2$ with its ordinary volume measure, by the identical collar argument. For the parabolic argument it is sufficient to work on all open arcs off the axis. In particular no nonzero smooth surface density on a complete physical wall, including an axis-hitting wall, can be the limiting weight in a local positive wall norm of the indicated type. The calculation in the quadrant alone does not assert a result about point distributions supported solely on the collapsed axial endpoints.

## Consequences and limitations

The obstruction uses the *true exchange form* on arbitrary compact tests. In particular it is valid if one first quotients out the entire free family of plane waves, not only the prescribed atom, since these corrections vanish on $\mathscr D_m$ for $m\ge1$. It blocks a nonnegative Gram localization at the walls before using any special finite-dimensional cancellation in an actual solution.

It does not show that the exchange form on the actual pair alone must become negative. Positivity proved only on a solution-dependent proper subspace, convergence only on those solutions, uncanceled bulk terms and sign-changing angular combinations are outside its hypotheses. The homogeneous correction hypothesis is for free distributions killed by a fixed power of $L$, not for zero extensions having actual wall sources. Thus it is not legitimate to infer from this obstruction that the two physical residuals in NFL34-2 can coexist, or that they cannot.
