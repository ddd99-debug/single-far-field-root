# Independent force and momentum audit

Run: `20260909T055544Z_8eeec7a37aa0`.

RH_MODE=AUDIT_RH. History visibility: supplied statement and proof, and the explicitly authorized `../generation/results/relay001/continuation_012_postcomparison/momentum_identity/PROOF.md`. No earlier verdict or author confidence statement is a premise. This audit covers the assigned force/torque/phase/theorem slice and the complete auxiliary momentum proof. Lemmas 2 and 3 remain dependencies independently assigned to another reviewer; acceptance of their conclusions here is conditional on that review.

## Statement and hypotheses checked

The same real k>0, unit vector d, coefficient-one incident wave exp(ik d·x), outward obstacle normals, stress tensor, and common far-field convention are used throughout. The main result chooses one nonzero background ball first; any remote compact center interval is then fixed before the satellite threshold. It asserts existence of a center for each sufficiently small positive radius, not a continuous center selection or a threshold uniform over intervals escaping to infinity.

## Sequential force audit

**Definitions and Lemma 1.** Differentiating the supplied symmetric real tensor gives div T=Re(∇V conjugate(ΔV+k²V))=0. The angular momentum divergence vanishes by symmetry. The smooth zero trace annihilates all tangential derivatives, so Tν=(1/2)|∂νV|²ν. Both divergence-theorem conclusions therefore follow under the explicitly required whole-volume source-free hypothesis. A surface enclosing an obstacle does not satisfy that hypothesis.

**Lemma 4.** The physical annulus has inner normal −ν. Conservation therefore gives the satellite force as minus the outer stress flux. From the scaled C1 estimate, the physical gradient is ε⁻¹U0P+Q−βU0P+O(ε). The leading radial traction and the radial cross term with −βU0P each have angle-independent coefficients and zero vector integral. Set a=Re(conjugate(U0)g). The remaining mixed gradient stress is

`P tensor Q_a + Q_a tensor P − (P·Q_a)I`.

Since P=ω/r², its traction is exactly Q_a/r². The sphere moment identity gives

`integral Q_a = 4π(1−r⁻³)a + 3r⁻³(4π/3)a = 4πa`.

Including the negative force sign and ε²r² area gives −4πεa, equivalently −2πε∇|U|². Pairing the O(ε) physical gradient error with the leading O(ε⁻¹) gradient contributes O(1) stress and hence O(ε²) force. The bounded field part of the stress and remaining products satisfy the same bound. No shrinking-boundary normal derivative estimate has been presumed. Continuity follows from the exact field representation on the moving outer sphere expressed in fixed scaled coordinates.

On the actual sound-soft sphere, x−z=εν and the traction is radial pointwise, so torque about z is exactly zero. The definitions give Tau_o=Tau_z+(z−o) cross F, with the displayed plus sign. Hence force zero implies torque zero about every origin.

**Lemma 5.** The empty-background specialization of Lemma 3 gives density 1+O(a). Its far field is −a+O(a²) in the chosen normalization, so a sufficiently small fixed a>0 has nonzero backscatter b. On the upstream ray, the incident factor is exp(−ikt) and the outgoing factor exp(ikt); the interference phase is consequently 2kt. Differentiating using the supplied differentiated remainder yields

`I′(t)=−(4k/t) Im(b exp(2ikt))+O(t⁻²)`.

The stated two phase choices give respectively negative and positive leading endpoint derivatives. The O(t⁻²) error cannot alter these signs for sufficiently large integer n. The scattered tail tends to zero while the incident amplitude stays exactly one, giving |U|≥1/2 on the selected sufficiently remote interval.

**Failure diagnosis and dilation.** Direct computation gives tr T=−|∇V|²/2+3k²|V|²/2. Dirichlet Green integration gives integral |∇V|²=k² integral |V|². Therefore the integrated dilation flux equals k² integral |V|², positive for a field nonzero on E. This does not contradict vanishing translational and rotational resultants. No star-shapedness, plane-wave property for an interior eigenfield, or converse from zero force to a zero boundary is introduced.

**Main theorem.** Every rotation fixing d preserves both balls and the coefficient-one incident wave. Uniqueness therefore forces rotational invariance of the exact total field. Stress covariance and change of boundary variables then make the exact force a scalar multiple hε(t)d. The chain rule gives d·∇|U_D|²(−td)=−I′(t), hence hε(t)=2πεI′(t)+O(ε²). The fixed-interval uniform remainder and nonzero endpoint coefficients allow one positive ε_* for all smaller radii. Continuity and the intermediate value theorem give an interior exact zero for each such fixed ε. Because of the exact symmetry reduction, all three vector components vanish, not just a projected approximate force.

