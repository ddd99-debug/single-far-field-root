# Independent verification result

Terminal verdict: AUDIT_FAILED

Run: 20260913T044925Z_0bfcd2b937d3  
RH_MODE: AUDIT_RH  
History visibility: the submitted statement/proof, local verification instructions, run-local evidence, and directly retrieved primary literature only.  
Mathematical helpers: gpt-6-astra / ultra, independently checking allocated dependencies. Root reconstructed and adjudicated the finding.

The native result is [verification.json](verification.json), with verdict "wrong", one critical error and no additional gaps. The first failure is in Section 5, when the axisymmetric integral equation (15) is applied to the supplied complete first field W. Its entire incidence qdot is not required to be axisymmetric. The resulting quadratic target assertion (18) is false under the written assumptions.

## Scope of the accepted deductions

The explicit definition of A_tau^p in Section 0 uses only Y_l0. Sections 0--4 establish the actual outgoing propagation result on these zonal spaces under their stated geometry, exterior-inverse certificate and strict width margins. The axisymmetric incidence application (16)--(17) is supported. This finding does not contest those deductions.

The proof's "whole-wall" condition is read as U_a=U_b=0, as expressly invoked in its later whole-zero-wall calculation. Even imposing both zero traces does not remove the counterexample below.

## Exact counterexample to the unrestricted quadratic clause

### Statement tested and hypotheses

The tested claim is that every supplied complete first field W=qdot+sdot satisfying W_i=-h_i partial_nu U, with globally entire incidences and the given real zonal velocities and spare widths, produces K_b-E K_a in the zonal target A_T^p.

Keep the original fixed k>0. Let alpha<beta be the first two positive zeros of the spherical Bessel function j_1. Define physical radii

    a=alpha/k,  b=beta/k,  Q=alpha/beta,

and use Phi(w)=b w. Write rho=|x| for physical radius, mu=x_3/rho, and Y_lm for the ordinary spherical harmonics; Y_l0 are precisely the zonal harmonics used in the submitted spaces.

The geometry is a regular concentric spherical shell, with M=b, J=b^2 and no axis singularities. Under the complex rotations in Section 1, X_z=X_1 identically, hence a_z-a_0=0. Thus the certificate holds for every finite H. One can choose sigma>0 and delta>0 and then H>sigma+log(beta/alpha)+4delta, with all geometric margins.

### Actual total field and real velocities

Take

    U(rho,omega)=j_1(k rho)Y_10(omega),  q=U,  s=0,
    h_a=0,  h_b=mu.

The regular solid Bessel harmonic q is a globally entire axisymmetric Helmholtz solution. It vanishes on both entire walls and is nonzero in the shell. Its scattered part is zero, which is outgoing. Both h_i are real and have finite zonal expansions, hence satisfy every finite spare-width requirement.

The obstacle-outward normal is increasing rho at each sphere, so

    gamma_i=k j_1'(k r_i)Y_10.

### Construction of the complete first field

Expand the finite zonal product

    mu Y_10 = c_0 Y_00 + c_2 Y_20.

For n=0,2 define

    phi_n(rho)=j_n(k rho)y_n(alpha)-y_n(k rho)j_n(alpha).

Then phi_n(a)=0. At any positive root z of j_1, the elementary identity sin(z)=z cos(z) gives

    j_0(z)=cos(z) != 0,       y_0(z)/j_0(z)=-1/z,
    j_2(z)=-cos(z) != 0,      y_2(z)/j_2(z)=2/z+3/z^3.

The first ratio is strictly increasing and the second strictly decreasing for z>0. Therefore phi_0(b) and phi_2(b) are nonzero. No shell Dirichlet inverse is assumed.

Define the finite zonal physical Helmholtz field

    W_p(rho,omega)
      = -k j_1'(beta) sum_{n=0,2} c_n phi_n(rho)/phi_n(b) Y_n0(omega),

