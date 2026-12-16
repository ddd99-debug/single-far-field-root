# NIC32-2. Two evanescent transmission rates and a compulsory point singularity for moving double cavities

This is a conditional obstruction to an inverse construction for the original fixed single plane. It does not assume the second-eigenvalue hypothesis of NIC32-1. It is a result about a particular type of candidate sequence, not a compactness assumption on arbitrary pairs. All the physical fields in the matching hypothesis use $p=e^{ikz}$ exactly and the outgoing three-dimensional Sommerfeld condition. Axisymmetric integrals are in the physical measure, with $2\pi\rho$ on radial integrals.

## Setting and result

Use a variant of N225 with an exact two-dimensional real axial shell eigenspace $E_j$ at the prescribed $k^2$. The lower cavity tends to the cylinder $Q$ of N225 and its two normalized real modes tend to the displayed cylinder pair there. The upper room tends to $O=D\setminus\bar C$, where $C\Subset D$ are fixed smooth axial bodies meeting the axis, $O$ is connected and $k^2$ is absent from the axial Dirichlet spectrum of $O$. It may lie above arbitrarily many lower levels of $O$. The actual outer obstacle is $B_j$, converging to $D$ by inclusions between parallel bodies as in NIC32-1. The outer coat can also move, tending to $C$. Specifically, in addition to the fixed mouth geometry below, use the zero-extension compactness conditions of N225 for the shell and for the upper room with the tube cut near the lower opening. Every compact set in the corresponding limiting fluid is eventually fluid and compact subsets of omitted open material off the tube line are eventually omitted. Use a common ambient ball. For the cut upper room the limit is just $O$. These conditions, in particular smooth variations with these set limits, suffice for the operator convergence argument of N225, including the tuning there with the indicated rounding.

A straight axial tube of radius $\epsilon=\epsilon_j\downarrow0$ joins poles of the two rooms separated by a fixed vertical distance $L>0$, with the lower pole at height zero in these local coordinates. At either mouth use the coordinate $z'$ from the pole toward the tube (upward at the lower mouth, downward at the upper). The sealed chamber near that point lies in $z'<h_j(\rho)$ with $h_j$ smooth radial, $h_j(0)=0$ and smooth convergence on a fixed neighborhood. For the lower mouth take $h_j=0$ as on the cylinder lid. The upper pole in the limit is denoted $P\in\partial C$.

Here are precise admissible open mouths. At unit scale take the union of the lower half-space and a vertical tube of unit radius through a round hole, smoothing the corner *outward into the omitted material*, preserving the entire open half-space. Use a fixed rotationally symmetric smooth rounded model $\mathcal M$ with wall in $Z=0$ for $r\ge b$ for some $1<b<2$, wall $r=1$ for $Z\ge 2$, and opening at $Z=0$ equal to $r<b$. Its meridian profile joins the flat part to the cylinder by one smooth monotone arc. Scale this model by $\epsilon$ and use the chart
\[
  \rho=\epsilon r,\qquad
  z'=\epsilon Z+\eta(Z)h_j(\epsilon r),
\]
with smooth $\eta=1$ for $Z\le0$, $\eta=0$ for $Z\ge1$. On the part with $Z>0$ this is a diffeomorphism for small $\epsilon$, since $r$ is bounded there and $h_j(\epsilon r)=O(\epsilon^2)$. Continue by the ordinary sealed chart on the chamber side. Either fixed rounding may be used independently at each end. The $O(\epsilon)$ rounding leaves the compactness proof of N225 unchanged. There is an exact tube between the two sections at $z'=3\epsilon$. Its length is $\ell=L-6\epsilon$. All material walls, including the rounded joins, have the actual Dirichlet condition.

