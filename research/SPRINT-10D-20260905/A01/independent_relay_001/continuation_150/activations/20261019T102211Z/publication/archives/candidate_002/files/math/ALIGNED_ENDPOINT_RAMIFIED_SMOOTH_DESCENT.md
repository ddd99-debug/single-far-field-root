# Aligned endpoint: quadratic scale and the role of actual smooth descent

AUTHOR_RESEARCH. Separate from frozen review_001 and review_002. No new accepted ambient chart or carrying history is asserted here.

## 1. The actual remaining class and its scale

At an actual aligned endpoint P_a=chi=0, one has P_s=0 and, since the original Q is smooth, P_b!=0. Thus Q is b=psi(a,s), with psi_a=psi_s=0 at (a0,0). Its a restriction still has finite multiplicity m in {2,3,4}. No universal fold condition is imposed.

On the boundary reference circle of review_002 the constant polynomial perturbation is now O(delta^2), because both P_a and P_s vanish. If a nonzero quadratic leading perturbation is bounded away from zero for all angles, the expected root displacement is delta^(2/m). This additional condition has NOT been proved for the actual whole circle. Under it, an anisotropic root graph would have b width O(delta^2) and s width O(delta), rather than both widths O(delta).

The corresponding candidate derivative bounds are

phi_b=O(delta^(2/m-2)), phi_s=O(delta^(2/m-1)), phi_ss=O(delta^(2/m-2)).

Thus C=phi_s^2-4phi_b is generally O(delta^(2/m-2)), dominated by phi_b. With A_g=C_A delta^(2/m), S_g=C_S delta, epsilon=c_e delta^2, the ratio K_C B_g/A_g is O(c_e), and B_g/R_b is also O(c_e). The other ratios can be smaller, but no choice of delta turns epsilon into a quantity asymptotically larger than the Hartogs tube deficit delta^2. The proof of review_002 therefore does not apply. A constant comparison or a different analytic input is necessary. This is a scale failure of that construction, not a nonextension theorem.

## 2. Exact model obstruction without smoothness

Fix Re a0>0 and kappa>0. On T let

U(a,b,s)=[a-a0-sqrt(b)] cos(kappa s),

where sqrt is the right-half-plane branch. Then 4U_ab+U_ss+kappa^2 U=0: U_a=cos(kappa s), independent of b. On the smooth model surface Q0={b=(a-a0)^2}, the branch a=a0+sqrt(b) is an actual Q0-open zero portion. At its endpoint P0_a=P0_s=0, P0_b=1, chi0=0, and the a contact is exactly two. Yet U has no holomorphic endpoint extension, and not even a finite continuous b derivative. This is not the original quartic, not the physical two-phase pair and not a legal same-data counterexample. Its role is to show that finite contact and one zero branch alone do not establish the aligned theorem.

The actual physical single-layer argument in PHYSICAL_ROOT_LIFT.md supplies every finite derivative from the closed tube, by integration by parts in a source tangential coordinate with partial_eta Im q bounded away from zero. This statement was excluded from review_001's frozen proof scope and needs its own complete use/review if it becomes load-bearing. No analyticity follows from it alone.

## 3. A complete ramified model with smooth descent

The following is a diagnostic model theorem, not an assertion that the actual joint quartic has this form.

Assume U is holomorphic on T, solves the same Helmholtz equation, and near (a0,0,0) has continuous limits of all finite holomorphic derivatives from T. Assume its actual zero branch is

a=a0+zeta, b=zeta^m, s arbitrary near zero,

on the open region of this branch in T connected to positive real zeta, where m>=2 is fixed. Then U has a full ambient holomorphic extension at the endpoint.

### Ramified analytic construction

Set V(alpha,zeta,s)=U(a0+alpha+zeta,zeta^m,s). Away from zeta=0, the chain rule gives

4V_{alpha zeta}-4V_{alpha alpha}+m zeta^(m-1)(V_ss+kappa^2 V)=0,

with V(0,zeta,s)=0. The equation has holomorphic coefficients even at zeta=0; no negative power remains in this special model.

Choose a small positive e and the actual initial slice zeta=e. Let a_*>0 be fixed sufficiently small compared with Re a0. Choose c_s>0 so the closed initial set |alpha|<=a_*, |s|<=S0=c_s e^(m/2) lies strictly in T at b=e^m. Take the larger finite bound M for the relevant actual fields. Its alpha-zero datum vanishes.

Write beta=zeta-e and use ordinary coefficients v_{k n l}, k>=1, with v_{0 n l}=0. The exact recurrence is

4k(n+1)v_{k,n+1,l}=[4V_{alpha alpha}-m(e+beta)^(m-1)(V_ss+kappa^2V)]_{alpha^(k-1) beta^n s^l}.

Use the same factorial weights as G, with A a sufficiently small fixed positive number, S=S0/2 and B=4e. The V_alphaalpha contribution has ratio 4B/A. For F(beta)=m(e+beta)^(m-1), the finite coefficient sum is exactly

