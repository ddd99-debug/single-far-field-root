# Fixed first-phase elimination: exact transport and flux check

AUTHOR derivation on the SAME shared U(rho), after full reading of
LEAD_SOURCE_AND_PROJECTION_TEST_001.md (hash in READ_EVENTS). This
checks its P3-P4 reduction; it does not assert that its root majorants
or finite conformal chart have been established. The model request is
gpt-6-astra/ultra, backend UNKNOWN; no new role/request.

## 1. Frozen real coordinates and the actual nonlinear constraint

Work uncentered and phase normalize U by exp(-i chi), where chi remains
the actual source parameter. Write F=exp(-i chi)U|B and b=exp(-i chi)
partial_nB U. Freeze zeta0=u*+iv, v=1/10, at the positive-t anchor;
this u* is the anchor's actual parameter, not the seed determinant root.

    R0 f=Re f-(u*/v)Im f, S0 f=Im f/v,
    f=R0 f+zeta0 S0 f.

The reflected holomorphic versions are used on complex ellipses. On
the real slice these are real linear, not complex linear. They do not
change the physical source or add controls.

Suppose, ONLY conditionally, that the lead's exact normal-root step has
given a B graph

    X_h(theta)=X_*(theta)+h(theta)n_*(theta), R0 F=0,

with legal real tube, full complex evaluation domain and real h. Set
g=S0 F, so F=zeta0 g and g is real. Let n be the actual current normal,

    c_n=n_*.n, T_*=n_*-c_n n, bR=R0 b, bS=S0 b.

One needs c_n>0 and bR separated from zero on the exact domains used.
The pointwise normal-root derivative is NOT simply the current b:

    d=exp(-i chi)grad U . n_*=c_n b+T_*.grad_B F,
    R0 d=c_n bR,
    S0 d=c_n bS+T_*.grad_B g.                         (FP1)

The second equality uses the exact constraint R0 F=0 and its spatial
derivative; it is false for arbitrary uneliminated residuals. All
gradients are pulled back through the actual graph, with its metric.

## 2. The reduced derivative and the remaining transport multiplier

For any independent change of inner geometry and actual sources let
V be the Eulerian phase-normalized trace before changing this B graph.
It contains the whole field U_A[f]+P_A[-a H_A], the actual parameter
derivatives, all c_j D_lambda Q_j, and -i chi' F from the diagnostic
phase. No independent center rate has yet been added. Exact implicit
differentiation, assuming the paid normal-root chart, gives

    hdot=-(R0 V)/(c_n bR),
    H_B=c_n hdot=-(R0 V)/bR,
    T_B=hdot T_*.

Therefore the COMPLETE second-phase derivative is

    gdot=J_b V - [T_*.grad_B g/(c_n bR)] R0 V,
    J_b=S0-(bS/bR)R0.                                 (FP2)

This proves the sign and the exact coefficient omitted by replacing a
fixed-reference normal graph by current pure-normal coordinates.
The second term is ordinary tangential transport of the current
nonzero residual. It vanishes at the full zero, not on every
first-phase zero. It contains no derivative of the new unknown
normal speed: grad g is a known state coefficient after elimination.
That distinction can matter for order, but its multiplier still costs
a derivative of the residual and a paid complex reciprocal.

If the parametrization is transported by CURRENT normals instead,
its tangential speed is set to zero by solving a reparametrization
equation. Then gdot in those transported coordinates is J_b V. This
is an equivalence of families only after the reparametrization and
its analytic width are controlled; it is not a deletion of (FP2) in
the fixed anchor coordinates. A fixed coordinate row functional also
changes under that reparametrization.

For a real normal graph over B*, the exact metric formulas give

    n=(n_*-(I+h S_*)^-1 grad_* h)/sqrt(1+|(I+h S_*)^-1 grad_*h|^2),
    c_n=[1+|(I+h S_*)^-1 grad_*h|^2]^-1/2,

where S_*=D n_* and both principal factors of I+h S_* must stay
nonzero. Thus |h| ||S_*||<1 and a bound for grad h give explicit
real c_n and area bounds. Complex versions require the full analytic
branches and their lower margins, not these real inequalities alone.

## 3. Weighted constant recovery remains exact

For every actual inner-solved field Green's identity in B\A gives

    integral_B Im(conjugate(F)b)dS=0.

On the exact first-phase manifold this is

    integral_B g omega dS=0,
    omega=Im(conjugate(zeta0)b)=-v bR,
    beta0(S)=integral_B omega dS.                        (FP3)

If all nonconstant angular coefficients of g vanish, g is one real
constant and beta0(S)!=0 forces that constant to vanish. Together
with R0 F=0 this recovers the FULL wall. No scalar equation has been
discarded for arbitrary trial forcing. Both real low rows and every
high row of the reduced g equation must be kept.

