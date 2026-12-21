# A fixed level, arbitrarily many paid halvings and a sharp motion scale

## DT1. Physical assertion

We give the argument for either of the following sequences of **finite** anchors. A symbol used below refers to the selected sequence.

* The fixed log-free envelope with the internal reservoir, full isolated doublet and housing obstruction of Z. The envelope is the **same** for all the trajectories here, and it admits no exact matching completion by the housing test.
* The all-jet, analytic open arm and full pressure approximation of U. The envelopes can vary between trajectories. The chamber and the physical experiment at the resonant anchor are the ones in U. This version permits the additional selections in UC and BF when invoked.

At the anchor write $a=\alpha_j\downarrow0$ and $E_1,E_2$ for the real Dirichlet basis before the amplification by $1/a$ (we suppress $j$). Its mass Gram converges to identity. Put $N_k=a^{-1}\partial_\nu E_k$ on the entire exposed face and
$$
      d_j=\bigg(\sum_{k=1}^2\|N_k-g_k\|_2^2\bigg)^{1/2}\to0 .
$$
The two bases and the parameters in the two constructions are not to be identified. Use the impedance of the question with its four powers, keeping a single small positive $\epsilon$ and fixed collar cutoff throughout, or any bounded symmetric impedance prescription with uniform bounds and strictly positive uniform imaginary coercivity, **fixed for each whole trajectory**. These trajectories only move the buried arm. Write
$$
      X_1=\Phi,\qquad X_2=\|U_A|_\Sigma\|_2^2,\qquad
      X_3=\|F_A-F_{MA}\|_{L^2(S^2)}^2 .
$$

There is a fixed $\Phi_*>0$. For every prescribed finite number $n$ and all sufficiently late anchors there is a finite legal starting material at $\Phi=\Phi_*$ and a smooth path of actual materials with **strict decrease of all three $X_l$**, reaching successively
$$
                   \Phi=2^{-k}\Phi_*,\qquad k=1,\ldots,n .
                                                               \tag{DT.1}
$$
Only three fixed, real, smooth reservoir controls in a common safe patch are needed. The starting member and all the levels are on one path for the same actual exterior, unit plane and full Robin prescription. In the symmetric construction take the corresponding symmetric controls. At every point of this descending segment
$$
  X_2\asymp X_3\asymp\Phi,\qquad
   -\dot\Phi\ \ge\ c_m a^{-2}\sqrt\Phi\,
                 \|\dot I\|_{C^m}                              \tag{DT.2}
$$
for every fixed $m$ in the common chart, with constants independent of $j,k$. The movement in level $k$ costs at most $C_m a^2\sqrt{2^{1-k}\Phi_*}$, and the entire length at most $C'_m a^2$. The order of this cost for the first halving, and in fact for each attained halving in the Lipschitz metric, is sharp even among arbitrary bi-Lipschitz room changes fixing the exposed face pointwise: each such change from the corresponding level start to at most half its loss must have
$$
        \|T-\mathrm{Id}\|_{W^{1,\infty}}\ \ge\ c a^2\sqrt{\Phi_{\rm start}} .
                                                               \tag{DT.3}
$$
The graph motion and the inverse and forward maps on the closures can be taken within a uniform multiple of the stated upper costs of identity in Lipschitz norm (the last assertion is about these constructed paths).

More precisely the path from $\Phi_*$ reaches all dyadic levels down to a constant times $d_j^2$. In the full three-dimensional scaled parameter ball below each of the three squared losses is uniformly strictly convex, with a unique local minimum in the ball at parameter distance $O(d_j)$ from the anchor. Their minimizers need not coincide. Thus the three-parameter mechanism cannot simply be iterated towards a zero if its minimum is positive. We give no global existence inference from (DT.2). The quantifier in (DT.1) is arbitrary finite $n$ **before** the choice of a sufficiently late anchor.

## DT2. Uniform control at the exact spectral anchor

Use the physical Helmholtz equation as well as the auxiliary Robin problem. In both cases the field restricted to the room obeys, for $t$ its trace on the exposed face,
$$
            \partial_\nu u=G+Lt .
$$
For the two auxiliary solutions use $G=g_k$, $L=-C$. For the true total use $G=q$ and $L$ the actual outgoing exterior Dirichlet-to-normal map in the same direction, with zero extension of $t$ on the opposite face, restricted back to $\Sigma$. This identity follows by subtraction of $Z$ and the converse by transmission uniqueness, since the trace is continuous with zero opposite-arm data. The field outside the envelope is the sum of $Z$ and the corresponding outgoing correction. For its reflection the complete far field is reflected on the sphere, since $p=e^{iz}$.

