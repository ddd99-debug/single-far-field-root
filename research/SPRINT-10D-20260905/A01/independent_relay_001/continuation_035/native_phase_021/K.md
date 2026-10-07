# Actual nonlinear removal of the two incidence controls

This proof uses the complete preceding carrying text C,N,R,J. No prior verdict is a premise. The new argument extends their local construction over a compact cylinder and uses the ACTUAL limiting incidence coefficients. It does not continue the physical family to the plane endpoint.

## 1. Data and the exact two controls

Work first with k=1,d=e_z. Use precisely a,b,gamma,alpha,beta,phi_l,E_l of C. Let I=[2/25,9/100], v=1/10, zeta=u+iv for u in I, and chi in R/(2pi Z). The base fields are

U0(u,chi)=e^(i chi)(phi0+zeta phi3 P3),
q0(u,chi)=e^(i chi)[-i H0(a)j0-i zeta H3(a)j3 P3].

For j=1,2 fix the actual entire incidences

Q_j(u,chi)=e^(i chi) gamma zeta j_j(r)P_j(mu) /
                 [alpha v (j_j(b)-E_j j_j(a))].                 (K1)

Their denominators do not vanish. Besides the full radial proof in C, this follows directly here without another certificate: since b-a=2pi, evaluation of the elementary sine/cosine formulas gives
phi1(b)=(b-a)/(a^2 b^2),
phi2(b)=3(b-a)(3+ab)/(a^3 b^3),
and j_j(b)-E_j j_j(a)=i phi_j(b)/H_j(a). Every factor is nonzero. Thus K1 is a continuous, periodic family in a fixed finite-dimensional entire space. Its complete phase-normalized mismatch is F_j=gamma zeta P_j/(alpha v). Consequently
Im(B# F_j)/gamma=P_j, B=alpha+beta zeta P3.              (K2)
This is a full functional identity, because B# zeta=alpha zeta+beta|zeta|^2P3; the second term has zero imaginary part. It is valid for EVERY u in I and chi, not only at a compatible base phase.

Let C(u) be the exact real 2-by-2 compatibility matrix in C section5. Its columns are (A h-r)_1,2 after the unique full high-row inverse for forcing f and -if. Put v_chi=(cos chi,sin chi). The complete certificate and analytic tail in C prove
det C(2/25)>53365>0, det C(9/100)<-41181<0.              (K3)
They also prove uniform bounded invertibility of the shifted high-row operator on I. No numerical root, finite section or historical PASS is used in K3.

## 2. A uniform actual physical family on the full base cylinder

Fix once a meridian annulus A_H0 and positive margins as in J, with H_infinity>max log(1/Q)+sigma_* and sigma_*>0. These radii are fixed before t is chosen. The small real interval of moduli Q contains qbar=a/b and is independent of u,chi. The twelve-derivative geometry norm is exactly J's norm. At the pole disks the arguments +/-r have fixed positive distance from the meridian annulus boundaries; use the fixed-disk Cauchy argument in J, not a false bound of raw mu derivatives by their own order plus three. More explicitly, the roots r(mu+/-sqrt(mu^2-1)) stay in fixed map disks on a fixed complex mu disk about either pole. The symmetric divided differences and the removed K potential are holomorphic there. Cauchy's formula bounds their required derivatives by the fixed map sup norm with constants independent of the iteration margin. Away from those disks the root denominators are separated and finite differentiation applies. Also use J's expressly corrected Xi derivative domain H-3delta, never the initially displayed H-2delta domain for twelve derivatives.

Here is why the constants are uniform on I times the phase circle. N's outgoing propagation bounds depend on geometry, a,b,k and the fixed annular margins; none depends on the choice of a base eigenfield. In R the only new base factors are gamma(1+zeta P3), B, the fixed real projection defined by zeta, and K1. The denominator zeta-bar(zeta)=2iv is constant. The real combination R B=alpha is constant and nonzero, and the base flux coefficient is -4pi b^2 v alpha, independent of u,chi. All finite polynomials and all finite incident fields above are uniformly bounded on the fixed complex compact sets. The complete high-row inverse in C is uniform on I. Its Hilbert completion in R is also uniform: use the largest angular width to choose a single tail start where the superfactorial backward entries have weighted row sum below .1; the forward row bound .04 is already uniform. The Schur tail estimate and the finite head bound in R then have common constants. Dependence of this inverse on u is norm-continuous, by the resolvent identity and the uniform denominators in C. The deformed inverse R8 uses the actual Q normalization D_n(Q)=(Q/qbar)^(n+1)D_n(u), so no comparison of Q^n with a different fixed exponential weight is inserted.

The actual normal estimates in J are linear in the finite incidence and uniform on this compact parameter set. Thus the same small twelve-derivative neighborhood, incidence coefficient neighborhood and Neumann bounds for the actual projected inverse can be chosen for every (u,chi). This can alternatively be obtained by finitely covering the compact cylinder by the norm-continuity neighborhoods just justified; the explicit constants and nonzero factors above ensure they concern the same spaces. The formulas are 2pi-periodic in chi and agree at the identified endpoints. These observations extend the carrying inverse estimates themselves; they do not assume that every base is compatible with the uncorrected plane tangent.

Now start J's actual iteration at

Phi^(0)=bw, Q^(0)=qbar,
q^(0)=(1-t)q0(u,chi)+t p.                               (K4)

The inner outgoing solution is the actual spherical solution. Its COMPLETE phase-normalized outer trace is exactly
F^(0)=t e^(-i chi) f, f=p|_b-E p|_a.                   (K5)
Here q0|_b-E q0|_a=0 in every mode. The full plane trace is entire, so its norm in every one FIXED output width is finite, uniformly in (u,chi); hence e0<=C|t|. It is not claimed that e0=O(t^2) for an incompatible base.

Use R9 for the current actual residual and actual normals, use J3 for its complete conformal map and real modulus increments, and add the corresponding real multiples of the FIXED Q_j(u,chi) to the incidence. The parameter (u,chi) is held fixed during this iteration. These are exactly the actual outgoing/real-wall steps in R,J; the initial trial K4 replaces the special compatible trial used in J section4. J1--J7 do not require that special trial. In particular they give, uniformly,
e_(n+1)<=C delta_n^-40 e_n^2,
||Phi_(n+1)-Phi_n||_(12,H_(n+1))<=C delta_n^-15 e_n,
|Q_(n+1)-Q_n|+|d_n|<=C e_n,
delta_n=delta0 2^(-n-1), H_(n+1)=H_n-8delta_n.           (K6)
The actual outer tangential residual term and the nonlinear shell flux are included in these inequalities. Every stage solves the actual inner outgoing problem; it does not prescribe a surrogate source. Both axes and every boundary mode are retained.

For completeness the convergence with the changed initial order is immediate from the same proved scalar estimate, not an additional implicit-function assumption. Set A=C delta0^-40 2^80. For |t| sufficiently small, uniformly, A e0<1/2. Then
e_n<=A^-1 2^(-40n)(A e0)^(2^n).
The sums of geometry and coefficient increments are O(e0)=O(|t|). They keep the iteration in the uniform neighborhood and the limiting modulus strictly between0 and1; e_n<=c delta_n^16 verifies each Taylor step. This is exactly the neighborhood induction in J, with initial geometry zero instead of O(t) and initial residual O(t) instead of O(t^2). The limiting maps are holomorphic on one positive limiting annulus. They give two distinct nested separated analytic whole walls, and every real spatial derivative converges on the real shell. The limiting actual outgoing inner field has zero trace on BOTH whole walls. The incidence is exactly

q(t,u,chi)=(1-t)q0(u,chi)+t p
                 +c1(t,u,chi)Q1(u,chi)+c2(t,u,chi)Q2(u,chi),   (K7)

where c_j are real and O(|t|) uniformly. It is globally entire on C3. The common outgoing field is nonzero: its degree0 coefficient at a fixed enclosing sphere is uniformly close to e^(i chi)i j0(a), whose modulus is fixed positive. Both obstacles are actual admissible balls deformed to analytic embedded spheres, with connected exteriors. These are properties of this construction, not substitute hypotheses for original full-class uniqueness.

Each finite stage is continuous in t,u,chi by N's actual variational inverse, R's normalized bounded inverses and J's convergent Laurent formula. The uniform infinite estimates give continuous limiting maps, moduli, incidence coefficients and physical fields in the stated smaller norms. In particular c=(c1,c2) is a continuous, 2pi-periodic real map on a COMMON small t interval times the FULL compact cylinder. This establishes the physical domain on which the next topological step is applied.

## 3. The exact first coefficient of this actual map

Let r_chi=Im(B# e^(-i chi)f)/gamma. At t=0 the normalized projected derivative is A h-d1 P1-d2 P2, by R5 and K2. The actual initial normals at K4 differ from their base values by O(t) in the fixed multiplier norms. Norm-resolvent estimates in R therefore make the initial inverse differ from its base inverse by O(t), uniformly on the cylinder. The actual initial projected forcing is t r_chi+O(t^2). Its first incidence increment consequently obeys

d^(0)(t,u,chi)=t C(u) v_chi+O(t^2).                   (K8)

The sign in K8 is worth fixing explicitly. Rows>=3 set h equal to the unique high-row solution; in rows1,2 the equation A h-d_j P_j=r_chi gives d_j=(A h-r_chi)_j, exactly C's convention. The order-one term -q0 contributes zero mismatch. No conjugation of a complex argument is substituted for coefficient conjugation.

After this first actual step the full residual is O(t^2), by K6 with a fixed first margin. Its remaining coefficient increments sum to O(t^2), using K6 from that stage onward. Thus the LIMIT coefficients satisfy

c(t,u,chi)=t C(u)v_chi+O(t^2)                         (K9)

uniformly in u,chi. Define H(t,u,chi)=c(t,u,chi)/t for t!=0 and H(0,u,chi)=C(u)v_chi. The uniform estimate proves H is continuous across t=0. The field itself is not replaced by this first coefficient: K7 is the exact incidence of the already converged physical pair.

## 4. Winding forces exact simultaneous control removal

On either boundary u=u_- or u_+, K3 makes the loop H(0,u,chi)=C(u)v_chi nowhere zero. Its winding about0 is the sign of det C(u), namely +1 at u_- and -1 at u_+. An elementary justification for the linear-loop formula is Gram-Schmidt on the columns: continuous positive rescaling and shear deform any real invertible matrix, without losing invertibility, to an orthogonal matrix of the same determinant sign; rotations wind once positively and a reflection winds once negatively.

There is a common m>0 below the norm of both boundary loops, by compactness. K9 implies that, for every sufficiently small real |t|, H(t,u_+/- ,chi) stays within m/2 of H(0,u_+/- ,chi). The straight homotopy is nonzero, so these actual coefficient loops retain their respective windings.

If H(t,u,chi) had no zero on the cylinder, the map H/|H| would be a continuous homotopy of its two boundary loops in the unit circle. Their winding numbers would agree, contradiction. For clarity, winding for a continuous loop g is defined by lifting its phase on the interval [0,2pi], starting at a selected phase. A lift exists by partitioning into subintervals on which g lies in an open semicircle. Its final minus initial phase is an integer multiple of2pi. The same semicircle construction on finitely many small rectangles in any continuous homotopy shows this integer is locally constant in the homotopy parameter and hence constant. This proves the only topological fact used here directly.

Therefore, for EVERY sufficiently small t!=0, there is (u_t,chi_t) in the INTERIOR of I times the phase circle such that c1(t,u_t,chi_t)=c2(t,u_t,chi_t)=0. Its actual incidence is exactly

q_t=(1-t)q0(u_t,chi_t)+t p.                            (K10)

The two complete analytic walls and their common nonzero outgoing field are those already constructed in section2. No new source, approximate residual or formal jet is used at this step. The auxiliary degree1,2 controls vanish EXACTLY, with every high plane mode untouched.

## 5. First-field and endpoint boundaries of the conclusion

There is no assertion here of a continuous selection (u_t,chi_t), of the uniqueness of a zero of C, or of a specified parameter derivative of such a selection. Compactness gives compatible accumulation bases: if t_n->0 and c(t_n,u_n,chi_n)=0 with (u_n,chi_n)->(u_*,chi_*), then K9 implies C(u_*)v_chi*=0. Relative to the MOVING base U0(u_n,chi_n), the normalized field differences tend to its corresponding complete compatible W, and the wall velocities have the same limit; this follows from the uniform first-step expansion and the O(t^2) subsequent corrections. It does not imply the same derivative relative to one fixed base U0. In a differentiable selection, changes of u and chi can contribute u'(0)partial_u U0+chi'(0)iU0. The independently preserved phase020 family with its prescribed complete fixed-base W remains a separate construction. No first field is silently changed there.

K10 is not the prescribed plane: the degree0 regular coefficient of q0 is nonzero, and all regular degrees>=4 in K10 are t times those of p. Reaching p within this affine formula requires t=1. The winding argument was applied only on the ACTUAL physical cylinder of section2 for sufficiently small |t|; it supplies no physical cylinder, no nonzero boundary loops, and no global degree at t=1. Those are new global conditions, not consequences of K3. Scaling y=k O^T x with O e_z=d returns the construction to the already fixed k,d; all distances scale by1/k, the outgoing property is unchanged, and the plane in K10 remains precisely exp(ik d dot x) with its stated coefficient t. At a hypothetical endpoint t=1 its coefficient would be exactly one.

This is a nonlinear control-removal application to the actual phase020 mechanism. The broad existence of auxiliary two-wall fields and finite-order incidence repairs are antecedents. No original plane counterpair, full-class uniqueness, global continuation, formalization or final nonauthor audit is asserted.