For a smooth real axial function $\phi$ supported in a fixed collar of $\partial D$ away from $C$, let $w_\phi$ solve the real Dirichlet problem in $O$ with data $\phi$ on the outer surface, zero on $\partial C$, at this $k$. At the upper pole, in the sealed wall chart, put
\[
 -\sqrt{1+(h'(\rho))^2}\,\partial_{\nu_O}w_\phi
    =c_0(\phi)+c_2(\phi)\rho^2+O(\rho^4)
       \quad\text{on }\partial C .
\]
Here $\nu_O$ points out of the room. The two real functionals $c_0,c_2$ are independent. The smooth real functions $b_0,b_2$ on $\partial D$ representing these functionals against surface measure are outer normal traces of the two corresponding boundary derivatives of the Dirichlet Green function, up to the choice of a common sign.

We prove the following necessary condition for **actual matches** along any infinite subsequence:
\[
 \operatorname{span}_{\mathbb R}\{\Re q_D,\Im q_D\}
       =\operatorname{span}_{\mathbb R}\{b_0,b_2\}.                    \tag{1}
\]
In particular the actual pure total for $D$ must continue through the outer wall to $O$, vanish on $\partial C\setminus\{P\}$, and have a **nonremovable singularity at $P$**. Its two real projections span precisely the two indicated Green derivatives inside $O$. Any smooth continuation to the whole closed room, or even an $H^1$ continuation in the room, excludes such a sequence. All these statements concern full functions on the wall.

There are also exact orders for the singular values of the real map $(a,b)\mapsto a\Re U_{A_j}+b\Im U_{A_j}$ from $\mathbb R^2$ into $E_j$ with the physical shell $L^2$ norm. They are, in increasing order and up to fixed two-sided positive factors,
\[
       \epsilon^{-3}e^{a_1L/\epsilon},\qquad
       \epsilon^{-7}e^{a_2L/\epsilon},                              \tag{2}
\]
where $a_1<a_2<a_3<\cdots$ are the positive zeros of $J_0$. Thus the nearly perfect *normalized* projections in N225 are compatible only with very different costs in the two actual real directions if a match exists.

## 1. A nonsingular local transmission matrix

On the infinite rounded model $\mathcal M$ let $W_m$ for $m=0,1$ be the unique homogeneous Dirichlet finite-energy solution of
\[
   \int_{\mathcal M} \nabla W_m\cdot\nabla v
      =\int_{Z=0,\ r<b} r^{2m}v\,dA.                                \tag{3}
\]
Use the closure of compact smooth functions in the gradient norm after zero extension. Existence and uniqueness follow from the three-dimensional Sobolev inequality, the local trace inequality on a fixed disk and Hilbert space representation. In the tube the transverse basis is $\psi_n(r)$, the real orthonormal radial Dirichlet eigenfunctions in the unit disk proportional to $J_0(a_nr)$, with $\psi_1>0$ in the disk. Define the two-by-two matrix $M$ by
\[
       M_{n,m}=\int_{r<1}\psi_n(r)W_m(r,3)\,dA,\qquad n=1,2,\quad m=0,1 .
\]
Its first entry $M_{1,0}$ is strictly positive. The negative-part test proves $W_0\ge0$, and the source in (3) is nonzero. If the function vanished in the upper tube, its zero trace at the joining disk and harmonicity in the lower half-space with zero Dirichlet data and finite energy would force vanishing there too. The strong maximum principle now gives the assertion in the tube.

We claim $\det M\ne0$. Suppose a nonzero real linear combination with coefficients $A,B$ has both coefficients in the first two transverse modes zero. On $Z<0$ add to $AW_0+BW_1$ the harmonic polynomial
\[
                H=-AZ+B(-Zr^2+\tfrac23 Z^3),
\]
extended by zero above the plane. The jump in the weak equation from $H$ is $-(A+Br^2)$ on the opening. The resulting function $F$ is harmonic in all of $\mathcal M$, is zero on the material wall, and is nonzero by its polynomial behavior toward the chamber. Its harmonic correction in the lower half-space is $O(1/R)$ with first derivatives $O(1/R^2)$ as $R=\sqrt{r^2+Z^2}\to\infty$ there. Indeed outside a fixed ball the correction extends oddly across the plane, is in $L^6$ and harmonic there. Local harmonic estimates on large annuli first give decay to zero, after which the ordinary exterior harmonic expansion, or comparison against $1/R$ and the derivative estimates, gives the stated bounds.

On a large lower hemisphere the function therefore has at most two connected sign intervals in the meridian. To see this including the equator, divide by the appropriate power of $R$. The leading odd spherical harmonic is proportional to $P_1$ if $B=0$ and $P_3$ otherwise. Its zeros, including the one on the equator, are simple in the angular variable and the correction is small in $C^1$ with zero trace there. The pole is nonzero. In the tube $F$ is the decaying expansion in $\psi_n e^{-a_n(Z-3)}$. Some coefficient must be nonzero by unique continuation. If the first nonzero one has index $N\ge3$, at large heights $F$ has at least three alternating sign bands in radius, and each band stays separate throughout the further tube. In fact after division by the leading exponential, convergence to the nonzero multiple of $\psi_N$ holds in $C^1$ on the entire transverse radius, by the exponential gap and polynomial derivative bounds for disk eigenfunctions (or interior and lateral boundary estimates on unit tube slabs). All positive radial zeros are simple including the boundary zero, the axis value is nonzero, and the interior zero graphs at those heights are smooth and disjoint.

For completeness, truncate the lower end at the chosen large hemisphere. Each sign component of this truncated domain with the tube still infinite must meet a strictly same-signed point of the hemisphere in its closure. Otherwise the function on it has zero boundary values and decays uniformly at the tube end, contradicting the maximum principle on finite truncations. Here contact at a strictly same-signed point gives a sign path ending there, by continuity and local connectedness of its open sign neighborhood. Work in the meridian, with paths perturbed away from the regular axis. Cut the tube at a large transverse disk. Paths from a signed interval of this disk back to the hemisphere can be taken below the cut, except at the starting point. Any excursions above the cut enter and return in the same signed interval by the separated graphs just proved. One can replace them by arcs just below that interval, or first take piecewise smooth paths transverse to the cut with finitely many crossings. Thus if the disk has three alternating signs, the first and third can be joined through their common sign interval at the hemisphere, just inside it. The middle sign connects to an opposite-signed point of that hemisphere. These arcs must cross in the meridian disk, which is impossible. If the hemisphere has a single sign the contradiction is already immediate. This proves the claim about $M$. It uses no unproved sign regularity of a finite-frequency cavity.

## 2. A uniform local expansion from a sealed chamber

We record how (3) enters the actual Helmholtz problem. Near either mouth take a fixed small chart half-ball on the sealed room side and continue into the tube to a transverse cap at a small fixed distance $\tau<L/3$. The entire local set lies in a ball with first Dirichlet eigenvalue greater than $2k^2$ by taking the local radius and $\tau$ small. All local zero-boundary auxiliary problems are therefore uniformly coercive. Let $v_j$ be a real Helmholtz solution of uniformly bounded $H^1$ norm near this region, zero at its true material wall. At the lower mouth use any unit vector of $E_j$. The upper-mouth uses are specified below.

In the sealed chart half-ball let $v_j^0$ solve the equation with the same data on the outer half-spherical cut and zero on the sealed wall. These data have a uniformly bounded extension: cut off $v_j$ to a neighborhood of the outer cut away from the aperture, where the actual boundary already agrees with the seal. Coercivity bounds $v_j^0$ in $H^1$. On a smaller sealed neighborhood all derivatives are bounded by the ordinary local boundary estimates with the smoothly converging charts. In particular the source on the removed lid has, uniformly,
\[
 -\sqrt{1+(h'_j)^2}\,\partial_{\nu_{\rm sealed}}v_j^0(\rho,h_j(\rho))
       =d_{0,j}+d_{2,j}\rho^2+O(\rho^4).                             \tag{4}
\]
Subtract $v_j^0$ extended by zero across the lid. Integration by parts gives a source equal to (4) against horizontal disk measure, since the unsealed disk has radius $b\epsilon$. At the far cap in this local problem there is also the trace of $v_j$. Its effect at $z'=3\epsilon$ is exponentially small. Indeed expand that cap trace in the physical orthonormal transverse basis $\psi_{n,\epsilon}=\epsilon^{-1}\psi_n(\rho/\epsilon)$ and extend each term toward the mouth by
\[
           e^{-\gamma_n(\tau-z')},\qquad
           \gamma_n=\sqrt{a_n^2/\epsilon^2-k^2}.
\]
Multiply by a fixed smooth cutoff zero below $\tau/3$ and one above $2\tau/3$. The residual in the equation is $O(e^{-c/\epsilon})$ in $L^2$ for some $c>0$, by Parseval, the uniform $L^2$ cap trace bound and the exponential gap to the cutoff region. The trace bound follows by the one-dimensional trace inequality on a slab of fixed length inside the straight tube, using zero extension transversely. Each individual lifting is in $H^1$ at the cap by the actual interior and lateral regularity there. Coercivity for the residual and a rescaled local trace inequality absorb polynomial losses in the exponent.

For the source alone, scale lengths by $\epsilon$ and divide the function by $\epsilon$. The energy equation then has right side given by (4) at $\rho=\epsilon r$ against the unit opening measure and the potential term $-\epsilon^2 k^2$. The energy norms of these scaled inverses are bounded uniformly by coercivity and the fixed disk trace estimate used for (3), including the smoothly flattened chart if the lid is curved. For a fixed input $1$ or $r^2$ the scaled transverse trace coefficients at height $3$ converge to those of (3). Here are details of the limiting step. Extend by zero in scaled physical coordinates. The gradient bounds and Sobolev inequality give weak compactness in the homogeneous energy space and local $L^2$ compactness. On each compact set the described charts converge with derivatives to the model chart, so any limit vanishes off $\mathcal M$ and has zero trace on its wall. It is in the Dirichlet energy closure there by radial cutoffs using the $L^6$ bound and local smooth-boundary density. Testing with compact interior smooth functions passes to (3), since the graph sources converge against such tests and the potential vanishes locally. Uniqueness gives convergence for the entire sequence. Local trace compactness at the fixed section, by a slab trace inequality and local $L^2$ convergence with bounded gradients, gives the claimed coefficient convergence.

Let $F_j(v_j)$ denote the vector of physical trace coefficients on that section, ordered by the radial transverse modes. With $[\,\cdot\,]_{12}$ denoting the first two entries, this proves
\[
 \begin{split}
  [F_j(v_j)]_{12}
      &=\epsilon^2 M_j
           \binom{d_{0,j}}{\epsilon^2 d_{2,j}}+O(\epsilon^6),\\
  \|F_j(v_j)\|_{\ell^2}&\le C\epsilon^2,\qquad M_j\longrightarrow M .
 \end{split}                                                         \tag{5}
\]
The factor $\epsilon^2$ includes both the function scaling and the $L^2$ disk scaling. The error uses the uniform bound on the scaled inverse applied to the $O(\epsilon^4)$ Taylor remainder. Crucially, **$M_j$ is the exact same matrix for every input on that side**, obtained by solving the scaled problems on the finite local set with right sides $1$ and $r^2$. Replacing $M_j$ by its limit inside the leading term without a rate would not give the needed second coefficient.

For the lower chamber the pair $d_{0,j},d_{2,j}$ on a convergent real orthonormal basis of $E_j$ converges to the two Taylor coefficients of the sealed cylinder modes. Indeed on the fixed outer local cut the normalized eigenfunctions converge to the cylinder functions by the compactness of N225 and the local estimates away from the bore. Thus their sealed solutions converge with their near-pole derivatives. For the normalized $f_i$ of N225 these two columns are nonzero multiples of $(1,-a_i^2/(4R_Q^2))^{\mathsf T}$, by the $J_0$ expansion at zero, where $R_Q$ is the cylinder radius. They are independent. Hence the two-by-two matrix $F$ formed by the first two trace rows on the basis has determinant comparable in absolute value to $\epsilon^6$, norm $O(\epsilon^2)$ and inverse norm $O(\epsilon^{-4})$. Its first row has norm comparable to $\epsilon^2$ by $M_{1,0}>0$.

## 3. The upper chamber and its two independent functionals

Cut the upper room, with the tube attached, at the **lower** transverse section $z=3\epsilon$. Solve there for $w_{j,\phi}$ with trace $\phi$ at $\partial B_j$, zero on the remaining walls and the artificial cap. These problems are uniquely solvable in the axial sector for all late $j$ and the solutions are uniformly bounded in $H^1$. To see this, subtract the fixed lifting $\phi$ supported near the outer wall. The inverse Dirichlet Laplacians of the cut rooms converge in norm after zero extension to the inverse on $O$ by the compactness argument of N225. In particular $k^2$ stays separated from that Dirichlet spectrum. The spectral theorem and the Dirichlet energy identity give a uniform bound for the homogeneous-boundary solutions with the resulting bounded volume forcing. Local convergence in the upper room and smooth convergence away from the mouth on the fixed local cut follow from the weak limit equation and local estimates. The sealed solutions in that chart therefore recover precisely $w_\phi$ near $P$ in the limit.

Denote by $H_j(\phi)$ the coefficients of $w_{j,\phi}$ at the **upper** transverse section $z=L-3\epsilon$. Apply (5), now with the upper-mouth matrix $M_j^{+}$:
\[
 [H_j(\phi)]_{12}=\epsilon^2 M_j^{+}
       \binom{c_{0,j}(\phi)}{\epsilon^2 c_{2,j}(\phi)}+O_\phi(\epsilon^6),
 \qquad c_{m,j}(\phi)\longrightarrow c_m(\phi)\quad(m=0,2).          \tag{6}
\]
The full coefficient vector has norm $O_\phi(\epsilon^2)$. The upper and lower model matrices need not agree.

For the independence assertion, use the Dirichlet Green operator on $O$ restricted to axisymmetric functions. If the non-axial spectrum also contains $k^2$, the restriction means precisely the inverse on the axial sector; one may take the ordinary reduced inverse on the orthogonal complement of the full kernel and angularly average it. All pairings here are axial. Apply the two pressure jets defining $c_0,c_2$ in the first variable of this kernel at $P$. The resulting real functions $K_0,K_2$ in the second variable solve the homogeneous equation in $O$ and vanish at both walls away from $P$. Indeed the kernel projection terms in the equation have zero axial average. Smoothness off the pole up to the other boundary follows by local elliptic regularity. Green's formula gives $b_m=-\partial_{\nu_D}K_m$ for the convention $-\Delta-k^2$; changing the common sign does not affect (1). In detail, one can first represent $w_\phi$ by subtracting the smooth lifting supported near $\partial D$ and applying the inverse to its volume residual. Taking the jets at $P$ then only involves a kernel smooth on the support of the lifting. Integrating by parts gives exactly the stated boundary functional.

If a linear combination of $c_0,c_2$ vanished for every $\phi$, the corresponding combination of the $K_m$ would have both zero traces on $\partial D$ and hence would vanish identically in $O$. That would force the same pressure jet combination to vanish on the inverse images of all compactly supported smooth axial volume loads. These images in fact realize a dense set of pairs of pressure jets. To check this, prescribe any smooth axial inward normal coefficient on a small patch near $P$ of $\partial C$, with arbitrary constant and quadratic Taylor coefficients there. Construct a smooth zero-boundary function in the inward collar whose normal Taylor coefficients begin with that coefficient and whose residual under $-\Delta-k^2$ vanishes to order at least six on the wall. This is done recursively by canceling successive derivatives of the residual, since the highest new normal derivative has coefficient $-1$ in normal coordinates. Use smooth cutoffs away from the wall and the edge of the patch. The surface weight in the definition of the jets is smooth and nonzero, so the two prescribed jets are arbitrary. Cut the residual off at distance $\delta$ from the wall; as $\delta\to0$ these compact smooth loads converge to it in $H^4$, since each cutoff derivative of order $l$ costs at most $C\delta^{-l}$ and the residual vanishes to the stated order. By fixed smooth-boundary regularity their axial Dirichlet inverses converge in $H^6$ and hence in $C^3$. This proves independence.

Choose two real tests $\phi_1,\phi_2$ making the matrix of $(c_0,c_2)$ invertible. The two columns $[H_j(\phi_i)]_{12}$ form a matrix $H$ with determinant comparable in magnitude to $\epsilon^6$, norm $O(\epsilon^2)$, first row norm comparable to $\epsilon^2$, and inverse norm $O(\epsilon^{-4})$.

## 4. The exact tube identity retains every transverse mode

For $v\in E_j$ define $\mathcal P_j(v,\phi)=\int_{\partial B_j}\phi\,\partial_{\nu_{B_j}}v\,dS$, with the derivative taken from the shell. On the cut upper room use Green's identity with $w_{j,\phi}$. The only other contribution is on the lower artificial cap, where $w_{j,\phi}$ is zero. In the straight tube each coefficient of $w_{j,\phi}$ equals its upper value times $\sinh(\gamma_n(z-3\epsilon))/\sinh(\gamma_n\ell)$. Thus, with the outward normal on the lower cap equal to $-e_z$,
\[
  \mathcal P_j(v,\phi)=-\sum_{n\ge1}
       \frac{\gamma_n}{\sinh(\gamma_n\ell)}
               F_{j,n}(v)H_{j,n}(\phi).                              \tag{7}
\]
This also follows by first cutting a positive distance above the lower section and taking the limit in the transverse expansion. No assumption on the reflected tube field of $v$ is made. In particular both growing and decaying parts of $v$ are included in its actual section trace.

Put $\delta_n=\gamma_n/\sinh(\gamma_n\ell)$ and $\mathcal D=\operatorname{diag}(\delta_1,\delta_2)$. Since $\ell=L-6\epsilon$, each fixed $\delta_n$ is comparable to $\epsilon^{-1}e^{-a_n L/\epsilon}$, and the sequence decreases in $n$. The discarded part of (7) after the first two entries is bounded by $C_\phi\epsilon^4\delta_3\|v\|_{L^2}$ by (5) and (6). For the two chosen tests, the entire pressure pairing matrix on the orthonormal basis is therefore
\[
                  -H^{\mathsf T}\mathcal D F+O(\epsilon^4\delta_3).
                                                                         \tag{8}
\]
The leading matrix has largest singular value comparable to $\epsilon^4\delta_1$, because its rank-one first term has this norm and the second term is $O(\epsilon^4\delta_2)$. Its determinant has magnitude comparable to $\epsilon^{12}\delta_1\delta_2$. The smaller singular value is comparable to $\epsilon^8\delta_2$. The full remainder is smaller than the latter by an exponentially vanishing factor. Hence (8) has those same two singular orders. This is a two-sided estimate for two linear measurements of the actual conormal map. The next argument does not restrict the measurements to those two.

## 5. Passage to the actual complete pressure

Suppose now that the exact prescribed-plane match holds at each index of a subsequence. For either real projection $v_j$ of the actual total on the shell, the pressure pairing equals that of the corresponding projection of the actual exterior pressure $q_{B_j}$. For every fixed $\phi$ it converges to that of $q_D$ by the zero-extension argument of NIC32-1, with no uniform wall derivatives required. Inverting (8) on the two distinguished tests first gives
\[
                 \|v_j\|_{L^2}\le C\epsilon^{-8}\delta_2^{-1}.         \tag{9}
\]
It follows that the entire $n\ge3$ tail of (7) tends to zero for **every** fixed test. Even after the possible amplification in (9) no part of that tail survives.

Write $b_j=\mathcal D[F_j(v_j)]_{12}$. The two tests and the inverse bound for $H$ imply $\|b_j\|\le C\epsilon^{-4}$. By (6) and (7) the full functional therefore satisfies
\[
  \mathcal P_j(v_j,\phi)
     =\lambda_{0,j}c_{0,j}(\phi)+\lambda_{2,j}c_{2,j}(\phi)+o_\phi(1),
 \quad
 (\lambda_{0,j},\lambda_{2,j})
       =-\epsilon^2 b_j^{\mathsf T} M_j^+\operatorname{diag}(1,\epsilon^2).
\]
The remainder here is valid even under arbitrary cancellation of the first coefficient. The two tests again show that the two $\lambda$'s converge, since their $c$-matrix converges to an invertible one. Thus the limiting full real pressure functional is in the span of $c_0,c_2$. This applies to both projections with the very same real pair of functionals.

The two actual real pressures on $D$ are independent. Otherwise one real projection of $U_D$ would have zero Cauchy data at the wall and vanish throughout the exterior. At infinity this would force a nonzero real projection of $e^{ikz}$ to tend uniformly to zero, which is impossible. This uses the true incident amplitude and the decaying outgoing scattered field. Since all the functions are axial, equality for all smooth axial tests is equality on the full wall. This proves (1). In particular the limiting two-by-two pressure pairing matrix of the physical real projections on the two chosen tests is invertible. Composing its converging approximations with the inverse of (8) gives (2).

The interior Green derivative combinations with these two traces on $\partial D$ vanish there, so matching the pressure gives continuation of the true field by gluing the Cauchy data. They are zero on $\partial C$ away from $P$. No nontrivial one can be in $H^1(O)$, since it would have zero trace almost everywhere on the complete boundary, and would then be a Dirichlet eigenfunction of the nonresonant axial room or zero. Thus the singularity is compulsory. For example, two such limiting constructions with the same $D,C$ and different aperture poles cannot both occur: their continued physical fields agree on $O$ by Cauchy uniqueness, and at either pole the other continuation is smooth. More generally, a smooth continuation of the actual $U_D$ across any one candidate pole from that room is enough to exclude the corresponding sequence.

## What the test does and does not imply

The nonremovability test uses only the exact conormal and does not require a deformation of an unknown physical match. It strictly distinguishes a prospective true sequence from the small, far-field-vanishing normalized extensions in N225. It would also apply to a mixed plane with smooth Herglotz addition if its true exterior pressure were inserted in (1), since the two real components remain independent at infinity. There is no claim that either (1) or the rates themselves detect the absence of that addition. In particular R998 is not ruled out. Neither the growth in (2) nor the two point-supported boundary jets contradicts a priori single-frequency physics. To rule out the remaining construction by this route would require excluding (1) for arbitrary true $D,C$ or proving an independent incompatibility of the whole sequence. Even that exclusion would still concern this cavity mechanism only.