The following are the precise inputs to the proof. In either construction the rooms lie inside a fixed or smoothly identified bounded Lipschitz housing, with the buried part available for zero extension into that housing. They have the common exposed collar up to the seam in quadrant coordinates. Smooth face charts and ambient corner identifications converge. The limiting layer $S$ has no Dirichlet eigenvalue one and the separated internal reservoir $\Omega$ has exactly its two-dimensional eigenspace at one. The support and compact interior convergence are those of Z5 or U10, and $E_k$ converge after zero extension to a mass-orthonormal basis there. In particular the energy norms are bounded. The three reserved buried controls are supported in fixed open neighborhoods on the smooth reservoir wall away from the passages. Their symmetric energy-minus-mass splitting derivative in the $E$ basis has a uniformly bounded inverse. Indeed the forms can be differentiated on the fixed supported charts and their integrals converge by the strong frame convergence; the limiting differential is the one selected on the interior reservoir. No other eigenspaces are omitted.

Use $X=\{u\in H^1(Q):u|_I=0\}$. The trace in $H^{1/2}$ with zero extension onto the other exterior face is uniformly bounded by the energy norm, by the fixed collar and the quadrant trace argument. The traces are compact into $L^2$ in the face identifications. We have
$$
 \Re\langle t,Lt\rangle\le C\|t\|_2^2,\qquad
 \Im\langle t,Lt\rangle=
 \begin{cases}
        -\langle t,Ht\rangle &\text{(Robin)},\\
        \|\mathcal F\tilde t\|_2^2/(16\pi^2)&\text{(physical)} .
 \end{cases}                                                    \tag{DT.4}
$$
The pairing conjugates the first argument, $\tilde t$ denotes zero extension and $\mathcal F$ the outgoing boundary-data to far-field operator on the exterior. These are the exterior pairing estimates in Z6 or U11. The exterior form and far-field maps are uniformly bounded and converge on the identified energy trace spaces by the truncated inverse on the fixed or converging exterior. In particular weak trace convergence suffices for weak convergence of the corresponding far fields.

Let $X_0$ be the $L^2$ orthogonal complement in $X$ of $\operatorname{span}\{E_1,E_2\}$. Decompose
$$
                    u=z+a^{-1}\sum_k c_k E_k,\qquad z\in X_0 .
$$
Use the same scaling on test vectors $(w,b)$, with $b\in\mathbb C^2$. The exact pulled weak form at the anchor, linear in the solution and conjugate-linear in the test, is
$$
 \begin{split}
 \mathcal A_0[(z,c);(w,b)]={}&
    B(z,w)-\langle\gamma w,L\gamma z\rangle
       +\langle\gamma w,Nc\rangle +\langle Nb,\gamma z\rangle,\\
 \ell[(w,b)]={}&\langle\gamma w,G\rangle,\\
 B(z,w)={}&\int_Q(\nabla z\cdot\nabla\bar w-z\bar w),\qquad
                 Nc=\sum_k c_k N_k .
 \end{split}                                                    \tag{DT.5}
$$
Both signs of the mixed terms follow from Green's formula with the same normal. No orthogonality of $\gamma z$ is imposed before solving. The equation in $b$ at the anchor imposes precisely $N^*\gamma z=0$.

We claim that $\mathcal A_0$ and its inverse have bounded norms on $X_0\oplus\mathbb C^2$ and the corresponding anti-dual with **uniform** constants. Boundedness follows from the displayed expression. Invertibility member by member also follows directly by undoing the scaling: (DT.4), the compactness of the individual $L^2$ trace and bulk embeddings, and a coercive shift including these two terms give Fredholm index zero. In the homogeneous case the imaginary part and either coercivity or the exterior flux and Rellich give zero trace. The remaining homogeneous equation gives zero derivative too on an open patch and hence zero solution.

To prove uniformity suppose normalized $(z,c)$ of product norm one have residuals tending to zero in the anti-dual. The imaginary part of testing with themselves gives $t=\gamma z\to0$ in $L^2$ for the Robin case. In the physical case pass to the weak limit on the identified exterior trace space, also strong in $L^2$. By (DT.4) its outgoing far field vanishes, so the trace is zero by Rellich and exterior uniqueness. In either case extend $z$ by zero into the housing. Extract a weak energy and strong mass limit. This limit has zero trace on the housing and is supported on the two closed, separated limiting pieces by the support convergence, so it belongs to $H^1_0(S\cup\Omega)$. In particular any bounded-energy mass in the disappearing passages vanishes, by volume convergence and the strong mass compactness on the housing. To see the limiting interior equation, take any smooth compact test $\varphi$ in either piece, available unchanged in the rooms eventually. Write it as $w+\sum \beta_k E_k$, with the coefficients from mass projection. Then $w$ and $b=a\beta$ stay bounded in the indicated norms. The full test in (DT.5) has zero trace and its bulk pairing with the resonant part vanishes, so $B(z,\varphi)\to0$. Thus the limit solves Helmholtz in both pieces, and vanishes by the complete spectra and orthogonality to the limiting doublet. Test (DT.5) with $(z,c)$ again. The real part bound in (DT.4), vanishing mass and $L^2$ trace, and bounded $N,c$ give $z\to0$ in energy. Finally take lifts of two smooth compactly supported patch tests giving invertible pairings with the limiting true pressure vector, as supplied by real independence on an open patch. They have bounded energy. Use the same decomposition into $(w,b)$; their projected parts have zero trace so the $Nc$ term uses the actual lifted tests. The other terms tend to zero, implying $c\to0$. This contradiction proves uniformity.