and then set

    W = W_p + j_1(k rho)Y_11.

The added m=1 field vanishes at both walls. Thus

    W_a=0=-h_a gamma_a,
    W_b=-mu k j_1'(beta)Y_10=-h_b gamma_b.

Every radial term in W_p is a finite linear combination A j_n+B y_n. Since H_n=j_n+i y_n,

    A j_n+B y_n = (A+iB)j_n-iB H_n.

Consequently W has a globally entire incidence qdot plus a finite outgoing scattered field sdot, defined throughout the actual inner exterior. It is a complete physical field, not a prescribed boundary surrogate or a formal jet. The nonzonal regular harmonic is smooth at both physical axes. The supplied assumptions do not require qdot to be axisymmetric.

### Failure of the claimed target

With the exact physical curvature convention, H_b=2/b. Since h_a=0,

    K_a=0,   E K_a=0.

All terms in K_b involving U and W_p are zonal. Its m=1 component is exactly

    (K_b)_{m=1}=2 mu k j_1'(beta)Y_11.

Positive zeros of j_1 are simple: a simultaneous zero of j_1 and j_1' would force the radial ODE solution to vanish identically. Also mu Y_11 is a nonzero degree-2, m=1 spherical harmonic up to normalization. Therefore

    K_b-E K_a=K_b is not zonal,
    K_b-E K_a is not in the explicitly defined A_T^p.

Constant spherical gauge factors cannot change this fact. The flux identity (19) still holds; the nonzonal component pairs to zero with zonal gamma_b. Flux compatibility therefore does not repair target membership.

## First false implication and repair

The first unsupported implication is:

    zonal values W_i=-h_i gamma_i and an entire qdot
      => the complete W and its normal traces lie in the zonal spaces covered by (15).

The example above makes the consequent false. The same error produces the false quadratic conclusion (18). It is recorded once as critical error F1; the initial missing-hypothesis observation was refined into this exact counterexample, not counted as a second gap.

A corrected scoped theorem may explicitly require W, or qdot, to be axisymmetric about d. This is a change to the stated hypothesis and must be made openly. Under that restriction the spare-width argument has a valid allocation: solve for U at +4delta, obtain gamma_U at +3delta, solve for W at +3delta, obtain gamma_W at +2delta, and form the products at the base widths. Retaining unrestricted W instead requires a different theorem in fully indexed spaces and a corresponding nonaxisymmetric PDE argument; silently redefining A_tau^p is not a repair of this proof.

## External reference check

The required arXiv theorem search was performed first. It returned related DtN results but not Taylor's exact cited text. The subsequent direct primary-source check matched the interior Laplace principal-symbol and order-zero comparison in Section 2.2, equations (2.2.6)--(2.2.10). The source's refined remainder-symbol proof is referred to a book, as the submission states. This reference is background, not a premise for the outgoing analytic estimate. [Michael Taylor, The Dirichlet-to-Neumann Map and Fractal Variants](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf).

## Dependencies and reproduction

The counterexample uses only finite spherical harmonics, the elementary j_1 root identity, the radial j_n/y_n formulas, their recurrence for n=2, elementary two-by-two determinants, and H_n=j_n+i y_n. Each needed identity and boundary substitution is displayed above. No numerical root approximations, truncation estimates, installed package, or formal proof is claimed or needed.

Reproduce by choosing the exact first two roots of tan(z)=z after z=0, checking the two displayed radial ratios, substituting the finite W_p formula at a and b, and projecting K_b onto m=1. The full submitted input is preserved in prompt.md. The sequential and reference audit records are in ../../memory/20260913T044925Z_0bfcd2b937d3/, including an explicit correction of the initial overly broad symmetry reading.

No frozen source, Git branch, other workspace, canonical control file or Goal status was changed. The example uses an entire degree-1 incidence; it is not an original coefficient-one plane-incidence counterpair. The original full mathematical target remains unresolved.

