# Downstream degree test on an actual regular physical family

Author derivation, outside req1 and req2b. This tests a proposed GLOBAL mechanism; the global family and bounds in its hypotheses have not been constructed. It is not an obstruction to a physical counterpair or to a singular/global branch.

Assume a C1 family of actual whole-wall pairs on a connected compact base-parameter cylinder B, with incidence
q(t,b)=(1-t)q0(b)+t p+sum_j c_j(t,b)Q_j(b),
and assume its exact all-mode augmented real-wall projected derivative is an isomorphism at every point of the tested parameter slice, with locally bounded inverse. Use precisely the whole-wall outgoing derivative: if q varies by dq and the real normal velocities are h_a,h_b, its outer derivative after solving the actual inner boundary problem is
dq_b-E dq_a-E(gamma_a h_a)+gamma_b h_b=0.              (D1)
The outer tangential term vanishes because the current WHOLE outer trace is zero. This is not the nonzero-residual situation in J. Every normal factor and the actual exterior propagator are kept.

Along any C1 parameter path b=b(s) at fixed t, differentiate the actual incidence. Write the dq term due to c' as the two augmented controls. The remaining forcing is
f_inc=(1-t)partial_s q0+sum_j c_j partial_s Q_j.       (D2)
No derivative of a phase projection contributes an additional load: it multiplies the current zero trace. The actual inverse and its real-wall/normal elimination bound therefore imply
|c'(s)| <= C_s (|1-t|+|c(s)|)                        (D3)
on paths of bounded parameter speed, in any fixed admissible current source norms. This inference requires the stated inverse and that these finite incidence derivatives have bounded actual outgoing traces; it is not granted on an unproved complex wall. Under uniform global geometry/source/inverse hypotheses these constants are uniform. Without those hypotheses D3 is only a conditional test.

At t=1, D3 becomes |c'|<=C_s|c|. If c vanishes at one parameter point, Gronwall along paths shows c vanishes on the entire connected cylinder. The same inverse in D1 gives zero normal velocities there, so the physical walls are locally constant in the base parameters (up to parametrization). Consequently an everywhere regular C1 terminal family cannot have both an interior zero and nonzero boundary coefficient loops of unequal winding. This is a concrete physical derivative test of the naive endpoint degree proposal; it is not an arbitrary map counterexample. It does NOT say that a plane pair is impossible: a constant terminal physical pair with c=0 everywhere is entirely consistent with it.

For t<1, if the coefficient map has at least one zero and the inverse/forcing bounds are uniform on the cylinder, the inhomogeneous Gronwall inequality gives
sup_b |c(t,b)| <= C (1-t),                           (D4)
by joining that zero to each parameter point through paths with uniformly bounded length. Here (1-t) is nonnegative; absolute values give the analogous estimate on another side. Thus the boundary loops may remain nonzero with opposite windings for every finite t<1 while their norms tend to0 at the terminal slice. Demanding a UNIFORM positive lower bound on those loops up to t=1 would be an unnecessary and incompatible extra requirement under these regularity assumptions.

The useful repair is the projective formulation lambda=t/(1-t), or directly a sequence t_n->1. Use winding at each finite parameter, and use actual geometric compactness for its roots. G's complete candidate shows why no terminal boundary-loop condition, separate modulus-gap assumption, outgoing amplitude lower bound or fabricated source is needed IF the actual roots have the uniform geometric estimates. It does not supply those estimates or extend the finite-t family. D is not a shortcut around the full all-mode inverse on deformed walls.

I also tested whether the actual shell energy or scattering flux yields the needed global geometric estimate. Their exact information is
int_shell |grad U|^2=k^2 int_shell |U|^2,
int_Gamma_b Im(bar U partial_nu U)=0,
and, with both whole Dirichlet traces, the Rellich identity
int_Gamma_b (x dot nu_b)|partial_nu U|^2
 -int_Gamma_a (x dot nu_a)|partial_nu U|^2
                  =2k^2 int_shell |U|^2.              (D5)
The last formula follows by taking the divergence of
2 Re[(x dot grad bar U)grad U]-x(|grad U|^2-k^2|U|^2),
whose volume integral is 2k^2 int|U|^2 after the first energy identity in three dimensions. On a zero wall the gradient is normal, so its boundary term is (x dot nu_shell)|partial_nu U|^2, with the inner orientation reversed. No normal-derivative source is deleted. D5 controls weighted source energies, not the derivative, separation ratio or holomorphic width of Phi. In the present actual continuation equations there is no positive curvature equation relating those geometric quantities to this source energy. The attempted inference to uniform m,M,eta stops at that missing geometric/PDE relation, rather than at a contradiction for an arbitrary load.

No actual finite-lambda escape has been proved, and no original pair has been excluded by D. The concrete remaining test is a global all-mode continuation producing coefficient roots at unbounded lambda with the uniform G geometry bounds, or a different exact construction. The old fixed-base W family is unchanged. The local root-selection family is a distinct coupled replacement whose derivative relative to one fixed base is not silently identified with W.