More generally write g=bar_g+g_perp, with bar_g the chosen reference
constant coefficient. Then exactly

    bar_g=-integral_B omega g_perp dS/beta0(S),
    |bar_g|<=||omega||_L1 ||g_perp||_C0/|beta0(S)|.       (FP4)

Actual area and normal enter omega. Differentiating FP3 along any
parametrized family with velocity H_B n+T_B gives

    integral_B omega gdot dS
      =-integral_B g[omegadot+omega(H_B Hcurv+div_B T_B)]dS. (FP5)

Thus the linearized constant row off zero contains residual times
the changed weight/area. Keeping FP4 as an exact recovery is legal;
keeping only the zero-state version of FP5 is not.

## 4. A stronger beta transport identity on this manifold

Let Wtilde be the Eulerian derivative of exp(-i chi)U, including the
diagnostic phase derivative. Standard differentiation of the normal,
surface measure and the Helmholtz equation gives, with zeta0 FIXED,

    beta0'=Im{conjugate(zeta0) integral_B
                       [partial_n Wtilde-H_B F]dS}.       (FP6)

Tangential and curvature contributions cancel after surface
integration; the Laplacian and grad H_B terms cancel by parts. This
is C112 C002's flux calculation with the u' term absent because the
projection is frozen. Since Im(conjugate(zeta0)F)=-v R0 F,

    beta0'=Im{conjugate(zeta0) integral_B partial_n Wtilde dS}
                         +v integral_B H_B R0 F dS.      (FP7)

The direct outer-wall velocity term therefore VANISHES on the exact
first-phase manifold, even if g is nonzero. This is stronger than
the generic bound by |H_B| |F|. It does not require a two-Gamma
residual or an estimate for a sought outer correction velocity.
Changes of the inner wall and source remain in Wtilde and must be
bounded. `FORWARD_FLUX_BOUND_001.md` supplies explicit real estimates
for those terms using prescribed geometric displacement, not a real
shape inverse. It cannot supply the missing complex root theorem.

## 5. Center and conformal equivalence: actual remaining obligations

Carry out the reduction uncentered. Afterward z is recovered from
Vol(Ahat)^-1 integral_Ahat y3, BOTH materials translate by -z e3 and
U becomes exp(-iz)Uhat(x+z e3), preserving the original unit plane.
The first centered normal speeds are X_i=H_i-s nu_i,3, with
s=Vol(A)^-1 integral_boundaryA x3 H_A. The source rate gains
s(partial3-i)I once. The centered boundary parametrization also has
the tangential velocity -s(e3-nu_i,3 nu_i). At nonzero residual the
net residual transform is the derivative of exp(-iz)Fhat, including
-is Fhat; the zero-wall translation identity cannot replace it.

A subtle but explicit point: the uncentered condition R0 Fhat=0 is
NOT literally R0 Fcentered=0 when Fcentered=exp(-iz)Fhat. To preserve
this auxiliary constraint, transport the diagnostic projection as
R0(exp(iz)Fcentered), S0(exp(iz)Fcentered), or use the combined phase
chi-z in the centered frame. Then the auxiliary first-phase manifold
and beta0 are exactly the same physical objects. Keeping phase chi
and the same frozen R0 after a variable centering changes the
auxiliary reduction off zero. Full physical zeros agree in either
convention, but off-zero equations cannot be mixed. This is gauge
accounting, not an additional source freedom.

Finally, a real normal B graph plus an independently changed A does
not yet determine the prescribed common analytic annular map with
all means, modulus, poles and retained norm. Infinitesimally C095's
full Laurent reconstruction supplies both velocities and costs
delta^-15. A FINITE chart in those exact spaces needs its own proof
and accumulated width; no coefficient inverse eliminates that cost.

## First open arrow and classification

The fixed-projection reduction is physically equivalent if its exact
first-phase root and finite chart are established with the domains
above. Its off-zero reduced derivative is FP2, not bare J_b V, and
its constant recovery is FP3-FP5. The remaining transport is a
known residual-gradient multiplier, which may be bounded with a
spare width; no inevitable same-space obstruction is concluded.

First missing implication for this alternative: the SAME U's actual
complex forward/evaluation bounds and finite geometry chart imply
the pointwise root majorants P3 on a full retained ellipse. The
real bounds and FP7 do not pay that arrow. The full joint high/core
certificate is still required afterward. No new exact state,
protected interval or original-plane endpoint is asserted.

## Appended U002 synchronization

All geometry-domain uses here follow the subsequently received
definition002: H_g=H_infinity-eta, H_c=H_infinity-4eta,
epsilon_ang,delta<=eta/4. No closed-H_infinity extension is used.
The frozen physical row mechanism is treated independently in
files003/005 and does not require constructing this conditional
first-phase-root chart.