At the anchor choose $c^0=(1,0),(0,1)$ for the respective Robin inputs and $c^0=(1,i)$ for the true physical input. Substitution of $(0,c^0)$ into (DT.5) has residual norm at most $C d_j$. Thus for these three problems
$$
                \|z(0)\|_{H^1}+|c(0)-c^0|\le C d_j.             \tag{DT.6}
$$
This argument does not assume a bound on the unscaled inverse of the complete chamber.

## DT3. Actual graph coordinates at the resonant scale

Identify $\mathbb R^3$ with the space of real symmetric two-by-two matrices, with the Frobenius norm denoted by $|P|$. Use a linear combination of the three smooth reservoir speeds with bounded coefficients linear in $P$, chosen so the first variation of $B$ on the two real vectors $E_k$ is exactly $P$. Work in normal graph charts at the anchor and extend into the ambient space on the reserved supports. The speeds and all fixed-order derivatives of these extensions are bounded by $C_m|P|$, uniformly in $j$, since the nearby wall patches there have smooth convergence and remain separate from all other geometry. Make the displacement **$a^2$ times** this combination. For $|P|\le r_0$ this is an ambient diffeomorphism with displacement small in every fixed norm, identity on the exterior and near the rim. The reflected change on the other body is made simultaneously. The supports are away from other faces and the plane, so the outer envelope and its connected exterior are unchanged. The geometry stays legal by the ambient extension and the one-room description. The straight lines in $P$ are actual graph paths, including their entire intermediate points.

Pull back the solution and test to the **unchanged** decomposition in (DT.5). The load and boundary form do not move. In the bulk the pulled terms have the Jacobian and metric coefficients of these ambient maps. These coefficients have a convergent power series in $a^2 P$ for parameters in a fixed neighborhood, bounded with all derivatives there. In particular for the scaled weak form,
$$
 \mathcal A_P-\mathcal A_0=
 \begin{pmatrix}
  O(a^2|P|)& O(a|P|)\\
  O(a|P|)& P+O(a^2|P|^2)
 \end{pmatrix}.                                                \tag{DT.7}
$$
The lower right entry means the pairing $b^* P c$ plus the indicated error. The estimates are operator norm bounds. For example in this block the leading term is $a^{-2}a^2$ times the first variation, and the remaining terms are bounded by $C a^{-2}(a^2|P|)^2$. The mixed blocks each carry just one factor $a^{-1}$. Differentiation of these estimates through any fixed order holds by the same coefficient series (a power $|P|^k$ loses at most one degree per derivative until degree zero). This is a calculation at the original spectral basis, with no assumption of continued resonance for $P\ne0$.

By DT2 and Neumann inversion choose $r_0$ fixed sufficiently small. The solutions $(z(P),c(P))$ and their first three derivatives are uniformly bounded there, and obey Taylor estimates with uniform second and third remainder constants. The fixed physical trace is that of $z(P)$ because our pullback is the identity on the test face. In particular the *actual* far-field difference is the bounded real-linear image
$$
                   (1-\mathcal M)\mathcal F\,\widetilde{\gamma z(P)}
$$
for the physical load, with $\mathcal M f(\omega)=f(M\omega)$ and the exterior total $Z$ cancelling by its symmetry. All fields are therefore recomputed at each $P$; only the coordinate system for expressing them has been fixed.

## DT4. Nonvanishing in every direction of the real matrix

Differentiate at $P=0$ in a direction $D$ of unit Frobenius norm. The finite-dimensional row of (DT.5) and (DT.7) yields
$$
         N^*\gamma z'[D]=-D c^0+O(a+d_j).                        \tag{DT.8}
