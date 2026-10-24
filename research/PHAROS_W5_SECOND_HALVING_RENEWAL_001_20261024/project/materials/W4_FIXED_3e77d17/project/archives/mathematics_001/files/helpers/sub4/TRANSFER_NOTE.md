# Candidate transfer calculations for a worker — UNVERIFIED

These are proposed interfaces to check on the fixed W4 instance, not accepted facts. They are a synthesis of the sources listed in REPORT.md, not a theorem quoted from any one paper. No control is constructed and no favorable norm inequality is established here.

## A. Keep the differentiated source together

Use a fixed reference domain and a trace lift supported away from the observation region. The full homogeneous weak problem for the lifted control field has the schematic form

\[
 A(t)z(t)=b(t),\qquad K(t)=O z(t).
\]

All lift terms and moving physical boundary data must be included in `b`; `O` can be fixed because the ambient deformation and the lift are supported inside the fixed observation sphere. This formulation must be checked for the actual lifting chosen by the worker.

The source combinations to estimate, before taking separate operator norms, are

\[
 \dot z=A^{-1}(\dot b-\dot A z),\qquad
 \ddot z=A^{-1}(\ddot b-\ddot A z-2\dot A\dot z).
\]

The finite-difference version is

\[
 z(t)-z(0)=A(t)^{-1}\{b(t)-b(0)-[A(t)-A(0)]z(0)\}.
\]

This is where the actual loading and the actual solution can cancel. Bounding the three summands separately gives essentially W3's previous product price. Source cancellation does not alone prove that `A(t)` is safely invertible on all admissible right-hand sides.

## B. Candidate boundary expression for transported controls

Let `U_t` be the actual total field for the original unit incident plane wave, `q_t=∂ν_tU_t`, and `E_t^+f` the complete outgoing solution with scalar Dirichlet datum `f`. Let `Φ_t` be the actual cumulative ambient map, `v_t=∂tΦ_t∘Φ_t^{-1}`, and `D_t` denote material differentiation on the boundary. Fix

\[
 \phi_t\circ\Phi_t=\phi_0,\quad
 r_t\circ\Phi_t=r_0/J_t,\quad
 f_t=q_t\phi_t+\frac{i r_t}{4\bar q_t},\quad w_t=E_t^+f_t.
\]

The first candidate is the general-velocity boundary source

\[
 G_t=\phi_t D_tq_t
 -\frac{i r_t}{4\bar q_t}\left(\operatorname{div}_{\Gamma_t}v_t
                  +\frac{\overline{D_tq_t}}{\bar q_t}\right)
 -v_t\cdot\nabla w_t\big|_{\Gamma_t},
 \qquad \dot K_t=\operatorname{Obs}E_t^+G_t.                 \tag{C1}
\]

The intended check is to differentiate `w_t(Φ_t x)=f_t(Φ_t x)` while preserving the radiation condition, then use the physical density transport law. Reciprocals occur only on the transported support, whose nonzero `q` reserve still needs proof. Any cutoffs or chart changes add their own derivatives and errors.

For the special instantaneous velocity `v=ψν`, put `H=div_Γν` (the sum, not the average, of principal curvatures). The proposed ingredients are

\[
 D_tq=-\Lambda(q\psi)-H\psi q,\qquad
 D_tr=-H\psi r,
 \quad\Longrightarrow\quad
 D_t(r/\bar q)=r\overline{\Lambda(q\psi)}/\bar q^2.       \tag{C2}
\]

Here `Λ=∂νE_D^+` is the full exterior DtN, with the normal pointing into fluid. The conjugation in (C2) must remain; it is not another outgoing DtN applied without conjugation. Equation (C2) suggests cancellation of the explicit mean-curvature terms, not cancellation of the whole response. Substitution in (C1) gives the candidate formula in REPORT.md.

With `r=0` and normal velocity `ψ=φ`, the residual satisfies the candidate instantaneous ordinary curvature formula

\[
 \ddot R=\operatorname{Obs}E_D^+
       [-2\phi\Lambda(q\phi)-Hq\phi^2].                 \tag{C3}
\]

(C3) is intended for a normal flow with materially fixed speed, or at the initial point of a straight normal graph. A straight graph over the original normal is generally not a purely normal flow at later times. Its actual acceleration, tangential velocity, and normal-speed evolution must be included. The effective phase control is quadratic in carrier amplitude, so one also cannot assume differentiability of its real geometric path with respect to weight `a` at `a=0` merely because the field is shape-smooth.

## C. The actual block consumer

If the current-state control response is piecewise differentiable along the concatenated physical path, with update start times `t_i`, then the object of interest is

\[
 \sum_i a_i(K(t_i)-K(0))
   =\int_0^T\left(\sum_{i:t<t_i}a_i\right)\dot K(t)\,dt.  \tag{C4}
\]

The worker should retain the combined `G_t`, the full propagation operator, and the integral until a proved estimate requires a norm. A bound on this particular integral at scale `e0/128` is useful; simply naming its finite value is not. Ordinary Taylor errors similarly require integration of the actual directional second derivative along the entire ordinary segment, not only its value at zero. Carrier, mixed, leakage, and high-order errors remain separately payable.

For full inverse safety, a possible independently checkable refinement is to retain the relative operator `(A(t)−A(0))A(0)^{-1}` before using a product bound, or certify a finite chain of such neighborhoods. It must control the complete outgoing45 and incoming56 problems. It cannot be certified just on `b(t)`, and a chain cannot be declared finite by assuming the desired endpoint exists. All physical gap/reach/channel/chart margins and ambient velocity costs remain additional conditions.

Suggested outcome: verify or correct (C1)–(C4), then show precisely whether the actual fixed target/control introduces a useful bound for their combined source. If it does not, record the first unresolved source or direction estimate. Neither an identity nor abstract local continuation alone pays unit weight. No mathematical computation is needed for this first question; if later authorized and necessary, it must run only through `pharos compute` with scripts/output in `computation/`.
