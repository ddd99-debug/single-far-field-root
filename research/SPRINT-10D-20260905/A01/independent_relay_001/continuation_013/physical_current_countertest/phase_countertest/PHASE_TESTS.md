# Adversarial phase/current tests

RH_MODE=RETHLAS_ONLY. These arguments test the proposed current obstruction. The explicit ball and torus fields below are auxiliary eigenfields, not physical plane-wave scattering fields.

## 1. The precise lifting criterion

Let V be a connected open set and U∈C²(V;C) be nowhere zero. Define

\[
\alpha=\operatorname{Im}\frac{dU}{U},\qquad
J=\operatorname{Im}(\overline U\nabla U)=|U|^2\alpha^\sharp.
\]

Locally U=ρe^{iθ}, so α=dθ and dα=0. On every closed piecewise smooth loop γ,

\[
\int_\gamma\alpha=2\pi\,\operatorname{wind}(U\circ\gamma,0)\in2\pi\mathbb Z.
\]

A global real lift θ exists precisely when every such integral is zero. Indeed, the integral of α from a fixed base point defines θ independent of the chosen path exactly under that condition; differentiating shows Ue^{-iθ}/|U| is constant. Thus single-valued U does not imply single-valued θ. Simple connectivity is sufficient only after all zeros of U have been removed from consideration.

If (Δ+k²)U=0, then div J=Im(∇\overline U·∇U+\overline UΔU)=0.

## 2. A genuine global phase lift forces constant phase in a smooth chamber

Assume Ω⊂R³ is bounded, connected, with C² boundary; U∈C²(\overline Ω) solves (Δ+k²)U=0, U=0 on ∂Ω, and U≠0 in Ω. Assume explicitly that U/|U| has a global C¹ real lift θ in Ω. Then θ is constant.

To prove this without assuming θ bounded near the boundary, let χ_ε be a smooth interior cutoff, zero at distance less than ε from ∂Ω, equal to one at distance greater than 2ε, with |∇χ_ε|≤C/ε. Choose a smooth bounded nondecreasing truncation T_N, with |T_N|≤N+1 and T_N'>0 on (-N,N). The compactly supported function χ_εT_N(θ) can be tested against div J=0, giving

\[
\int_\Omega\chi_\varepsilon T_N'(\theta)|U|^2|\nabla\theta|^2
=-\int_\Omega T_N(\theta)J\cdot\nabla\chi_\varepsilon.
\]

Smooth Dirichlet regularity gives |U|≤C dist(·,∂Ω) and bounded ∇U, so |J|≤C dist(·,∂Ω). The boundary layer has volume O(ε); the right-hand side is O_N(ε). Also |U|²|∇θ|²≤|∇U|², so dominated convergence applies to the left side. It follows that ∇θ=0 wherever |θ|<N. Letting N increase proves constancy everywhere. The proof works for disconnected boundary; connectedness of Ω is all that is used for the final constancy.

The earlier native-memory version gives a Lipschitz/H¹₀ variant using the Hardy inequality. The present smooth proof is self-contained and avoids importing that extra theorem.

This does not prove the original endpoint: the physical assumptions do not yet supply the global phase lift on an unknown chamber.

## 3. Explicit analytic ball pair: interior vortex and recurrent current

Let

\[
j_1(t)=\frac{\sin t}{t^2}-\frac{\cos t}{t}.
\]

Let b be its first positive zero. Since sin t-t cos t has derivative t sin t, it is positive on (0,π], and it decreases from π to -1 on [π,3π/2]. Thus b∈(π,3π/2) exists uniquely in that interval and j_1>0 on (0,b). Put R=b/k and

\[
F(r)=\frac{j_1(kr)}r,\quad F(0)=k/3,\qquad
U(x,y,z)=F(\sqrt{x^2+y^2+z^2})(x+i y).
\]

The even power series of F at zero makes U entire real analytic. Direct differentiation gives F''+4F'/r+k²F=0; hence

\[
(\Delta+k^2)U=0,\qquad U|_{\partial B_R}=0.
\]

Re U=Fx and Im U=Fy are real-linearly independent eigenfunctions with exactly the same spherical Dirichlet boundary. Their current is

\[
J=F(r)^2(-y,x,0),\quad \operatorname{div}J=0,
\quad J|_{\partial B_R}=0.
\]

At every interior point off the z axis this is a nonzero azimuthal field. Its trajectories are circles, and each circle has phase period 2π. The z axis is the common interior zero set. This explicitly falsifies the purely local implication from single-valued field plus zero boundary current to no circulation or global real phase.

It is not a physical counterexample: this entire U is O(1/r) at infinity. Its continuation cannot equal e^{ikx·d}+an outgoing O(1/r) field, whose modulus tends to one. In particular replacing the incident plane wave by this eigenfield would change the target.

## 4. Smooth solid torus: no interior zeros but nontrivial phase

Fix 0<b<R₀ and let Q={(ρ,z):(ρ-R₀)²+z²<b²}. Revolve Q about the z axis to obtain the bounded smooth solid torus T. For any integer m≠0 consider on Q the weighted Dirichlet Rayleigh quotient

\[
\mathcal R_m(f)=\frac{\int_Q(|\nabla f|^2+m^2\rho^{-2}|f|^2)\rho\,d\rho dz}
 {\int_Q|f|^2\rho\,d\rho dz}.
\]

Because ρ is bounded above and below by positive constants, the direct method and compact H¹₀(Q)→L²(Q) embedding give a minimizing eigenfunction. Replacing it by its absolute value does not increase the quotient. Its Euler equation is

