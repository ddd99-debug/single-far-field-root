# Exact rejection of two specified fixed-plane field/wall trials

This is a scoped construction audit, not an inverse-scattering uniqueness theorem, a counterpair, or a certification of the numerical optimizer. The exact coefficient data for the two named trials pa2 and pb3 are the complete `candidate_inputs.json` reproduced in the proof. Every decimal string is an EXACT rational number. No historical theorem or numerical convergence assertion is a premise.

Set k=1,d=e3, mu=x3/|x|. Let P_l(1)=1 be the Legendre polynomial and h_l=h_l^(1) the outgoing spherical Hankel function. For each of the two supplied records define

f(mu)=sum_(n=0)^6 f_n P_n(mu), g(mu)=sum_(n=0)^6 g_n P_n(mu), sigma(v)=1/(1+exp(-v)),
R_a(mu)=5+7 sigma(f(mu)), R_b(mu)=R_a(mu)+4/5+5 sigma(g(mu)),
U(r,mu)=exp(i r mu)+sum_(l=0)^24 c_l h_l(r)P_l(mu)/h_l(3).

Use the exact real logistic function, not a floating clipped implementation. Let D_j be the radial solid bounded by r=R_j(mu), including the origin.

(A) For BOTH records these are distinct nonempty bounded open one-sided real-analytic, hence C-infinity, obstacles with connected exteriors. For all real mu, 5<R_a<12, R_b<89/5 and R_b-R_a>4/5. The specified U solves the homogeneous Helmholtz equation throughout R3 minus{0}; U-exp(i x3) is outgoing. Its incident plane has coefficient exactly one. None of this asserts a Dirichlet trace condition.

(B) On the WHOLE outer-wall trace the following particular values are rigorously enclosed:

pa2: at mu=-1891/2048 and r=R_b(mu), 0.012<Re U<0.013 and -1.696<Im U<-1.695.

pb3: at mu=-1913/2048 and r=R_b(mu), -1.024<Re U<-1.023 and 1.571<Im U<1.572.

Thus each specified outer trace is nonzero, and the corresponding field/wall triple fails the exact second whole-zero-wall condition. The full plane and ALL25 outgoing terms are included. The standalone exact outward integer-interval program, full input and actual output are supplied. No sampled small residual, nonlinear solver, finite-difference Jacobian or quadrature is used to prove these inequalities.

(C) For either specified field and either specified wall, zero extension from its exterior G has the exact distributional formula

(Delta+1)(1_G U)=(partial_n U)delta_(partial D)+div(U n delta_(partial D)),

where n points from the solid into G. In particular the outer-wall second term cannot be dropped: its nonzero trace on an open patch is certified by (B). This is a retained-source statement, not a statement about a sound-soft scattering solution.

Scope: these conclusions reject the TWO SPECIFIED proposed common fields, not these two geometries paired with every possible different field. They do not exclude an infinite outgoing correction or another geometry, and do not prove the two actual Dirichlet far fields unequal. They supply no full-class uniqueness, exact original pair, physical sequence or global impossibility. The original Goal remains unresolved.
