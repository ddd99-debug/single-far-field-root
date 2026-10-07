# 002. Real source/geometry curvature and an affine-repair countertest

## Status

AUTHOR derivation, not final review. This is a substantive test of an outgoing-field interpolation, but its integrated obstruction is a differential form of the OLD optical theorem. It is not promoted as a new J031 realization, uniqueness result or new protected range.

## Precise hypotheses and statement

Take ONE lawful smooth material D and its actual fixed coefficient-one plane-wave field U=p+s on its connected own exterior G. Let nu point into G, q=partial_nu U, and kappa=div_Gamma nu. Suppose a genuine C^2 family of lawful real normal graphs has local parametrization

    x_t=x+t h(x)nu(x)+(t^2/2)a(x)nu(x)+o(t^2),

with h,a real and smooth. Assume its actual fixed-p fields have Eulerian derivatives v=partial_t U_t|0 and w=partial_t^2 U_t|0, smooth to the true boundary in the ordinary shape-calculus sense, outgoing and homogeneous on the reference G. This can be read as a necessary condition on any proposed sufficiently regular family; no new inverse or existence of such a matching family is assumed. All of Gamma is retained.

Use the complete far-field normalization

    v(r theta)=exp(ikr) f_v(theta)/(4pi r)+O(r^-2).

Then

    Im integral_Gamma conjugate(q) w dS
       = 2 Im integral_Gamma conjugate(v) partial_nu v dS
       = k/(8pi^2) integral_S2 |f_v|^2 dtheta.        (002.1)

The left side is independent of the freely chosen REAL second normal acceleration a. If h is nonzero, the right side is strictly positive. Thus a nontrivial first real wall displacement cannot be continued with an affine outgoing field (w=0), or more generally with Im(conjugate(q)w)=0 everywhere on the whole wall.

## Complete calculation

Differentiate the actual zero wall twice, with p fixed. The resulting full traces are

    v=-h q,
    w+2h partial_nu v+a q+h^2 partial_nunu U=0.

The Euclidean Helmholtz equation in boundary normal coordinates gives

    partial_nunu U=-kappa q,

because U and its tangential Laplacian vanish on the complete original wall. Consequently

    w=-2h partial_nu v-aq+kappa h^2 q.

Multiplication by conjugate(q) and taking imaginary parts eliminates BOTH real geometric terms:

    Im(conjugate(q)w)=-2h Im(conjugate(q)partial_nu v)
                         =2 Im(conjugate(v)partial_nu v).

Green's first identity on B_R minus closure(D) has inner outward normal -nu. Its imaginary part gives

    Im integral_Gamma conjugate(v)partial_nu v
       = Im integral_|x|=R conjugate(v)partial_r v.

The full outgoing expansion, not a projection, makes the right side tend to k/(16pi^2) integral_S2 |f_v|^2. This proves (002.1) with its displayed sign.

Strictness does not divide by q. An actual q cannot vanish on any open own-wall patch: zero extension of U through such a patch would be homogeneous and zero on its material side, hence zero by local elliptic continuation, and then throughout connected G, contradicting its unit incident plane at infinity. A nonzero smooth h is nonzero on an open patch, so hq is not identically zero. If f_v were zero, all outgoing modes vanish; exterior continuation gives v=0, contradicting v=-hq. Thus the quadratic form is positive for every nonzero real h. This is not a uniform coercivity estimate.

## Actual source and interior kernel

M001 gives the first material source derivative dotq+kappa hq=-Lambda_D(hq), with the moving double layer retained. It agrees with v=-P_D(hq). Formula (002.1) uses the ACTUAL q and the complete exterior fields, not a freely assigned complex density. An interior Dirichlet-kernel density changes neither the exterior v nor w and does not pay this nonzero second-order phase term. Section 001 identifies exactly why that density is not an additional physical normal when the whole internal-p identity is enforced.

No interior nonresonance is used. No new wall is silently omitted: a proposed family that changes topology, loses reach or creates walls lies outside this C^2 normal-graph test and must pay its own complete realization.

## What this really tests, and the failed arrow

An attempted correction U_t=U+t v with an admissible first-order real h has w=0. Equation (002.1) rejects it unless h=0. Merely adding real second-order wall acceleration cannot repair this failure. A genuinely nonmultiplicative construction must supply a nonzero outgoing acceleration with exactly the required phase pairing, plus all pointwise wall equations.

For a hypothetical matching PAIR, apply (002.1) separately on each own entire wall. If the first variations have equal full exterior fields, their radiation norms are equal, so the two left sides must agree. This supplies no contradiction: the common positive quantity cancels in the pair difference. In particular it cannot exclude two distinct endpoints with identical fields, or prohibit a curved path whose field eventually returns. The first unproved implication is from these compatible necessary curvature identities to a complete off-diagonal source/geometry realization or incompatibility. No such implication is established here.

## Optical-theorem calibration, preventing a novelty overclaim

For actual lossless sound-soft scattering with this normalization the exact optical theorem is

    Im f(d)=alpha ||f||^2,    alpha=k/(16pi^2).

It follows directly by integrating the imaginary flux of p+s through a large sphere; equivalently it is the extinction/radiation balance. Differentiating it twice along an actual family gives

    Im f''(d)-2alpha Re <f,f''>=2alpha ||f'||^2.

Thus the positive response to acceleration has a familiar conservation-law origin. Even without a differentiable wall family, two distinct actual far fields f0,f1 have an affine interpolant f_t=(1-t)f0+t f1 satisfying

    Im f_t(d)-alpha||f_t||^2
       =alpha t(1-t)||f1-f0||^2>0,  0<t<1.

It cannot itself be an actual lossless sound-soft far field for the same incident plane. This is a useful faithful countertest of an AFFINE interpolation proposal; it is an OLD forward constraint, not new discovery of a physical J031 obstruction. When f0=f1, it is zero and says nothing about whether the geometries differ.

## Dependencies, limitations and reproduction

Only chain-rule wall differentiation, the full Euclidean Helmholtz equation, Green's identity, outgoing all-mode uniqueness, and the explicit C^2-family hypothesis enter the carrying calculation. No spectrum has been simplified; no field is evaluated in another solid; no finite harmonic approximation is made. Pointwise second-order phase equations are stronger than their integral, and the integral's satisfaction is not sufficient.

Reproduce (002.1) from the four displayed boundary/flux equations. This is analytic, with no numerical or symbolic tool claim. Independent cold review and fresh service have not been requested by this author; no acceptance is asserted.