\[
\left(-\partial_{\rho\rho}-\rho^{-1}\partial_\rho-\partial_{zz}
+m^2\rho^{-2}\right)f=\lambda f,
\quad f|_{\partial Q}=0.
\]

The strong maximum principle/Harnack inequality for this smooth uniformly elliptic equation gives f>0 in Q; elliptic boundary regularity gives smoothness up to ∂Q. The Hopf lemma gives ∂νf<0 on ∂Q. These standard facts apply because Q is a disk, its boundary is smooth, the leading matrix is the identity, and the lower-order coefficients are smooth and bounded on \overline Q. The eigenvalue λ is positive by the quotient.

In cylindrical coordinates define W=f(ρ,z)e^{imφ}. The cylindrical Laplacian gives (Δ+λ)W=0 in T and W=0 on ∂T. But W has no interior zeros, and

\[
J_W=\frac{m f^2}{\rho}e_\phi,
\quad \int_{\text{longitude}}\operatorname{Im}(dW/W)=2\pi m.
\]

Its boundary normal derivative is (∂νf)e^{imφ}, which is nonzero and has the same longitudinal winding. Scaling the domain by s=√λ/k and setting W_s(x)=W(x/s) produces exactly (Δ+k²)W_s=0 at any originally fixed k>0. This is an exact auxiliary scaling, not a physical illumination normalization.

The field falsifies the assertion that absence of interior vortices/zeros alone forces constant phase. The domain's first cohomology is relevant. The example is not shown to admit the prescribed physical exterior continuation, so it is not an original counterpair.

## 5. What happens at a Dirichlet boundary

Take a smooth Dirichlet boundary patch, inward signed distance t, and a(s)=∂_tU(s,0). Let H(s)=Δt|_{t=0}; this fixes the curvature sign. The normal-coordinate Laplacian is ∂_t²+H(s,t)∂_t+Δ_{Σ_t}. Since U(s,0)=0,

\[
U(s,t)=t a(s)-\tfrac12H(s)t^2 a(s)+O(t^3).
\]

Consequently

\[
J_{\rm tangent}=t^2\operatorname{Im}(\overline a\nabla_\Sigma a)+O(t^3),
\qquad J_t=O(t^3).
\]

For C⁴ fields, differentiating the equation once more shows

\[
U_{ttt}(s,0)=(H^2-H_t-k^2)a-\Delta_\Sigma a,
\]

so

\[
J_t=-\frac{t^3}{3}\operatorname{div}_\Sigma
 \operatorname{Im}(\overline a\nabla_\Sigma a)+O(t^4).
\]

Thus J=0 at the boundary gives no phase constancy of a. If a is nonzero along a boundary loop γ, then U/t→a uniformly over that loop. Every sufficiently small inward push-off has the same phase winding as a by homotopy invariance. If such a push-off bounds a disk in the available physical exterior and has nonzero winding, that disk must meet a zero of U. This forces zeros; it does not exclude them.

## 6. Exactly what the physical infinity condition supplies

For the original physical field, write U=e^{ikx·d}(1+e^{-ikx·d}u^s). Since u^s=O(1/r), choose R so |u^s|<1/2 outside B_R. The factor in parentheses has a principal argument, giving a global real phase lift

\[
\theta(x)=kx\cdot d+\operatorname{Arg}(1+e^{-ikx\cdot d}u^s(x))
\quad (|x|>R).
\]

Every loop in that region has zero period. A loop elsewhere has zero period if it can be deformed to that region through the zero-free part of the physical exterior. Neither the original admissibility conditions nor the radiation condition supplies this deformation. Loops may link common zeros or the obstacle's handles. No connected-boundary or topology assumption may silently be inserted.

The full physical boundary facts in STATEMENT.md and PROOF.md strengthen this diagnostic: q has no constant-phase open patch for any original obstacle, while a small sphere gives an exact example with no q zeros or phase winding. Thus zero winding is not the same as constant phase, and the local boundary expansion cannot settle the global question.

## 7. Independent check of the root's recurrent-current argument

The root proposed extending the discrepancy current J by zero to a compactly supported Lipschitz divergence-free field. Conditional on that extension being justified for its exact discrepancy set E, the dynamical step is sound. The Lipschitz flow fixes all boundary and U=0 points and cannot cross them in finite time, by uniqueness. It preserves volume, so Poincaré recurrence supplies a recurrent point x with J(x)≠0 whenever this nonzero set has positive measure.

Choose a small zero-free ball B around x on which |J|²/|U|²≥c>0. The global bounded speed of the flow gives a uniform positive amount of time spent in B after every sufficiently close return to x. Extract disjoint such visits. Along the trajectory

\[
\frac{d}{dt}\arg U(\Phi_t x)=\frac{|J(\Phi_t x)|^2}{|U(\Phi_t x)|^2},
\]

so the accumulated phase tends to infinity. Close a sufficiently long return orbit by a short path within B. The closing integral tends to zero as the return point approaches x; the entire loop has a positive integral, necessarily 2π times a positive integer. This proves nonzero winding, with no need to suppose the orbit is periodic.

This is a necessary-condition mechanism, not the missing physical exclusion. The ball and torus tests show it is compatible with the local Dirichlet equation. A physical vortex test would disprove an overstrong global no-winding claim but would still not create a whole bounded Dirichlet chamber.

## First false line and first unresolved original arrow

First false line in the naive route: single-valued U implies globally single-valued real arg U. Sections 3 and 4 give exact counterexamples.

First unresolved original arrow: the coefficient-one physical incident/outgoing coupling excludes a bounded discrepancy chamber carrying the trapped current and nonzero phase period required by the root's necessary condition. No argument or counterpair proving or refuting that implication is supplied here.
