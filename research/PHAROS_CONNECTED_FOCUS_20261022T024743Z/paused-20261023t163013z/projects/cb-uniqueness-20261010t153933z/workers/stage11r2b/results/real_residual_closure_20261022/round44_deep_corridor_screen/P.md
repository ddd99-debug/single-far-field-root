# R44 complete proof attempt for the screening candidate

AUTHOR_RESEARCH / UNVERIFIED. The proof does not establish the requested
deeper continuation. The conditional wall clause keeps that missing premise
visible; the spectral and complete-torus statements do not require it.

## 1. An exact form on the complete shell

Scale x to kx, so the major radius is 32, the outer minor radius is 8 and
the inner minor radius is beta. Set

 rho=32+s cos(theta), z=s sin(theta), beta<s<8,

with both theta and the azimuth phi periodic of period 2pi. For a smooth
Dirichlet test u, first put v=sqrt(rho)u in the meridian (rho,z), then
put w=sqrt(s)v in polar coordinates about (32,0). Integration by parts,
using the zero radial endpoint traces and periodic angular traces, gives

 ||u||²_L2(Omega)= integral |w|² ds dtheta dphi,

 integral_Omega |grad u|²
 = integral [ |w_s|²+s^-2|w_theta|²+rho^-2|w_phi|²
              -(1/(4s²)+1/(4rho²))|w|² ] ds dtheta dphi.     (P1)

For example the first conjugation is
integral rho|u_rho|²=integral(|v_rho|²-|v|²/(4rho²));
the second is integral s|v_s|²=integral(|w_s|²-|w|²/(4s²)).
The z derivative and both angular energies give the remaining terms.
There is no coordinate singularity: s>=beta>0 and rho>=24.
Density extends (P1) to H¹_0. Every azimuthal and meridional mode is present.

The potential V=1/(4s²)+1/(4rho²) satisfies

 1/256+1/6400 <= V <= 1/(4beta²)+1/2304.                  (P2)

The interval Dirichlet inequality in s has constant pi²/(8-beta)².
Dropping only nonnegative angular energies and using the upper bound in
(P2) gives the lower estimate in (1). For the upper estimate use the
admissible test w=sin(pi(s-beta)/(8-beta)), independent of BOTH angles,
and the lower bound in (P2). These are Rayleigh bounds for the actual full
operator. In particular an upper bound strictly below one proves that
the actual first eigenvalue is below one.

For completeness the variational eigenvalues used here are attained and
discrete. The positive derivative terms in (P1), plus an L² term, control
the ordinary H¹ norm on the fixed periodic rectangle, since s<=8 and
rho<=40. Expansion into radial sine and angular Fourier functions shows
that a bounded H¹ set has uniformly small L² tails, hence compact L²
embedding. The closed form with the bounded potential therefore has the
usual discrete variational spectrum; finite-dimensional minimization and
compactness give the Rayleigh/min-max characterizations used below.

## 2. The second axisymmetric eigenvalue retains the complete meridional tail

On the invariant subspace w_phi=0, let T0 be the positive form
integral(|w_s|²+s^-2|w_theta|²). Its lowest comparison function is the
radial first sine, constant in theta. In its L² orthogonal complement,
the theta Fourier mode n=0 has no first radial sine and has energy at
least 4pi²/(8-beta)². Each of the infinitely many modes |n|>=1 has energy
at least pi²/(8-beta)²+n²/64. Orthogonality and Parseval give

 lambda_2(T0)>=min(4pi²/(8-beta)²,
                    pi²/(8-beta)²+1/64)
              =pi²/(8-beta)²+1/64.                       (P3)

The last equality uses 8-beta<8 and 3pi²>1. The negative potential in
(P1) is bounded below by minus the upper bound in (P2). The min-max
principle now gives (2). This estimate is for the infinite-dimensional
axisymmetric operator. It is not an estimate for the second eigenvalue
of the unrestricted three-dimensional operator.

At beta_0=243/50 the thickness is 157/50. The elementary bounds
157/50<pi<22/7 give

 pi²/(157/50)²>1,
 pi²/(157/50)² < (1100/1099)²
                 =1+2199/1207801.

Also beta_0>24/5, so

 1/(4beta_0²)+1/2304 < 26/2304=13/1152 <1/64.

Thus the lower bound in (2) exceeds one. Its right side increases with
beta, so this holds throughout [beta_0,8). For the upper bound in (1),

 2199/1207801 <13/3200=1/256+1/6400,

as follows by the integer comparison 7,036,800<15,701,413. Hence the
first eigenvalue at beta_0 is strictly below one. At beta=5, the lower
bound in (1), with pi>31/10, is greater than
961/900-1/100-1/2304>1.
Multiplication by k² restores the physical eigenvalues.

