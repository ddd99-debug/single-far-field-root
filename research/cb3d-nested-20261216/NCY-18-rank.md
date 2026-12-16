# NCY-18-3. A failure of a terminal rank argument with two full exterior profiles

The two-root closure in NRS-3 applies to a single common singular input. It is tempting to count terminals with several inputs by assigning a distinct input to each successful projected root. Here is a local countertest to such an extension. It uses the exact weighted equation
\[
                 Y_{at}=Q(a,t)Y,\qquad
                 Q(a,t)=\tfrac14(k^2+(a-t)^{-2}),\qquad k>0,
\]
two-component fields, a connected full exterior in $t$, and nonconstant projective pressure directions. It even permits the same given physical entire half-sum $H$ and the odd physical terminal calibration of NCY-18-2. It does **not** realize both profiles by continuation of one physical field from the outside of the inner wall. It is neither a physical match nor a counterexample to uniqueness.

## Statement

Let $K$ be the smooth signed disk of an axis-meeting obstacle with a genuine open analytic entrance. Let $E$ be its exterior and $D$ a sufficiently small round disk in the first inward part of this entrance. Use the actual weighted cosine profile $Z_0$ there and the fixed entire half-sum $H$ of the original pure plane experiment. The center and radius of $D$ may be chosen within the entrance. There are two weighted profiles $Z_1,Z_2$ on $D\times E$, each a single-valued solution, with the following properties.

1. For both $j$, $Z_j-Z_0$ continues locally through every true wall point in the $t$ coordinate for $a\in D$. The corresponding unweighted cosine terms have exterior sign minus. In particular at a nonanalytic off-axis point of that wall, the respective coefficients relative to the active physical kernel are both $1$ up to the common orientation.
2. The three weighted pairs
\[
 Y_i(a,t)=\sqrt{a-t}\,H(a,t)+\ell_{i1} Z_1(a,t)+\ell_{i2} Z_2(a,t),
 \qquad
 (\ell_{ij})=\begin{pmatrix}1&0\\1&2\\1&-2\end{pmatrix}
\]
have simultaneous two-entry zero graphs $t=b_i(a)$ over $D$, in three disjoint relatively compact exterior disks. The square roots are determined in the three disks by local exterior continuation. The graphs and their derivatives are continuous up to the closed disk. The opposite derivatives $P_i=(Y_i)_t(a,b_i(a))$ are nonzero and have nonconstant projective directions. The coefficients at nonanalytic physical $t$ terminals, when applicable, are $1,3,-1$.
3. For a common $T\in E$, every nonzero constant linear combination of the two horizontal traces $Z_1(a,T),Z_2(a,T)$, as a vector, has no through-extension at any point of $\partial D$. In particular all three different opposite limits and all three singular inputs persist along common Brownian futures up to exit from $D$.

This supplies three simultaneous successes with only two independent local singular inputs and the *same odd label*. Even the bound that each success should be assigned a distinct input with nonzero coefficient fails under the local and full-exterior hypotheses above.

## Analytic preparations

Choose $a_0$ strictly inside the entrance and a closed neighborhood there in $K^\circ$. Let $t_1,t_2,t_3,T$ be four distinct points in $E$. We first construct base profiles $\widehat Z_j$ analytic past this neighborhood, differing from $Z_0$ by functions regular through the true wall in $t$. They must impose for the corresponding $\widehat Y_i$ the jets
\[
 \widehat Y_i(a_0,t_i)=0,\qquad (\widehat Y_i)_t(a_0,t_i)=p_i,\qquad
 (\widehat Y_i)_{tt}(a_0,t_i)=q_i,
\]
where $p_1=(1,1)^t,\ p_2=(1,0)^t,\ p_3=(0,1)^t$, and $q_i$ are any vectors with $\det(p_i,q_i)\ne0$.

For this one can take $\widehat Z_2=Z_0$ and add a finite linear combination, with vector coefficients, of the following scalar solutions to $Z_0$ for $\widehat Z_1$:
\[
       U_\beta(a,t)=
       \frac{\sqrt{a-t}}{\sqrt{(a-\beta)(\beta-t)}}
         \cos\left(k\sqrt{(a-\beta)(\beta-t)}\right).
\]
Choose $\beta$ in a small open subdisk of $K^\circ$ away from the neighborhood of $a_0$. These are weighted axial cosine point kernels, here only analytic functions used for a local test. Indeed $(a-\beta)(\beta-t)=\rho^2+(z+i\beta)^2$ in the signed variables, so the equation follows by the radial three-dimensional Helmholtz equation or direct differentiation. As a function of $t$ the two square-root signs cancel on an exterior circuit, and all terms are regular at the true wall. At $a_0$ the nine functionals giving the three jets at the three $t_i$ span the desired data space as $\beta$ varies. A linear relation would continue analytically in $\beta$ toward each $t_i$ on a path missing the finitely many other marked points. The most singular nonzero jet of order $h$ there gives a nonzero multiple of $(\beta-t_i)^{-1/2-h}$, whereas other points are regular and lower derivatives are less singular. This excludes a relation. The first column of $(\ell_{ij})$ is all ones, so the jets can indeed be set as stated.

### Free changes of horizontal trace

