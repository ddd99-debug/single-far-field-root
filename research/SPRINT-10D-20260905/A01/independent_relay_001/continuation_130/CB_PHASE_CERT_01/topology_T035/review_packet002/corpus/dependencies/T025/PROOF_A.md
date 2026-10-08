# Complete proof of the declared coaxial-prolate statement

All calculations are in normalized coordinates k=1,d=e3; physical coordinates are restored at the end. A real angular basis is used. Throughout, the farfield convention is s(r omega)=exp(ir)F(omega)/r+O(r^-2). If the project convention includes 1/(4pi), its farfield is 4pi F; equality is unchanged.

## 1. Fixed-domain forward facts and the exact required norm

For any fixed smooth bounded material with connected exterior, the sound-soft outgoing exterior Dirichlet problem at a positive real frequency has a bounded map P:H1/2(boundary D)->H1 on each fixed truncated exterior, and physical normal DtN Lambda:H1/2->H-1/2. These are complex-linear forward operators, not real shape-control inverses. No global unweighted H1 assertion for a radiating 1/r field is made.

Here are the standard ingredients used in this proof. Enclose the material in a sphere and impose the COMPLETE outgoing spherical DtN on that sphere. Its l,m multiplier is h_l^(1)'(R)/h_l^(1)(R), for every l,m, and equals -(l+1)/R+O((l+1)^-1). Nonvanishing follows from the radial Wronskian. Subtracting the exterior Laplace DtN is a compact map H1/2->H-1/2. The volume form with a sufficiently large positive mass and the negative Laplace DtN term is coercive; the Helmholtz mass and remaining outer term are compact perturbations. The resulting truncated variational operator is Fredholm of index zero. A homogeneous solution extends by that exact DtN as an outgoing solution outside the sphere. The imaginary Green identity gives zero radiative flux and hence zero farfield. The all-mode outgoing expansion then gives zero outside the sphere, and unique continuation gives zero on the entire connected exterior. Thus the operator is invertible with a finite fixed-geometry norm. A bounded trace lifting gives the nonhomogeneous Dirichlet solution. Its normal trace is bounded in H-1/2 by Green's weak conormal formula and the H1 bound. Smooth data give smooth fields up to the material wall by local elliptic regularity. The farfield is smooth in angle.

These standard Sobolev trace, compact embedding, elliptic regularity, unique-continuation and compact self-adjoint spectral facts are the functional-analytic dependencies, with exactly the smooth real domains just specified. No uniform bound over degenerating spheroids or nonlinear moving-domain inverse is used. In the original scattering problem the total field on the outer sphere has the nonzero forcing (partial_r-Lambda_out)p; equivalently the scattered field has boundary -p on the material. The total field is never assumed outgoing.

## 2. Complete prolate angular system

First center the spheroid at zero. Fix f>0 and a>1 and set

    rho=f sqrt((xi^2-1)(1-eta^2)),   z=f xi eta,
    xi>1, -1<=eta<=1.

The surface xi=a is the entire prolate wall. Rotation invariance of this wall and of p=exp(iz), followed by exterior uniqueness, makes its actual response axisymmetric. This is a symmetry of the actual source and problem, not deletion of modes from a nonsymmetric problem.

The axial Helmholtz equation, multiplied by f^2(xi^2-eta^2), is

    partial_xi[(xi^2-1)partial_xi U]
      +partial_eta[(1-eta^2)partial_eta U]
      +f^2(xi^2-eta^2)U=0.                         (2.1)

The metric factors are h_xi=f sqrt((xi^2-eta^2)/(xi^2-1)),
h_eta=f sqrt((xi^2-eta^2)/(1-eta^2)),
h_phi=f sqrt((xi^2-1)(1-eta^2)). Substitution in the orthogonal-coordinate divergence formula gives (2.1).

