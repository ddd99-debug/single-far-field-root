# N-ER. Directional limits of the complete physical-to-effective substitution

Research lemma, unverified. It rules out a continuous choice of the buried source across **all** outward perturbations at a resonant putative match. The nonresonant law identifies a strict local minimum of a scalar response. Neither result rules out the match itself.

## Data and exact substitutions

Assume the original nested match, writing $U$ for the true total on the exterior of $A$, $p=e^{ikd\cdot x}$, $q=\partial_{\nu_A}U$, and $q_B$ for the outer physical pressure. Thus $U=0$ on both walls. Normals point out of material. Let
\[
 \Phi_k(x)=e^{ik|x|}/(4\pi|x|),\qquad V_B=\Phi_k*(q_B\,dS_B).
\]
Then $V_B=p$ inside $B$ and $V_B=p-U$ outside it, by the normal-derivative jump and outgoing uniqueness, including at material resonances.

Keep $B$, its actual incident wave, and all exterior observations fixed. Take any smooth real $h>0$ on $\partial A$ and the outward graph $x_t=x+t h(x)\nu_A(x)$, enclosing $C_t$, for $t>0$ small. These are legal inner comparison geometries by a tubular diffeomorphism, with $A\Subset C_t\Subset B$. This construction uses **no** inward extension of the true $U$. Axially invariant $h$ may be used throughout the axial setup.

For sufficiently small positive $t$ the Dirichlet interior problem
\[
 (-\Delta-k^2)u_t=0\quad\text{in }C_t,\qquad u_t|_{\partial C_t}=U|_{\partial C_t}
\]
is uniquely solvable. Put
\[
 q_t^*=\partial_{\nu_{C_t}}U-\partial_{\nu_{C_t}}u_t,\qquad
 V_t=\Phi_k*(q_t^*\,dS_{C_t}),\qquad W_t=V_B-V_t .
\]
Then $V_t=p-u_t$ in $C_t$ and $V_t=p-U$ outside $C_t$. This follows by gluing the two displayed fields, which agree in trace and have outer minus inner derivative $-q_t^*$. The outside field is genuinely outgoing. Any other single layer with the same exterior far field agrees in the exterior of $C_t$ by Rellich and connectedness, then also inside by nonresonance. Thus the load $q_t^*$ is forced. In particular $W_t$ is compactly supported, equals $U$ on $B\setminus\overline{C_t}$, and equals $u_t$ in $C_t$. Define
\[
 E_t=\int_{\mathbb R^3}(|\nabla W_t|^2-k^2|W_t|^2),\qquad X_t=\int_{\mathbb R^3}|W_t|^2.
\]
At the actual match take the true pressure on $A$, so $W_0=0$ in $A$, $E_0=0$ and $X_0=\int_{B\setminus\bar A}|U|^2$.

## Full interior eigenspace and directional law

Let $e=(e_1,\ldots,e_m)$ be an orthonormal row of real interior Dirichlet eigenfunctions on $A$ at $k^2$, $\psi=\partial_{\nu_A} e$. Take the whole eigenspace and allow $m=0$. Define
\[
 G_h=\int_{\partial A} h\,\psi^*\psi,\quad
 b_h=\int_{\partial A} h\,\psi^*q,\quad
 c_h=G_h^{-1} b_h,\quad r_h=q-\psi c_h ,
\]
with empty-space terms zero. Then, in smooth norms after pullback by the normal deformation,
\[
 u_t=e c_h+O(t),\qquad q_t^*=r_h+O(t).
\]
In particular
\[
 \lim_{t\downarrow0}\frac{E_t}{t}
       =-\min_{c\in\mathbb C^m}\int_{\partial A}h\,|q-\psi c|^2
       =-\int_{\partial A}h|r_h|^2<0,\qquad
 \lim_{t\downarrow0}X_t=X_0+\|c_h\|^2.                         \tag{1}
\]
If $m>0$, the pressure limits depend on $h$, the mass limits also depend on $h$, and the energy derivative is a convex positively homogeneous function of $h$ which is **not linear** even on the positive cone. No choice of buried null density at $A$ gives continuity of the unique nearby effective pressures or their full-space masses for all outward approaches.

If $m=0$, let $w_h$ be the interior Helmholtz solution on $A$ with boundary data $hq$. Then
\[
 X_t=X_0+t^2\int_A |w_h|^2+O(t^3),\qquad
 \int_{\mathbb R^3}\Im(\overline W_t\nabla W_t)
      =t^2\int_A\Im(\overline w_h\nabla w_h)+O(t^3).            \tag{2}
\]
The quadratic mass increment is strictly positive for every such direction. A vanishing scalar full-space work and momentum as in N27 at the original point do not supply these shape laws.

## Proof of the limiting fields

Choose a smooth diffeomorphism equal to the specified boundary motion by extending the vector field in a fixed collar and using $x\mapsto x+t X(x)$. After pullback the interior Dirichlet operator acts on functions with fixed zero boundary values and depends smoothly on $t$. Pullback may use the plain composition for the equation $L_t=(-\Delta_{C_t}-k^2)$, writing the orthogonal splitting into $\ker L_0$ and its complement using the fixed volume at $t=0$.

