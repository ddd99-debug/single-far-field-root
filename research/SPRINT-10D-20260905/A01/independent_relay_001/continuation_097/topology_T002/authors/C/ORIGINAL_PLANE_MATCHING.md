# Actual original-plane response and complete matching equations

All formulae concern the frozen coefficient-one p=exp(i*k*d.x). Geometry is the finite nonnested sphere/ellipsoid pair of STATEMENT.md. No independent phases, complex wall controls, material sources, or extra incident fields are allowed. No equality is claimed for a field where it is not physically defined.

## The actual sphere response

Let Y_lm be a complete orthonormal complex spherical harmonic basis on S2. Let j_l and y_l be the real regular and irregular spherical Bessel solutions, and h_l=j_l+i*y_l the outgoing spherical Hankel solution. The usual plane expansion, obtainable by separation and orthogonal projection, is

    p(r theta)=4*pi*sum_(l>=0,-l<=m<=l) i^l*j_l(kr)*Y_lm(theta)*conj(Y_lm(d)).

The actual scattered field outside the sphere r=a is outgoing, so each angular coefficient is a multiple of h_l(kr). Its zero total trace at r=a fixes that multiple. Hence the actual total field for D1 is, on r>a and by its own exterior trace at r=a,

    U1(r theta)=4*pi*sum_lm i^l*[j_l(kr)-j_l(ka)*h_l(kr)/h_l(ka)]
                                      *Y_lm(theta)*conj(Y_lm(d)).

There is no division by j_l(ka). In particular, a zero of a regular Bessel factor is retained as its actual zero coefficient; it is not a deleted resonance. The denominators h_l(t) do not vanish for real t>0 because the real solutions have Wronskian j_l*y_l'-j_l'*y_l=1/t^2 and cannot vanish simultaneously. This formula can be derived by projecting the already existing smooth actual exterior solution, so completeness and its boundary regularity justify the full-series trace. It is never evaluated at r<a. No truncation enters any result.

With the task's far-field normalization, the exact sphere response is

    f1(theta)=(16*pi^2*i/k)*sum_lm [j_l(ka)/h_l(ka)]
                                         *Y_lm(theta)*conj(Y_lm(d)).

The sphere's own outward derivative is

    (q1)_lm=4*pi*i^l*k*[j_l'(ka)-j_l(ka)*h_l'(ka)/h_l(ka)]*conj(Y_lm(d))
           =-4*pi*i^(l+1)/(k*a^2*h_l(ka))*conj(Y_lm(d)).

The last equality follows from j_l*h_l'-j_l'*h_l=i/(ka)^2. No inference about pointwise nonvanishing of q1 is made from nonzero modal coefficients.

## What equal data would actually require

The common fluid is exactly r>max(a,a/sqrt(theta.Atheta)), A=diag(1/4,4,4/9), and is connected by radial escape. Thus equal far fields give U1=U2 there. On the ellipsoid wall portion with |x|>a, the sphere field has zero trace, because it is the common-fluid limit of U2's own zero trace. On ellipsoid wall portions with |x|<a, U1 is not evaluated. Conversely U2 is not sampled inside D2. The local Taylor argument uses only the exterior half-sheet near a transverse intersection and U1's own boundary derivatives.

The actual U2 is the unique exterior Dirichlet field for the entire ellipsoid, with every wall zero. It is not set equal to an arbitrary extension of the sphere series. To specify its response exactly without pretending that ellipsoidal separation has solved the matching problem, use the full relation below.

## Full outer-sphere relation, with every kernel retained

Choose R>2a. Put Omegaj=B_R minus closure(Dj), Vj={u in H1(Omegaj):u=0 on Gammaj}, and X=H^(1/2)(Sigma_R). A smooth fluid collar at the entire outer sphere supplies bounded lifts Rj:X->Vj. Let

    aj(u,w)=integral_Omegaj (grad u.grad conjugate(w)-k^2*u*conjugate(w)).

Define Cj as all (v,eta) for which some u in Vj has outer trace v, solves aj(u,z)=0 for all z in H0^1(Omegaj), and <eta,phi>=aj(u,Rj phi). The normal on Sigma_R is radial outward from Omegaj. This includes every zero-Dirichlet solution.

For precision, define the entire resonant space

    Hj={h in H0^1(Omegaj):aj(h,z)=0 for all z in H0^1(Omegaj)},
    <Nj h,phi>=aj(h,Rj phi).

The fixed smooth-domain Fredholm alternative gives

    dom(Cj)={v:<Nj h,v>=0 for every h in Hj},
    Cj(v)=Lambda_j^reg v + Nj Hj.

Here Lambda_j^reg is the conormal of the solution selected L2-orthogonal to Hj, defined only on the displayed domain. This is a relation, not an everywhere-defined interior DtN inverse. The derivation is the same energy-lift/Fredholm argument proved in C096 P2, now on an enclosing whole sphere with no port edge. It is restated rather than importing C096's nested shared-wall emptiness claim.

For the actual free-space outgoing DtN,

    Lambda_out Y_lm = k*h_l'(kR)/h_l(kR)*Y_lm.

The total field satisfies

    dr U = Lambda_out v+b_p,
    b_p=(dr-Lambda_out)p,
    (b_p)_lm=-4*pi*i^(l+1)/(k*R^2*h_l(kR))*conj(Y_lm(d)).

In particular b_p is not zero: the l=0 coefficient is already nonzero. The load cannot be changed by selecting an interior eigenfunction or choosing a different response field. The exact pair-matching system is

    v in dom(C1) intersection dom(C2), h1 in H1, h2 in H2,
    (Lambda_1^reg-Lambda_out)v+N1*h1=b_p,
    (Lambda_2^reg-Lambda_out)v+N2*h2=b_p.

This system is equivalent to two actual same-data fields. Necessity follows by restriction. For sufficiency, reconstruct the common outside field as p plus the outgoing solution with trace v-p on Sigma_R, and glue each interior witness using its equal trace and radial conormal. Standard H1 gluing gives a weak Helmholtz field in the whole own exterior, preserving zero traces on every material wall. Exterior uniqueness identifies it with the actual Uj. No material is cut by Sigma_R, so no edged-port simplification is hidden.

The new substantive restriction is not this relation formula: PROOF.md shows that this entire affine intersection is empty for the selected pair, because equality would force a constant rational normal angle on an explicit crossing arc whose angle varies. This excludes every mode and every resonant choice simultaneously, for every original k,d. There is no finite-mode residual or numerical near-root.

## Source scope

The all-mode exterior expansion and energy relation arguments are reproduced from exact definitions and the frozen C0964.1/P2/P3 framework. The crossing-angle proof is independently derived. No part of C095's torus section, old spectral retuning, shared-wall T/P conclusion, or candidate E is invoked. The precise boundary-continuation dependency is stated and checked in PROOF.md and DEPENDENCY_SCOPE.md.