For $a,\xi$ near $a_0$ and $t\in E$ let $L(a,t;\xi)$ be the Goursat kernel for horizontal data at $T$ as in N129 §6, thus $L=-\partial_\xi R(a,t;\xi,T)$ in the regular branch. Its cross ratio
\[
                    \frac{(a-\xi)(T-t)}{(a-t)(\xi-T)}
\]
is uniformly small, also in a fixed collar across the wall, since $(T-t)/(a-t)$ stays uniformly bounded there and on $E$. The regular series therefore gives a single-valued kernel throughout this product. For two as yet unknown holomorphic vectors $f_j(a)$ vanishing at $a_0$, set
\[
 Z_j(a,t)=\widehat Z_j(a,t)+ f_j(a)
       +\int_{a_0}^a L(a,t;\xi)f_j(\xi)\,d\xi.                        \tag{1}
\]
Integration by parts in the Riemann formula, or the ordinary Goursat problem with zero vertical initial data at $a_0$, gives the weighted equation. By the kernel at $t=T$ the added horizontal trace is exactly $f_j(a)$. All modifications are regular in $t$ through the true wall. This proves the first property, including the singular calibration by the genuine entrance in $Z_0$.

## Solving three zero equations with one arbitrary graph

Fix closed product disks in variables $(x,t)$ near each $(a_0,t_i)$ and a slightly larger domain of regularity. Use as memory variables
\[
      M_j(x,t)=\int_{a_0}^a L(x,t;\xi) f_j(\xi)\,d\xi.
\]
They belong to the Banach space of continuous vector functions on the union of these products holomorphic in the interiors, with the supremum norm. Evaluation at interior $(a,b_i)$ is jointly holomorphic in the function and the point on smaller product disks by Cauchy's estimates.

Treat $a,b_1,M_1,M_2$ as independent parameters. The equations
\[
      \widehat Y_i(a,b_i)
       +\ell_{i1}\{f_1+M_1(a,b_i)\}
       +\ell_{i2}\{f_2+M_2(a,b_i)\}=0
\]
have six scalar unknowns $f_1,f_2,b_2,b_3$. At $a=a_0,b_i=t_i,f_j=M_j=0$ the derivative in these unknowns has trivial kernel: $\delta f_1=0$ and $\pm2\delta f_2+p_i\delta b_i=0$ for $i=2,3$, with opposite signs. Independence of $p_2,p_3$ forces all the variations to vanish. Thus there are local holomorphic functions $(f_1,f_2,b_2,b_3)=\mathcal B(a,b_1,M)$ solving the equations. The derivatives in $b_1$ at the base point are
\[
 \partial_{b_1} f_1=(-1,-1)^t,\quad
 \partial_{b_1} f_2=(-1/2,1/2)^t,\quad
 \partial_{b_1} b_2=\partial_{b_1} b_3=2.                            \tag{2}
\]
In particular the two vector derivatives stay linearly independent in a small fixed neighborhood.

For $D=\{|a-a_0|<r\}$ let
\[
 b_1(a)=t_1+\epsilon \psi((a-a_0)/r),\qquad
 \psi(z)=z+\delta\sum_{m\ge1}2^{-2m} z^{2^m},\qquad 0<\delta<1/2 .
\]
The series and its derivative converge uniformly on the closed unit disk and $|\psi'|\ge 1-\delta$. It has no holomorphic extension through any boundary point. Indeed at each dyadic root of unity $\zeta$, the second derivative along $s\zeta$ multiplied by $\zeta^2$ has an eventually positive real tail tending unboundedly to infinity as $s\uparrow1$. Such points are dense.

First choose $\epsilon>0$ small, then $r$ small. Solve the Banach-space differential equation
\[
       \frac{dM_j}{da}=L(\cdot,\cdot;a)\, f_j(a,b_1(a),M),
                         \qquad M_j(a_0)=0                             \tag{3}
\]
using $\mathcal B$ for the right side. The solution is holomorphic on $D$ and continuous with its derivative on the closure. Explicitly the integral from the center is a contraction on a small closed ball of holomorphic disk functions continuous to the boundary. Its uniform bound and Lipschitz factor are at most $r$ times fixed local bounds for the right side and its $M$ derivative. This solves (1) and ensures that all states remain in the chosen neighborhood. The derivatives of $b_2,b_3$ are nonzero for $r$ sufficiently small, since their coefficients of $b_1'$ stay near $2$, $|b_1'|\ge\epsilon(1-\delta)/r$, and the other terms are bounded independently of $r$. The determinants of $(Y_i)_t,(Y_i)_{tt}$ stay nonzero by the assigned jets and smallness, with the evaluation disks chosen strictly inside the memory disks. On the zero graph $dP_i/da=(Y_i)_{tt}b_i'$ by the mixed equation, proving nonconstant projective directions. This proves property 2.

## No scalar combination removes the two-input singularity

Suppose $\alpha f_1+\beta f_2$ extends through some boundary point as a vector for $(\alpha,\beta)\ne(0,0)$. At the limiting parameters the two columns in (2) are still independent, so some scalar component of $\alpha f_1+\beta f_2$ has nonzero partial derivative in $b_1$. Prescribe that scalar component by its holomorphic extension. The implicit function theorem gives $b_1$ holomorphically in $a,M$ near the limiting parameters. Substitution in (3) gives a regular holomorphic Banach-space equation there. Starting with the limiting $M$ at the boundary point yields a local holomorphic solution. It agrees with the old one on the inward radius by the integral equation and uniqueness up to the endpoint, then on the overlap by the identity theorem. This would extend $b_1$ through the point, impossible. The two base traces at $T$ are regular there, proving property 3.

The pure incident coefficient and the prescribed physical half-sum have never been adjusted in these formulas. The uncontrolled change is in **which horizontal traces arise from the one physical exterior through a common analytic continuation**. The corrections (1) are freely constructed interior inputs. No propagation from the actual measured column to these new inputs has been proved. This is the specific limitation of the example, and explains why a proof relying solely on the full exterior profile property, local odd calibration and a count of singular inputs would be insufficient.