For the finite block one has
\[
 \langle e_i,L'_0 e_j\rangle_{L^2(A)}
       =-\int_{\partial A}\overline{\psi_i}\,h\psi_j.
\]
Indeed the Eulerian derivative of the transported $e_j$ is $-X\cdot\nabla e_j$, with trace $-h\psi_j$. Differentiating the pullback of its equation gives $L_0(-X\cdot\nabla e_j)$ at zero, because the undifferentiated equation vanishes. Green's formula yields the displayed matrix. Its negative is positive definite by the positivity of $h$ and zero Cauchy uniqueness for any eigenfunction with vanishing pressure. On the complementary zero-trace space the operator is invertible to the complementary data space by the Dirichlet spectral decomposition and elliptic regularity. Work from $H^{l+2}\cap H^1_0$ to $H^l$, with any sufficiently large integer $l$. The two cross blocks are $O(t)$ and the complementary block remains invertible, so the Schur complement is $-tG_h+O(t^2)$. This proves nonresonance for all sufficiently small positive $t$ and the simple-pole inverse estimate without requiring simple eigenvalues.

The transported boundary value is $t hq+O(t^2)$ by one-sided smoothness. Lift it into $A$ as $t Z+O(t^2)$ with $Z|_{\partial A}=hq$, and solve for the zero-trace remainder. The finite projection of the right-hand side is $-t b_h+O(t^2)$ by Green, and eliminating the complementary component adds only $O(t^2)$. Therefore the finite component is $G_h^{-1}b_h+O(t)$ and the complement is $O(t)$. Taking arbitrary finite $l$ proves the claimed smooth estimates and the pressure limit. With no zero block, direct differentiation gives $u_t=t w_h+O(t^2)$.

In the axial case a positive invariant $h$ leaves the entire decomposition equivariant. Since $q$ is invariant, the unique minimizing eigenfunction is invariant, so only the fixed subspace contributes to $c_h$ as an eigenfunction. The use of all modes in the nonresonance proof is still necessary. If the fixed subspace is zero but $m>0$ globally, then **within the invariant directions** the no-pole expansion (2) applies using the invariant interior inverse. The nonlinear conclusions about invariant perturbations below require an actual invariant resonance.

## Proof of the response and its strictness

The distributional equation of $W_t$ and its zero outer trace give exactly
\[
 E_t=-\int_{\partial C_t}\overline U\,q_t^* .
\]
The boundary expansion, normal convergence, and $\int h\psi^*r_h=0$ give the energy formula in (1). If $q=\psi c$, then the outward single layer of $q$ vanishes outside $A$, since it equals the zero extension of $e c$ by the derivative jump. This would give $U=p$ there, impossible on the true inner wall. Thus $r_h$ is not identically zero. The mass limit follows by the interior convergence and the vanishing volume of the collar.

For (2) the omitted collar has mass $O(t^3)$ because $U=O(\mathrm{distance})$. Its momentum is also $O(t^3)$ since the term linear in distance in $\bar U\nabla U$ is real. The original shell momentum is zero by Green against $x_j U$ and taking the imaginary part, using both true zero traces. Insert the first-order interior expansion to obtain (2), with $w_h$ nonzero since $hq$ is not identically zero.

Finally fix one $h>0$ at a resonance. There is a point $y$ with $r_h(y)\ne0$ and $\psi(y)\ne0$. Otherwise on an open set of nonzero residual all eigenpressures vanish, contradicting Cauchy uniqueness. Approximate the measure $h\,dS+\tau\delta_y$, $\tau>0$, by smooth positive weights. Its Gram matrix remains invertible, and by the rank-one inverse formula the limiting coefficient becomes
\[
 c_h+
  \frac{\tau}{1+\tau\psi(y)G_h^{-1}\psi(y)^*}
              G_h^{-1}\psi(y)^* r_h(y).
\]
This vector varies along a nonconstant real line segment, so its squared norm cannot be constant. Thus both limits vary already among smooth positive weights by approximation. Cauchy uniqueness makes $c\mapsto\psi c$ injective. For invariant perturbations and nonzero invariant eigenspace, repeat this argument on the fixed subspace with a rotation average of the point mass, choosing $y$ off the axis. All involved invariant values are constant along its orbit. The minimum in (1) is concave in $h$ as the infimum of linear functions, and is strictly superadditive for any two weights with different unique minimizers. This proves the asserted nonlinearity.

## Scope

A buried null source at the exact inner wall changes $W_0$ in $A$ by an arbitrary eigenfunction. Its compact work and its total momentum still vanish, but the possible choice at $t=0$ cannot remove the differing mass limits in (1). A single specially chosen path, or a simultaneous change of the outer field, is not covered by the discontinuity assertion. In particular it does not forbid an exact isolated match. The proof works also for a mixed incident wave with nonvanishing true scattering after replacing $p$ by that very wave in the interior. It does not separate pure incidence from R998.
