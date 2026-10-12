# X26: an actual-sector cap-to-wall stress restriction

Author derivation, UNVERIFIED. Worker max2, controlled round26, stage06.
Native fact submissions authorized/made: 0/0. No helper or mathematical computation.
The sole stage authority is the full formal task at commit
a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and the saved startup instruction.
T0 and the hard stop are unchanged. This is a local estimate probe, not a
general X/CB uniqueness result or a physical counterpair construction.

## The two arrows, stated before the calculation

Two ORIGINAL zero walls, their actual sides in the unbounded common
exterior E, and the exact cosine geometry with D<0

    => R: a coercive cap-to-wall estimate for that SAME total field U,
       retaining all three components of its gradient, the actual
       second-wall normal derivative, and the complete cap current,
       together with |T_K(s)|<=M s P_s for the actual rotational cap flux;

    => a contradiction with the complete exterior-source pairing Q_R
       ONLY IF a further signed transfer through actual own-fluid
       regions controls the complement defect.

The first arrow is the candidate proved internally in PROBE.md. The
second is conditional and presently blocked. It is not a claim that the
new local inequality alone excludes the actual source.

Concretely, P_s is the integral of (-V.n_2)|partial_n2 U|^2 over the
second original wall in the collar, -V.n_2>=c|D|rho^4, and
C(s)>=P_s+(1/2)integral_Omega_s |grad U|^2. The cap inequality controls
the full normal cap derivative using the cap's tangential gradient on
one fluid-side orientation; on the other, it retains the normal and
value traces. Both orientations are handled explicitly. The real
multiplier additions V+eta_0 K have the same positive bulk and negative
wall weights whenever |eta_0|Ms<=1/2.

For an enclosing sphere S_R about the chart center o, put u=U|S_R,
t=partial_R U, and b_p=(partial_R-Lambda_out)p, where the original
unit plane is p=exp(ik d.x). The intended source functional is

    Q_R(u,t)=integral_S_R [R(|grad_S u|^2-|t|^2-k^2|u|^2)
                           +a Re(conjugate(u)t)].
    t=Lambda_out u+b_p.

Thus the entire |Lambda_out u+b_p|^2 is retained: its outgoing quadratic,
incident-response cross term and incident term are all present. For the
actual p+s, Q_R=-(8 pi/3)k^2 R^3+O(R^2)<0 for large R. The proposed local
multiplier has positive cap flux. To obtain a contradiction one would
need a nonnegative complete complement defect after extending it to
V=-(x-o) near the sphere. Such nonnegativity is not proved. In fact that
extension has bulk density -2k^2+O(1/|x-o|) on the actual far exterior,
so its direct sign-propagation candidate fails on the SAME physical field.
No source-free replacement or axial-incidence shortcut is used.

A second, non-growing source interface is retained for the rotational
part, with K the genuine rotation about the circle axis:

    I_K=integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku
                         -2 Re integral_S_R (Ku)conjugate(b_p),
    |-I_K-W_K,rest| <= M s P_s,
    W_K,rest=integral_(Gamma_2 minus its local collar piece)
                                  (K_vec.nu_2)|q_2|^2.

This keeps the full radiation quadratic and incident-response cross
term. It is the exact source interface of the local torque estimate.
The missing step is a bound on the rest of the COMPLETE second-wall
torque (or a different actual-source inequality incompatible with the
displayed interval). No such bound follows from the local pressure
estimate. The complete first-wall torque balance is retained as well.

## Geometric choice and actual scope

Use exactly the circle chart and original profiles of accepted fact
24e75b775030b033. The meridian holomorphic map

    F(xi)=xi+i a_1 xi^4

straightens the complete local first-wall germ. In xi=rho exp(i phi), the
metric is lambda^2(d rho^2+rho^2 d phi^2)+H^2 d theta^2, where
lambda=|F'(xi)| and H=R_circle-Re F(xi). These are the actual Euclidean
metric coefficients, not a flat-wall replacement. The second original
wall is retained exactly as s=F^{-1}(exp(i alpha)(t+i a_2 t^4+i g(theta)t^5)).

Let sigma=+1 if its actual common-fluid side has
w_2.(X,Y)-a_2(v_2.(X,Y))^4-g(theta)(v_2.(X,Y))^5<0, and sigma=-1 for
the opposite side. Choose the adjacent sector selected by BOTH original
fluid sides, require it to lie in E, and exclude other original walls in
the chosen collar. The multiplier is

    V=-sigma rho partial_rho,
    a=1 for sigma=+1, and a=4 for sigma=-1.

V is exactly tangent to the first original wall. For a small enough collar,
D<0 makes V.n_2<0 on either branch of the second wall, with size comparable
to |D|rho^4. The scalar choice keeps the entire gradient quadratic positive;
the remaining mass term is absorbed using the two zero side traces.
The inner meridian cap is retained before its limit is justified by the
actual analytic entrance/vanishing hypothesis. The theta direction is the
whole circle, so there is no omitted angular cap.

Scope line:

    exact analytic cosine walls + actual side/exposure and lower-jet entrance
    -> U=U_1=U_2 only on the specified sector in E
    -> use U_j separately on its own full connected exterior up to S_R
    -> missing signed complement/remaining-wall control; no reduction of arbitrary smooth X
       to this exact collar, and no equality in hidden common fluid.

No arbitrary Cauchy propagator, closure of a physical data set, analytic
limit of freely chosen seeds, or new radius/strip assumption is used.
The accepted entrance supplies a positive local domain for the one actual
field; this probe only shrinks that domain.

The actual leading jet further shows P_s/E_s=O(s^3) and
C(s)/E_s->a_sigma>0, where E_s is the full interior gradient energy.
Shrinking the collar therefore does not remove the cap energy. The
strict-slope information is retained in the entrance but has not supplied
a further sign for either full source interface. These are author
calculations, not an accepted new fact or a claim of general X exclusion.