$$
For the first observable use the pair $Y_1(P)$ of traces of the two auxiliary solutions multiplied componentwise by $H^{1/2}$ (positive square root on the face). Then $X_1=\|Y_1\|^2$ by the exact energy law. For $Y_2$ use the physical trace, for $Y_3$ the true far-field difference. They have norms $O(d_j)$ at zero and uniformly bounded derivatives through order three. Moreover
$$
             \|Y_l'(0)[D]\|\ge c>0\qquad(l=1,2,3).                \tag{DT.9}
$$
Indeed for the two Robin columns (DT.8) tests the full real matrix, and the finite test maps and $H^{-1/2}$ (inverse square root) are uniformly bounded. For the physical load, $|D(1,i)^{\mathsf T}|=|D|$ precisely because $D$ is real. This proves the first two bounds.

For the third suppose a subsequence of unit directions makes the far-field derivative tend to zero. The derivative traces, extended by zero, have uniformly bounded $H^{1/2}$ norms, so have weak limits in that space in the face identifications and strong $L^2$ limits. The limiting outgoing field with the limiting trace has zero **antisymmetric** far field. By Rellich and continuation in the limiting connected symmetric exterior it equals its reflection there. Its trace is zero on the opposite open arm, hence is zero everywhere. This contradicts (DT.8) by the bounded $L^2$ norms of the scaled conormals. This proof gets the estimate only on the indicated finite set of parameter directions and uses no lower bound for the general far-field operator.

Since
$$
 D^2 X_l(P)[D,D]=
       2\|Y_l'(P)[D]\|^2+2\Re\langle Y_l(P),Y_l''(P)[D,D]\rangle ,
$$
by shrinking $r_0$ and taking $j$ large, (DT.9) gives uniform lower and upper bounds by fixed positive multiples of $|D|^2$. The gradients at zero are $O(d_j)$. On the closed ball the minimum therefore lies in the interior, is unique, and the strong monotonicity of the gradient puts it within $C d_j$ of zero. This proves the joint strict-convexity assertions separately for each loss. The variables here are the three actual controls only.

## DT5. Levels, cost and sharpness

Fix a unit $D$, for instance $\mathrm{Id}/\sqrt2$. Along $P=sD$, for $C_0 d_j\le s\le r_0$ and $C_0$ large, we have
$$
           c s\le dX_l/ds\le C s,\qquad
           c s^2\le X_l\le C s^2                               \tag{DT.10}
$$
by integrating the Hessian bounds starting at zero, using $X_l(0)=O(d_j^2)$ and the initial gradient bound. Choose $\Phi_*$ fixed below the uniform lower bound at $r_0$ and above zero. When $j$ is large the intermediate value theorem gives a unique start on this interval. Take $s$ decreasing to $C_0d_j$. Every level between a fixed multiple of $d_j^2$ and $\Phi_*$ is reached continuously. The motion has $C^m$ speed bounded by $C_m a^2$ per unit $s$ in the same reservoir graph coordinates, including in a fixed smooth ambient extension. This proves (DT.1)–(DT.2) and the length bounds. The straight motions remain in a uniform graph radius on their supports. On a dyadic interval the bounds of (DT.10) show explicitly that the slope estimate has the size required in (9) with $m_{k,r}\ge c_r a^{-2}\sqrt{2^{-k}\Phi_*}$ at its lower end. The corresponding finite sum is bounded by $C_r a^2$ independently of the number of retained levels.

For (DT.3) compose a Lipschitz change of size $\epsilon$ from a reached level start with the corresponding graph map from the anchor. For $\epsilon<1/4$ the additional change of the bulk coefficients in the anchor coordinates is at most $C\epsilon$ almost everywhere, by the chain rule and uniform Jacobian bounds. The boundary pairing and load are unchanged because the change fixes $\Sigma$ pointwise. Thus all additional blocks together have norm at most $C\epsilon/a^2$ on the scaled space. This estimate uses only the bounded norms of the original frame and the ambient extension, with no requirement that the additional change respect the supports of the controls. For $\epsilon\le c_0 a^2$ with small fixed $c_0$, the uniform inverse persists and the change of $Y_1$ has norm at most $C\epsilon/a^2$. A halving requires a change at least $(1-1/\sqrt2)\sqrt{\Phi_{\rm start}}$ by the reverse triangle inequality. For larger $\epsilon$ the claimed lower bound is automatic after decreasing the constant. This proves the sharpness assertion.

The construction therefore allows actual speed and actual error estimates at arbitrarily many successive levels at extremely low cost in one chart. It does not provide a single anchor reaching infinitely many levels. In the fixed-envelope sequence, at the interior minimum for $X_1$ in these parameters the physical error remains positive by housing, so the four-power theorem still gives an **additional** compactly supported buried direction with strict descent for its prescribed impedance. That additional direction is outside the three-parameter tangent space. Neither the strict convexity in the selected chart nor the slope estimate on this interval pays for its repetition below the remaining error.