On the axial subspace of L2(S2), identified up to 2pi with L2(-1,1), use the regular spherical domain of

    A_f S = -[(1-eta^2)S']' + f^2 eta^2 S.

This is the Legendre operator plus a bounded nonnegative smooth real potential. Its shifted inverse is compact; the min-max principle and the complete compact self-adjoint spectral theorem give a complete real orthonormal basis S_n and eigenvalues

    n(n+1)<=lambda_n<=n(n+1)+f^2, n=0,1,... .       (2.2)

The domain excludes logarithmic endpoint solutions. Elliptic regularity on S2 gives smooth regular endpoint solutions and polynomial-in-n bounds in every fixed Sobolev order. The scalar regular-singular equation also gives endpoint power series. A regular nonzero solution cannot vanish at either endpoint: integrating [(1-eta^2)S']'=(f^2 eta^2-lambda)S from that endpoint, and using zero endpoint value and flux, bounds the local supremum by C epsilon times itself. It is zero for sufficiently small epsilon and then identically zero by ODE uniqueness. For two regular solutions at the same eigenvalue, (1-eta^2)(S T'-S'T) is constant and zero at the endpoint, so they are proportional. Thus angular eigenvalues are simple and we fix S_n(1)>0. This does not assert simple three-dimensional shell eigenvalues.

## 3. Radial regular and outgoing solutions; actual plane projections

The radial equation is

    [(xi^2-1)u']'+(f^2 xi^2-lambda_n)u=0.           (3.1)

It has a unique regular solution P_n at xi=1 with P_n(1)=1. Existence and uniqueness follow either by the regular Frobenius series or the integral equation with zero endpoint flux. Every solution regular there is a multiple of P_n; the other local solution has a logarithm.

There is a unique outgoing solution H_n normalized by

    H_n(xi)=exp(if xi)/xi+O(xi^-2),
    H_n'(xi)=if exp(if xi)/xi+O(xi^-2).             (3.2)

For completeness let Z=sqrt(xi^2-1)H_n. Its equation is Z''+[f^2+Q_n(xi)]Z=0 with
Q_n=(f^2-lambda_n)/(xi^2-1)+1/(xi^2-1)^2, integrable at infinity. The outgoing Volterra equation with sine kernel constructs Z on a far tail and gives (3.2); ODE continuation extends it to every xi>1. The incoming conjugate has opposite nonzero Wronskian, giving uniqueness of the outgoing branch.

Real coefficients conserve

    (xi^2-1) Im(conj(H_n)H_n')=f>0.                (3.3)

In particular H_n never vanishes at real xi>1. Near xi=1 write

    H_n(xi)=B_n log(xi-1)+O(1).                    (3.4)

The Frobenius expansion here includes analytic and analytic-times-log factors, with P_n(1)=1. B_n is nonzero: if zero, H_n is regular at1 and its flux there is zero, contradicting (3.3). The Wronskian with P_n gives the exact identity

    2B_n=(a^2-1)[P_n(a)H_n'(a)-P_n'(a)H_n(a)].     (3.5)

Define the actual incident projection

    I_n(xi)=integral_-1^1 exp(if xi eta) S_n(eta)deta.

Projecting (2.1), including the regular zero endpoint flux, gives (3.1). I_n is analytic at1, so I_n(xi)=I_n(1)P_n(xi). It also satisfies |I_n(X)|<=sqrt(2) for every real X. Two integrations by parts give, for each fixed n,

    I_n(xi)=[S_n(1)exp(if xi)-S_n(-1)exp(-if xi)]/(if xi)
               +O(xi^-2),                         (3.6)

with the corresponding differentiated expansion. The incoming coefficient is nonzero since S_n(-1)!=0. It is fixed by the coefficient-one original plane.

Let w_a be the actual scattered response of the spheroid. Projection of its complete outgoing farfield on the xi-surfaces gives an outgoing solution of (3.1): r=f xi+O(xi^-1), and the polar direction equals eta+O(xi^-2). Therefore its coefficient is a multiple of H_n. The entire zero wall at xi=a gives, on the actual exterior xi>=a,

    (w_a)_n(xi)=-I_n(a) H_n(xi)/H_n(a).             (3.7)

This is projection of the existing physical forward solution. No series reconstruction or evaluation of an unknown physical field inside its solid has been assumed. The radial functions below xi=a are explicit ODE solutions used to construct a source representation, not assertions that the physical solid is fluid.

## 4. All-order source coefficient estimates

We prove that

    d_n=B_n I_n(a)/H_n(a)                          (4.1)

decays faster than every fixed exponential in n, for each fixed f,a.

First put tau=arcosh xi. The regular equation becomes

    P_tautau+coth(tau)P_tau=(lambda_n-f^2 cosh^2(tau))P,
    P(0)=1, P_tau(0)=0.

On the fixed interval [1,a], its double-integral equation and sinh(v)/sinh(s)<=1 for v<=s bound |P| by cosh(K tau), where K^2=lambda_n+f^2 a^2. The differentiated integral equation bounds P_tau by K sinh(K tau). Since a>1 is fixed,

    |P_n(a)|+|P_n'(a)|<=C_a(1+n)exp(C_a n).        (4.2)

Fix an arbitrary real X>a and m=floor(n/2). For sufficiently large n,
lambda_n-f^2 X^2>=m(m+1). The regular integral equation has nonnegative kernel on [1,X]. Iteration, or comparison of its convergent Volterra series, yields P_n(X)>=Legendre_m(X)>0. The generating-series integral for the Legendre polynomial gives

    Legendre_m(X)=pi^-1 integral_0^pi
       (X+sqrt(X^2-1)cos theta)^m dtheta
       >=(1/3)(X+(1/2)sqrt(X^2-1))^m.              (4.3)

Using |I_n(X)|<=sqrt(2), I_n=I_n(1)P_n and (4.2), we obtain

    |I_n(a)|<=3sqrt(2) C_a(1+n)exp(C_a n)
                    (X+(1/2)sqrt(X^2-1))^-floor(n/2).

Choose X large enough for any specified M>0, then take n above its finite threshold. Absorbing the finitely many smaller n into a constant proves

    |I_n(a)|<=C_{M,f,a} exp(-Mn) for every M>0.     (4.4)

Next, the fixed physical DtN bound from Section1 controls H_n'(a)/H_n(a). The outgoing field H_n(xi)S_n(eta)/H_n(a) has whole boundary value S_n. Its physical normal is h_xi(a,eta)^-1[H_n'(a)/H_n(a)]S_n. This metric factor and its inverse are smooth and bounded on the complete spheroid. Pullback by its smooth sphere parametrization preserves the Sobolev trace norms. From (2.2) and interpolation,

    ||S_n||_H1/2<=C(1+n)^1/2,
    ||S_n||_H-1/2>=c(1+n)^-1/2.                  (4.5)

The lower bound follows by the L2 self-pairing and the upper bound; the surface parametrization can equivalently use a fixed smooth positive density in the pairing. Thus

    |H_n'(a)/H_n(a)|<=C_{f,a}(1+n).

Equations (3.5),(4.2) yield

    |B_n/H_n(a)|<=C_{f,a}(1+n)^2 exp(C_a n).        (4.6)

Together with (4.4), this proves the asserted decay of d_n. No uniformity as a approaches1 or f varies to infinity is claimed. Only ordinary fixed-geometry forward data were used; no real matching inverse, old-section bound or finite truncation is present.

## 5. Exact whole-wall source realization, with both focal endpoints controlled

Define on [-f,f]

    h(f eta)=sum_{n=0}^infinity d_n S_n(eta).        (5.1)

All fixed Sobolev orders converge by the polynomial eigenfunction bounds and the preceding arbitrary-exponential decay. The sum is smooth up to the angular endpoints (axisymmetric smooth spherical functions have smooth eta profiles here; alternatively use the regular endpoint equation and its differentiated coefficient bounds). In particular it is bounded, Lipschitz on the interval, and L2, with

    ||h||_L2(-f,f)^2=f sum_n |d_n|^2<infinity.

Consider the explicit field

    w_h(x)=integral_-f^f h(t) exp(i|x-te3|)/|x-te3|dt.

It is outgoing and homogeneous off the closed focal segment, and is smooth on every real compact set separated from it. For each xi>1, project it on S_n. That projection is an outgoing solution of (3.1), hence c_n H_n(xi). We now determine c_n without an unproved endpoint-flux interchange.

For real prolate coordinates there is the exact elementary Newton-kernel identity

    integral_-f^f dt/sqrt(rho^2+(z-t)^2)
       =log((xi+1)/(xi-1)).                        (5.2)

It follows by evaluating the two asinh endpoints (or their limiting logarithms on the axis), using the focal distances f(xi+eta), f(xi-eta). It holds including eta=+/-1 by the limit. Since |exp(iR)|=1, (5.2) gives a uniform angular majorant |w_h|<=||h||_infinity log((xi+1)/(xi-1)).

Fix eta strictly between -1 and1 and let epsilon=xi-1 decrease to zero. Then z=f xi eta remains inside the source interval. Replace h(t) by h(z) in the Newton integral: the error is bounded by 2f times the Lipschitz constant, since |t-z|/sqrt(rho^2+(z-t)^2)<=1. Replacing exp(iR) by1 makes another bounded error, since |exp(iR)-1|<=R. Finally h(z)->h(f eta). Therefore

    w_h(xi,eta)/log(epsilon) -> -h(f eta).          (5.3)

The uniform logarithmic majorant and bounded S_n permit dominated convergence in the angular projection; the endpoint values have measure zero and are controlled by the same majorant. Equations (3.4),(5.1),(5.3) give

    c_n B_n=-d_n,
    (w_h)_n(xi)=-d_n H_n(xi)/B_n
               =-I_n(a)H_n(xi)/H_n(a).             (5.4)

Every B_n is nonzero. On xi=a, these are exactly the complete coefficients of -p. Completeness in L2 and smoothness of the explicit separated-source field imply w_h=-p on the ENTIRE real wall, pointwise as well as in trace. Exterior uniqueness identifies w_h=w_a on the whole actual exterior. No independently assigned Cauchy flux or deleted wall source is used. All angular degrees have been retained.

## 6. Full support of the density

The series (5.1) is real analytic on the OPEN interval (-f,f). To justify the claim, take any compact complex neighborhood of a compact interior eta interval that avoids +/-1. The angular equation has analytic coefficients there. At an interior real base point the normalized S_n and S_n' have polynomial bounds in n, from the elliptic bounds. Write its first-order system for (S_n,S_n'/(1+n)); along fixed complex paths its matrix is bounded by C(1+n). Gronwall gives at most C(1+n)^p exp(C n) growth on that neighborhood. The arbitrary-exponential decay of d_n gives normal holomorphic convergence. This argument is local on compact subintervals and does not presume endpoint analyticity.

h is not identically zero. Otherwise its scattered field vanishes, whereas the plane exp(iz) never vanishes at a real point and cannot meet the whole Dirichlet wall. A nonzero analytic function on a connected interval cannot vanish on an open subinterval. Thus its zero extension has essential/distributional support EXACTLY [-f,f]. The argument applies to complex-valued analytic h; it does not assume any fixed phase or sign.

For a spheroid centered at z0 e3, the same unchanged incident plane gives

    h_{z0,f,a}(t)=exp(i z0) h_{0,f,a}(t-z0),

supported exactly on [z0-f,z0+f]. The translation phase is forced by p, not an independently adjustable illumination.

## 7. Farfield identifies the focal segment

For a compact L2 line density, which is also L1, the complete outgoing farfield of w_h is

    F(omega)=integral_R h(t)exp(-i omega3 t)dt.       (7.1)

The farfield expansion follows by Taylor expansion of the explicit kernel at large radius uniformly in angle on the fixed compact support, with an integrable uniform remainder. Its right-hand side is an entire function of s=omega3.

If two physical spheroids have equal complete farfields, the Fourier transforms of their zero-extended densities agree for every s in [-1,1]. The identity theorem gives agreement for all complex s. Fourier injectivity gives equality of the densities almost everywhere. One can avoid a Fourier theorem black box here: all moments of their compactly supported difference vanish; polynomials are dense in L2 on a common compact support interval, so that L2 difference is zero.

Their essential supports are equal. Section6 therefore implies

    [z1-f1,z1+f1]=[z2-f2,z2+f2],
    z1=z2, f1=f2.                                  (7.2)

This comparison uses only explicit source representations already identified on each OWN exterior. It does not evaluate an opponent's unknown field inside solid, nor require the two original spheroids to be nested.

## 8. The remaining same-focus case: reconstructed confocal obstruction

Suppose the remaining size parameters differ; write a<b. Translate to their common center, retaining the same fixed nonzero phase exp(i z0). Equality of their line densities, already proved, identifies their explicit total fields throughout the complement of the common focal segment. In particular the actual field has zero complete traces on both xi=a and xi=b.

Project this common field onto S_n and call the result v_n. It satisfies (3.1), v_n(a)=v_n(b)=0, and differs from the fixed plane projection exp(i z0)I_n by an outgoing multiple of H_n. Choose any n with lambda_n>f^2 b^2, which exists by (2.2). Multiplication by conj(v_n) and integration by parts gives

    integral_a^b [(xi^2-1)|v_n'|^2
                     +(lambda_n-f^2 xi^2)|v_n|^2]dxi=0.

Both coefficients are positive, so v_n=0 on this interval and then identically by radial ODE uniqueness. But exp(i z0)I_n has the nonzero incoming coefficient in (3.6), and an outgoing multiple of H_n cannot cancel it. This is a contradiction. It does not require any assertion about low-mode resonance, complete shell multiplicity or simple eigenvalues. It is the old confocal high-order mechanism, reproduced here in full.

Hence a=b as well as (7.2). The two materials coincide.

## 9. Physical restoration and limits of the conclusion

Each normalized material is the positive affine image of the unit ball, with smooth complete boundary and connected exterior. Scaling/rotation x=Oy/k preserves these facts and the equality/difference of materials; the incident becomes the original exp(ik d.x). Positive k changes neither the proof nor the single fixed illumination. In particular the selected materials satisfy SC and CB, but the theorem only concerns this prolate subclass.

No assertion has been proved about a second NONSPHEROIDAL zero wall of a prolate field, general radial analytic walls, general connected materials, an original-plane counterexample, or global CB/SC uniqueness. No numerical residual or finite-source approximation is used. The finite-jet/Gram constructions and shell-tensor sign countertest outside this packet are not dependencies. The declared theorem is exactly the statement in STATEMENT_A.md.
