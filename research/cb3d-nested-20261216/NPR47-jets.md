# NPR47-05. Uniform height-jet budget from a family of inverse histories

Use NPR47-04 on a positive zero-reverse-price family of directed marked prefixes with a fixed first disagreement order $m$. Work over a common projected final $c$ path and take the infinite eligible inverse list as in N371. Assume the earlier low levels are $\le S$ on every prefix. All comparisons of two histories use their genuine common final segment. Group the tests by countable ordinary sign and anchor choices, and always normalize the term on the common $G$ to one. For each earlier support retain the original notation $u_i,a_i,A_i$ from NPR47-04 for penultimate low, initial low and initial ordinary mark. A common nonvanishing pressure coordinate can be obtained by choosing, if necessary, a generic fixed linear combination from a countable list for a finite pair.

The following conclusions suffice for the estimates of the first disagreement. The chosen controls on the finite diagram require no uniform bounds over all inverse histories.

* For $m=1$ the derivative estimates of NPR47-03 apply directly.
* If the ordinary pressure directions of two selected members are independent as germs, all $G^{(j)}$ for $j<m$ are regular state evaluations on their pair and $|G^{(m)}|\le e^{C D(N)}$ on the terminal path.
* If the entire eligible list has collinear ordinary pressures as germs and $m=2$, some eligible member has $|R_2|\le e^{C D(N)}$ there.
* If the entire list has collinear pressures and $m\ge3$, at least one eligible member has $\lambda$ regular as a state and $G'$ regular as a state on a finite supporting diagram. In particular $|G''|\le e^{C D(N)}$. If $m\ge6$ also $G''$ is regular there and $|G'''|\le e^{C D(N)}$.

Here regularity means bounded analytic state formulas on fixed late buffers, not through continuation at an endpoint. The estimates are on all sufficiently late times. Whenever a finite diagram is selected so that the two initial marked projected germs must differ, discard repeated starts at the outset by the fixed finite forward degree bound. This leaves an infinite list of distinct eligible inverse edges with distinct marked initial germs. Its different opposite physical germs at $c$ have distinct a.s. terminal positions.

## Proof

On a pair, the two paths and their common final vertex give the regular system of N347 as in N371. Each intrinsic scalar function of $c$ that is represented by a regular state evaluation therefore has derivative bounded in modulus by $e^{CD(N)}$ on the path, by §1 of NPR47-03. Indeed the remaining bracket of its variation is bounded by the sum of the deterministic-coefficient physical clock bounds. The same argument applies to finitely many derivatives in succession once they are known to be regular evaluations. It will also be convenient to use the following immediate version: the derivative envelope holds on relative disks of radius $c_0 S$ in $Y$ about all sufficiently late path points for some fixed $c_0>0$. Otherwise the connected superlevel and ordinary conditional probability argument of NPR47-03 §1, now applied directly to the derivative holomorphic in $Y$, contradicts the pointwise bound on the actual projected future. Enlarge the exponential constant before using the argument. On the protected relative disks, the immersion from the physical $c$ variable has scale $S e^{\pm C D(N)}$ by Koebe and (2) of NPR47-02. Cauchy thus gives the higher derivative bounds
\[
             |G^{(j+l)}(c)|\le S^{-l}e^{C_lD(N)}                   \tag{1}
\]
once the indicated pathwise envelope at order $j$ holds. These statements use only intrinsic single-variable functions.

For independent pressures, $R_j=0$ on two germs for $1\le j<m$. Its top derivative uses the row $(-p^2/p^1,1)$ on $G^{(j)}$, by (2) of NPR47-04. All lower terms use only lower derivatives and regular state values. The two rows are independent, so solve successively, using that nonzero finite regular pivots have nonzero terminal values. This proves the second conclusion.

Now let $m\ge2$ and take all ordinary pressures collinear. Write $P_i=G'+E_i=\lambda_i p_i$. The quantities $E_i$ and the $p_i$ are regular state evaluations. Suppose first there is a pair with $E_i-E_j=\gamma p_i\not\equiv0$. The scalar $\gamma$ is regular, with nonzero limit. As in NPR47-01 (3),
\[
       L\,dc+I\,dG=p_i\,d\gamma+\gamma p_{2i}\,dA_i .
\]
Take determinant with $p_i$, and in the term involving $dG$ use $G'=\lambda_i p_i-E_i$. This gives $dA_i=\Theta\,dc$ with $\Theta$ regular because $\det(p_i,p_{2i})$ is nonzero. In particular
\[
      P_{2i}\,dc=p_i\,d\lambda_i+\lambda_i p_{2i}\,dA_i
\]
shows that $R_2$ on member $i$ equals
$\lambda_i(\Theta-\lambda_i)(-p_i^2/p_i^1,1)\,p_{2i}$.
Here $\lambda_i$ is bounded by $e^{C D(N)}$ from the actual $G'$ estimate. This suffices at $m=2$. For $m\ge3$, (4) of NPR47-04 gives $\lambda_i=\Theta$, and hence $G'=\lambda_i p_i-E_i$ is regular too.

If instead all $E_i$ agree identically, take a pair for which
$I=J_c(u_i)-J_c(u_j)$ is not identically zero. Such a pair exists among three distinct opposite arguments: the rational primitive of NPR47-01 has degree two. Thus (3) of that note gives $G'=-L/I$ regularly. The control of $G''$ follows, giving the order-two bound in this case as well. For $m\ge3$ the ratio $\lambda_i$ is now regular for either history.

Finally when $m\ge6$, the first two zeros of $J$ in NPR47-04 give
\[
        \dot\lambda=\lambda\big(U(c-u)-\lambda U(A-a)\big)
\]
at the selected member. If $c-u$ is constant the differential of $c$ is already controlled by $du$, giving the desired height comparison without this assertion. We can and do exclude those trivial controls here. $A-a$ cannot be constant by the mark nonextension. The displayed right side is a regular state evaluation. The second-order agreement $P_2=\lambda^2p_2+\dot\lambda p$ solves for $G''$ regularly by (2) of NPR47-04. This gives the last bound. Thus the difficult collinear case only requires (1) at order $j=2$ for $m=4,5$, and at $j=3$ for $m=6$.