The first eigenvalue is continuous in beta: the affine radial map from
one interval to a neighboring interval pulls the form and mass to one
rectangle with coefficients converging uniformly and common coercivity
after adding an L² term. The Rayleigh characterization then gives upper
and lower continuity bounds. It is strictly increasing as beta increases.
Indeed domain inclusion gives weak monotonicity. Equality for two nested
shells would make a first minimizing eigenfunction of the smaller shell,
extended by zero, a minimizing eigenfunction of the larger shell. Its weak
Euler equation and interior analyticity make it a Helmholtz eigenfunction
there which vanishes on a nonempty open region, hence vanishes everywhere.
This contradicts its normalization. Analyticity and continuation are the
same interior argument supplied in native edce6d1507222d53, proof section 0.
Continuity, strict monotonicity and the two endpoint signs prove the unique
beta_res asserted in S.

## 3. Actual original-plane complete tori remain separated through the crossing

The original B, C_b and p are invariant under rotations about e3. By the
complete outgoing uniqueness in edce6d1507222d53, their actual fields are
axisymmetric. Suppose their full FF4 data agree. Zero-FF uniqueness gives
U_Cb=U_B on G_B. Since Gamma_B lies strictly inside G_Cb, continuity makes
U_Cb zero on Gamma_B, and the physical boundary condition already makes
it zero on Gamma_b. The restriction to Omega_b is therefore in the full
axisymmetric Dirichlet k² eigenspace.

By (2)–(3) this real eigenspace has dimension at most one. The real and
imaginary parts of U_Cb are consequently real-linearly dependent in the
shell. This includes the zero-dimensional case. Some constant phase chi
therefore makes Im(exp(-i chi)U_Cb) vanish throughout the shell. This is
a real Helmholtz solution on the connected G_Cb, so it vanishes on all
G_Cb by interior continuation. On x=t e3, however,

 Im(exp(-i chi)U_Cb(t e3))=sin(kt-chi)+O(t^-1).

Taking kt-chi=pi/2+2pi n and n tending to infinity contradicts its
vanishing. This proves the nonconditional assertion in S2. No physical
cavity modes have been removed: the assertion here concerns the actual
sealed torus C_b, and the axisymmetry follows from its full problem.

## 4. Exactly where the retained-patch argument uses continuation

Under the independent continuation premise in S3, W is axisymmetric:
its rotated version agrees with it on G_B and hence on the connected
continuation domain. If g_b were identically zero, outgoing uniqueness
would identify W with U_Cb on G_Cb, contradicting the argument in section 3.
Its trace is real analytic on the WHOLE connected analytic Gamma_b because
W is assumed analytic through a neighborhood of that whole surface.
The identity theorem for real analytic functions then forbids vanishing
on any nonempty open patch.

If D is contained in closure C_b and has an exposed toroidal patch J,
G_Cb is a connected subset of G_D containing G_B. Equal FF4 first gives
U_D=W on G_B and then on G_Cb by interior continuation. Taking the trace
from that side at J gives g_b=0 there, a contradiction. This applies to
the entire retained-patch class, not just one selected point or path.

This argument cannot be made unconditional by dropping the W premise.
An outgoing Helmholtz solution with arbitrary smooth Dirichlet data on an
analytic surface is analytic in the OPEN exterior, but the data need not
be real analytic. For an explicit countertest on Gamma_b, let
h(t)=exp(-1/t) for t>0 and h(t)=0 for t<=0, and prescribe
f(theta,phi)=h(cos(theta)-1/2). This is smooth and nonzero near theta=0,
but zero on the open patch cos(theta)<1/2. Native edce supplies the unique
outgoing exterior Dirichlet solution P_b f, analytic in the open exterior
with trace exactly f. Its trace vanishes on that patch without vanishing
globally. It is not the original-plane U_B; it exposes the invalid inference
only, and is not a counterexample to actual deep continuation of U_B.

## 5. The deeper target fits geometrically but is not a continuation result

The accepted cavity bound is pi<z1<3pi/2. At beta_deep=19/4,

 beta_deep-z1 >19/4-33/7=1/28,
 8-beta_deep=13/4>pi,
 lambda_1(b_deep)<k² pi²/(13/4)²<k².

The ball about a point of the core circle of radius z1/k is inside the
distance-b_deep tube with clearance at least (beta_deep-z1)/k. The housing
remains smooth, connected, inside the 40/k ball and separated from B.
This establishes neither W on G_Cb_deep nor a trace zero, a source Gram
margin, existing-route transport, a physical correction or a larger H class.
It fixes a meaningful deep target and prevents calling loss of a lower
bound an escape. The precise unproved continuation step and literature
applicability are in CONTINUATION_CLASS_SCREEN.md.
