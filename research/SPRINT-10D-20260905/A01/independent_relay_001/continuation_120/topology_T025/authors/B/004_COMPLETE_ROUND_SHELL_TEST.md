# Complete spherical-shell test of the transverse-current tensor

AUTHOR_RESEARCH. Exact all-parameter shell calculation, not a new original-target or general radial theorem. The known uniqueness of concentric sphere scattering is not claimed as new. This is the substantive COMPLETE-shell test requested after B001/B002: no arbitrary density/matrix, fixed finite mode list, simple spectrum, multiplicity2, small size or near-seed approximation is used.

## Statement being tested

For every k>0 and 0<a<b, let Omega={a<|x|<b} and let v be ANY complex member of the COMPLETE Dirichlet eigenspace E_k(Omega). On either spherical material wall define q=partial_nu v and C(q) as in B002. Then C(q)=0. Consequently no such v can have its outer normal equal to the actual q_B[p], whose C is strictly positive on d-perp by B001.

The calculation below reduces the tensor to angular order gaps2 and proves that no such pair can resonate in a concentric annulus. It allows all azimuthal modes, accidental resonances at other gaps, and arbitrary finite multiplicity of the complete shell eigenspace.

## 1. Angular reduction on the actual sphere

On |x|=r, write q as its complete spherical harmonic expansion. For two real angular functions u,v define

    K_ij(u,v)=int_S2 [omega_i(u nabla_j v-v nabla_j u)
                       +omega_j(u nabla_i v-v nabla_i u)] domega,

where nabla is the sphere gradient. C(q) is a real linear combination of these skew forms times the true radius factor r, with u,v the real and imaginary parts of q. No source coefficients are free physical normals: q here is the actual normal of the chosen shell eigenfield.

Put M_ij(omega)=omega_i omega_j. Since grad M_ij=omega_i e_j^T+omega_j e_i^T,

    K_ij(u,v)=int grad M_ij . (u grad v-v grad u).

If -Delta_S u=lambda_l u and -Delta_S v=lambda_m v, integration by parts gives

    K_ij(u,v)=(lambda_m-lambda_l) int M_ij u v.                 (B11)

Multiplication by the degree0+degree2 polynomial M_ij maps degree m harmonics into degrees m-2,m,m+2 (where nonnegative). Thus K is zero unless |l-m|=2: same-degree pairs vanish by the eigenvalue difference, including every pair of azimuthal modes in a degenerate degree. This uses the full harmonic orthogonal decomposition, not a prescribed angular cutoff.

## 2. Exact noncoincidence of shell resonances at orders l and l+2

Normalize x=ka, y=kb, so 0<x<y. Let j_l,y_l be real spherical Bessel solutions and h_l=j_l+i y_l. Both orders would resonate exactly if the Bessel vectors at x,y were proportional separately at l and l+2. All h_l(r) are nonzero for r>0 by their Wronskian.

Define

    Z_l(r)=h_(l+2)(r) conj(h_l(r)).

The standard recurrence h_(l+2)=(2l+3)h_(l+1)/r-h_l and h_(l+1)=l h_l/r-h_l' gives

    Im Z_l(r)=-(2l+3)/r^3,
    Re Z_l(r)=[(2l+3)l/r^2-1]|h_l|^2
                     -(2l+3)/(2r) (|h_l|^2)'.

The imaginary sign follows directly from j_l y_l'-j_l' y_l=r^-2. In particular Im Z_l never vanishes.

The complete exact norm polynomial is

    |h_l(r)|^2 = sum_(m=0)^l c_m r^(-2m-2),
    c_0=1,
    c_(m+1)/c_m=(l-m)(l+m+1)(2m+1)/(2m+2)  (0<=m<l).

All c_m are positive. One derivation: the explicit outgoing solution r h_l is exp(ir) times a polynomial in r^-1 of degree l. Its squared norm g satisfies

    g'''+4[1-l(l+1)/r^2]g'+4l(l+1)g/r^3=0.

Insert g=sum c_m r^-2m and normalize its constant term by the outgoing asymptotic; the displayed recurrence follows and terminates at l. This supplies the all-order identity, not a numerical fit.

It follows that

    r^(2l+4) Re Z_l(r)=X_l(r)
       = -r^(2l+2)+sum_(m=0)^l A_m r^(2l-2m),
    A_m=(2l+3)(l+m+1)c_m-c_(m+1),  c_(l+1)=0.

Each A_m>0. Indeed c_(m+1)/c_m=(l+m+1)(l-m)(2m+1)/(2m+2), whose second factor is less than l, whereas 2l+3>l. Therefore

    T_l(r)=r^3 Re Z_l(r)
           =-r+sum_(m=0)^l A_m r^(-2m-1)

is STRICTLY DECREASING on r>0.

If both l and l+2 resonated at x,y, real nonzero constants alpha,beta would give
h_l(y)=alpha h_l(x) and h_(l+2)(y)=beta h_(l+2)(x). Hence Z_l(y)=alpha beta Z_l(x). Taking imaginary parts forces alpha beta=(x/y)^3>0. Taking real parts then forces T_l(y)=T_l(x), contradicting strict decrease. Thus simultaneous l,l+2 resonance is impossible at every positive x<y.

## 3. Complete E, not a two-mode replacement

Dirichlet radial energy gives, for any resonant degree l and its nonzero radial function R,

    int_a^b [r^2 |R'|^2+(l(l+1)-k^2 r^2)|R|^2]dr=0.

Consequently l(l+1)<k^2 b^2. Only finitely many degrees resonate for fixed geometry and frequency, but this is a DEDUCED complete spectrum bound, not a discarded tail. At each resonant l the radial Dirichlet solution space is one-dimensional by ODE uniqueness, while ALL 2l+1 angular modes remain. Resonances at arbitrary other degree gaps are permitted.

Section1 says only distinct degrees at gap2 can contribute to C, and section2 proves such pairs absent. Therefore C(q)=0 on both walls for EVERY v in the complete E. B001's actual source tensor excludes q_B[p] membership. No assumption about the phases or amplitudes of v has entered the zero-tensor identity.

## 4. What this says and does not say

This is an actual complete-shell geometry test: the proposed source inertia FAILS for the whole concentric-shell eigenfield class, at all sizes and frequencies, even in high-multiplicity shells. It is more informative for the tensor mechanism than exhibiting one scalar eigenfunction or checking only a chosen resonant pair.

However, the target is the unrestricted full radial class, and sphere scattering nonmatching is already classical. The angular selection rule uses an actual spherical boundary, and the order-gap argument uses separation on BOTH spherical walls. For a general radial shell these two facts fail. Neither this proof nor continuity near a sphere establishes a uniform whole-class sign. It must not be promoted to new D1 or endpoint progress.

First open arrow: an actual nonspherical full radial shell whose COMPLETE eigenspace/physical data provably enforces or attains the required tensor sign, with a mechanism beyond the lost spherical selection rule. No such object has yet been established in this lane.

## Dependencies and reproduction

All-order radial recurrence, Wronskian, norm-polynomial derivation, harmonic integration by parts and radial energy are included above. Low-order exact polynomial calculations were exploratory checks only; the proof uses the complete recurrence. No external paper/verdict, floating scattering, optimization or numerical continuation is a premise. No verifier submission or independent acceptance is claimed.