sum_{j=0}^{m-1}|F_j| B^j=m(5e)^(m-1).

The shifted-factorial ratios are at most (AB/S^2)B^j for V_ss and (AB)B^j for V, by the same factorial cancellation as G. Therefore a sufficient contraction condition is

4B/A+m(5e)^(m-1)[AB/S^2+kappa^2 AB]<4.

Since AB/S^2=16A e^(1-m)/c_s^2, the nonvanishing limiting term is 16m5^(m-1)A/c_s^2. Choose A<a_* to make this less than one. Then decrease e to make the first and mass terms small. The recurrence converges on

|alpha|/A+|zeta-e|/(4e)+|s|/S<1,

and in particular across zeta=0. Its initial coefficients are the actual data, so uniqueness of the recurrence gives actual open-set equality near zeta=e, then along the positive zeta path inside the actual pullback of T. Re-expressing alpha=a-a0-zeta gives a jointly holomorphic W(a,zeta,s) near (a0,0,0) which equals U(a,zeta^m,s) in the incoming sector.

### Smoothness eliminates the non-descending powers

Expand W=sum_{j>=0} W_j(a,s) zeta^j on a smaller fixed polydisc. For each fixed complex a in that polydisc and real s near zero, the actual tube contains b>0 sufficiently small and these target points. The finite derivatives have continuous boundary values there, so ordinary one-variable Taylor expansion from b>0 gives, for every N,

U(a,b,s)=sum_{n=0}^N [partial_b^n U(a,0,s)/n!] b^n+o(b^N).

Substitute b=zeta^m on the positive ray and compare with the convergent W series. Every coefficient W_j with m not dividing j must vanish. These coefficients are holomorphic in (a,s); they vanish for all a in a complex open disc and all real s in an interval, hence vanish identically by the one-variable identity theorem in s. Consequently W is invariant under zeta -> exp(2pi i/m) zeta and descends to the convergent series

U_ext(a,b,s)=sum_{n>=0} W_{mn}(a,s)b^n.

Cauchy bounds for W on a fixed zeta circle give a positive b radius equal to a fixed positive power of that circle radius. The descended field matches actual U on an open portion of T and hence throughout a small convex ball/T overlap. The PDE follows by identity. This is an actual full-dimensional model proof, not a formal series or a curve-only match.

## 4. Exact obstruction to importing the model into the quartic

For the actual graph b=psi(a,s), put a=a0+alpha+zeta, b=psi(a0+zeta,s), w=psi_a, v=psi_s and D=partial_zeta-partial_alpha. The pulled-back equation multiplied by w^3 is

4w^2 W_{alpha D}+w^3 W_ss-2w^2v W_sD+w v^2 W_DD
 +(-w^2v_s+2wv w_s-v^2w_zeta)W_D+kappa^2w^3W=0.

At an aligned point v vanishes at the center, but it need not be divisible by w as a joint holomorphic function. A generic fold has w~zeta and v~c s, so v/w behaves as s/zeta. The terms w v^2 W_DD and -v^2w_zeta W_D do not have a common w^2 factor. Thus the model's analytic Goursat operator does not follow by division. Even after an analytic Morse normalization in a, a joint critical value b=d(s) remains and changes the principal symbol.

For the explicit quadratic diagnostic psi=zeta^2+d s^2, the equation after division away from zeta=0 is exactly

4W_{alpha D}+2zeta W_ss-4d s W_sD
 +(2d^2 s^2/zeta)W_DD+[-2d-2d^2s^2/zeta^2]W_D+2kappa^2zeta W=0.

The singular terms are absent only when d=0. No d=0 assumption is permitted for the actual quartic. A weighted blowup s=zeta y makes the coefficients regular-singular in zeta but introduces y derivatives; no convergent analytic solution/descent theorem has yet been proved for that joint operator.

## First open arrow and executable next step

The first unpaid aligned arrow is joint ramified analytic continuation with the actual transverse critical-value terms, followed by descent using the actual smooth physical trace. The model proves why smoothness can eliminate a finite branch once a convergent ramified field exists; it does not supply that convergence for the original Q.

The next executable mathematical step is to derive and estimate the weighted (alpha,zeta,y) equation for psi=zeta^2+d s^2, retaining its complete Euler and y operators, then check which coefficients are forced by smooth descent. Any favorable estimate must subsequently be extended to the actual analytic coefficients and higher contact strata. This is still the same missing physical endpoint, not a new source object or a new target theorem.

## Immediate retained-Xi test

No source field has been added in this file. Even if the aligned arrow were completed and every original support point seeded, finite K_M coverage would only provide a positive collar. The original Xi still contains its negative-b faces and all root-cover/side compensation, and its period remains -U as a nonzero ambient germ. A complete connection three-chain inside actual source charts, followed by the common q-preserving source flow on the original C0!=0 target interval, remains a separate unpaid implication.