The uniform far-field lower bound from Lemma 3 applies everywhere on the same compact center interval, hence also at a moving chosen center. No continuity of the selected center in ε is needed. The exact torque conclusion follows as above. All choices have the stipulated order, and every threshold is allowed to depend on the fixed interval.

## Complete auxiliary momentum proof audit

The authorized auxiliary proof was read and checked in its textual order.

**Sections 1–2.** Smooth exterior regularity supplies the classical boundary traces; the fixed-surface representation later supplies differentiated outgoing estimates. The current and stress divergences are zero by differentiation. The inner normal of the physical annulus is −ν, so outer stress flux equals −F_D and outer current flux is zero. These equations sum every obstacle boundary component. The incident current kd and stress k²d tensor d each have zero integrated flux.

**Section 3.** The outgoing representation s=integral(s∂nΦ−Φ∂ns) has the correct exterior orientation. The auxiliary outer sphere contribution tends to zero from the stated outgoing estimates. Expanding the fundamental solution on a fixed source sphere supplies the stated far-field formula and differentiated estimates uniformly. Substitution of θ=d yields the exact finite-radius pairing

`B_R=integral(conjugate(p)∂ns−s∂n conjugate(p))=−4πf(d)`.

**Section 4.** The mixed current flux has imaginary part Im B_R, using conjugation of its second term. The scattered current flux tends to k integral |f|². Conservation therefore gives 4π Im f(d)=k integral |f|². The coefficient-one amplitude has not been rescaled.

**Section 5.** Formula (11) is precisely the polarization of the defined stress tensor. Subtracting the integrand claimed in (12) gives

`n_j(∂i A_j−δij div A), where A_j=conjugate(s) p_j`.

This identity uses Δp=−k²p. A smooth vector field in a boundary collar can be extended through the ball by a cutoff. Its extension need not solve Helmholtz and does not extend the physical field through an obstacle. Commuting derivatives makes the tensor divergence identically zero, proving the integrated identity. Because p_i=ikd_i p, the exact mixed momentum flux is

`Re(ik d conjugate(B_R)) = k d Im B_R = −4πk d Im f(d)`.

Thus the coefficient and sign do not depend on an oscillatory asymptotic or a formal incoming/outgoing decomposition of the plane wave.

**Section 6.** The differentiated far-field expansion gives scattered momentum flux k² integral θ|f|². The Rellich proof fixes a spherical harmonic degree, solves its radial ODE, excludes the incoming Hankel solution by radiation, and then uses the fixed-degree outgoing asymptotic. It does not interchange a nonuniform degree asymptotic with a series. Completeness gives exterior vanishing; connected-domain unique continuation and |p|=1 on the nonempty Dirichlet boundary rule out f identically zero.

**Sections 7–8.** Whole-volume source-freeness is correctly maintained for the zero-boundary identity. The component decomposition uses the joint physical field. The local background formula leaves a mixed stress term for U0 whose gradient is generally not ikd U0; consequently the total plane-wave positivity step does not apply componentwise.

**Section 9.** Combining outer stress conservation, zero incident flux, the exact mixed flux, scattered momentum flux, and the optical identity yields exactly

`F_D=k² integral (d−θ)|f(θ)|²`.

The forward weight 1−d·θ vanishes only at θ=d. Continuity of nonzero f therefore makes the forward component strictly positive for nonempty D. Multiple components introduce no excluded eigenfrequency, topology, or illumination assumption.

## Findings, dependency boundary, and reproduction

No critical error or gap was found in this assigned slice or in the complete supplied auxiliary momentum proof. Eight structured checks, with individual deduction details, were persisted under reviewer `force_audit` in this run's `statement_checks` channel. No subprocess, numerical PASS, earlier review, or multi-agent consensus is a premise.

Reproduction is analytic: differentiate the displayed tensors; evaluate the constant and quadratic sphere moments; track the annular normals; check the two endpoint phases; apply continuity and axial uniqueness; then verify the exact pairing and divergence reduction in the auxiliary proof. No executable claim is made here.

The satellite conclusion remains conditional in this partial report on the independent validation of Lemmas 2–3 and their classical source assumptions. The auxiliary total-force identity has been independently checked in full and is not a premise of the satellite construction. The original equal-data alternatives remain outside this audit's claim. The first open original-target arrow is the claimed impossibility of an entire added source-free closed Dirichlet boundary for the unchanged original physical field; zero resultant force does not establish or refute that arrow.
