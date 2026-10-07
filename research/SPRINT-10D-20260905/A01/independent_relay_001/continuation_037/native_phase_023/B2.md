# Actual analytic real-wall symbol test after the outgoing propagation argument

This is new author work OUTSIDE req1. It uses the COMPLETE outgoing proof P, not its verdict. The purpose is to test the next actual derivative after establishing its source domain. No singular physical pair is assumed to exist.

## 1. Complete physical derivative and analytic domains

Use the actual geometry, certified width and outgoing propagation of P. Suppose the ACTUAL inner-obstacle total field U=q+s for a globally entire axisymmetric incidence q is given. The outer trace need not already vanish for the derivative calculation; the double-zero case is included. Put gamma_a=partial_nu U on the whole inner wall and gamma_b=partial_nu U on the whole outer wall, in their own conformal angular parameters. Assume enough spare widths, as in P section5, so gamma_a and gamma_b are holomorphic multipliers on slightly larger ellipses than sigma and T. These bounds follow for the actual field by applying P at slightly larger admitted widths; they are not independently chosen normal factors.

The complete derivative under independent real normal graphs, for fixed incidence, is
D(h_a,h_b)=-E(gamma_a h_a)+gamma_b h_b,                 (20)
from real A_sigma^p x real A_T^p to complex A_T^p viewed as a real space. To prove (20), pull the actual exterior problem back by a compactly supported real normal deformation of the inner wall. Differentiating its true variational inverse and subtracting the transport gradient gives a Helmholtz outgoing Eulerian field with inner trace -gamma_a h_a. Exterior uniqueness gives -E(gamma_a h_a) on the outer wall. Differentiating the independent outer normal evaluation adds gamma_b h_b. This works also at nonzero outer residual; a tangential reparametrization is not introduced. Real wall smoothness follows from positive angular widths. Entire-incidence variations add their full responses qdot_b-E qdot_a.

Write f^#(mu)=conjugate(f(conjugate(mu))) and f_R=(f+f^#)/2, f_I=(f-f^#)/(2i). These are REAL coefficient functions. At a complex mu, f_R(mu) and f_I(mu) are not the ordinary real and imaginary parts of the complex number f(mu). This distinction will be retained in the symbol.

## 2. Full Legendre multiplier reduction, with no finite tail approximation

Identify A_sigma^p unitarily with l2(N0) by coefficients e^(sigma l)(l+1)^p f_l. In orthonormal Legendre coordinates multiplication by mu has Jacobi entries
a_l=(l+1)/sqrt((2l+1)(2l+3)), a_l->1/2.
If S e_l=e_(l+1), its conjugated matrix therefore differs compactly from
(e^sigma S+e^(-sigma)S*)/2.
The difference is compact because it is a finite sum of weighted shifts whose weights tend to0. Hence, for every polynomial f, multiplication has, modulo compact operators, the Toeplitz symbol
f(x_sigma(z)), x_tau(z)=(e^tau z+e^(-tau)z^(-1))/2, |z|=1. (21)
Products of finite Laurent Toeplitz matrices agree with multiplication of symbols modulo finite rank (only finitely many rows encounter the left endpoint). A holomorphic multiplier on a slightly larger ellipse is approximated in the weighted operator norm by polynomials using the full coefficient majorant in P section3. Its symbols converge uniformly as well. Thus (21) holds for the complete analytic multiplier, not only a finite polynomial.

Let M_f denote multiplication by f. On A_sigma^p,
Q^(-N) M_f Q^N
has exactly the same conjugated entries as M_f acting on A_T^p, T=sigma+L. Its Toeplitz symbol is f(x_T(z)). No width or polynomial half-power is dropped. In particular coefficient conjugation commutes with these real diagonal weights.

P proves K=K0+compact and K0->Q^(1/2) at high degree; thus
K=Q^(1/2)I+compact on A_sigma^p.                        (22)
Use h_b=Q^N v with real v in A_sigma^p, and normalize the output by Q^(-N). The full physical propagation identity is
E=M_1^(-1/2)Q^N K Q^(1/2)M_Q^(1/2).
Equations (21)--(22) show that the complexification of the real operator (20), split into its real/imaginary coefficient components, is a 2x2 block Toeplitz operator modulo compact operators, with symbol
M(z)= [ -Q G(z) a_R(x_sigma(z)) , b_R(x_T(z));
         -Q G(z) a_I(x_sigma(z)) , b_I(x_T(z)) ],        (23)
where a=gamma_a, b=gamma_b, and
G(z)=M_1(x_T(z))^(-1/2) M_Q(x_sigma(z))^(1/2).
All gauge factors here have REAL coefficients and are holomorphically nonzero on their respective ellipses. Thus G never vanishes. Compact complex remainders remain compact after splitting their coefficient real/imaginary parts and complexifying the real Hilbert operator. No normal derivative has been divided out.

The exact determinant criterion is
Delta_sigma(z)=a_R(x_sigma(z)) b_I(x_T(z))
                          -a_I(x_sigma(z)) b_R(x_T(z)). (24)
In particular, replacing coefficient Schwarz conjugation in (24) by pointwise conjugation at complex x_tau would be a different, incorrect test.

## 3. Fredholm criterion and its actual scope

The actual real-wall derivative (20) is Fredholm between these stated analytic spaces if and only if Delta_sigma(z) is nonzero for EVERY |z|=1.

Here is the required Toeplitz argument in full used scope. A continuous matrix symbol C on the circle defines T_C by Fourier multiplication followed by projection onto nonnegative indices. Its norm is at most sup||C||. Approximate continuous symbols uniformly by finite Laurent polynomials. For the latter, T_C T_D-T_(CD) is finite rank; passage to the uniform limit makes it compact for continuous symbols. If det C never vanishes, C^(-1) is continuous and T_(C^-1) is a two-sided inverse modulo compact operators. Such a parametrix gives finite-dimensional kernel and cokernel and closed range: if unit vectors perpendicular to a finite-dimensional exceptional subspace had images tending0, the identity-plus-compact relation would make a subsequence converge to a nonzero kernel vector, a contradiction. Apply the same argument to the adjoint. This proves Fredholmness.

Conversely suppose C(z0)v=0 for a unit vector v. Choose normalized vectors supported on long index intervals far from index0 with coefficients z0^(-n)v. For any fixed Laurent polynomial matrix, away from the finitely many end coordinates its action is exactly multiplication by C(z0); end errors tend0 as interval length grows. Uniform approximation by Laurent polynomials proves ||T_C f_n||->0. These f_n are weakly zero and have unit norm, and compact perturbations send them to0. A Fredholm operator has a lower bound off a finite-dimensional kernel, contradicted by this sequence. Thus no compact perturbation is Fredholm when det C vanishes. The same result for the real operator follows by complexification: finite-dimensional kernel/cokernel and the closed-range estimate are equivalent for a bounded real Hilbert operator and its complexification. Equations (23)--(24) give the stated result.

Any FINITE collection of entire incidence controls adds a finite-dimensional domain with finite-rank response. If Delta_sigma vanishes, this finite extension is still not Fredholm: the preceding weakly-zero wall sequence, with zero control coordinates, contradicts a Fredholm lower bound. If Delta_sigma is nonzero, such a finite extension is Fredholm; it may or may not be onto. To see the latter assertion directly, its range is the old closed finite-codimension range plus a finite-dimensional space, its kernel is a finite-dimensional extension of the old kernel, and both defects remain finite. No assertion that a chosen finite collection removes every cokernel coordinate is made.

This is an ACTUAL analytic derivative criterion; it is not the equal-Sobolev nonclosedness argument from phase022. Its principal symbol involves the actual field normals at two different complex ellipses, and every lower-degree and radiation remainder remains in the compact operator. A zero of an individual normal on the REAL wall was never divided out. Such zeros are allowed; (24) is the exact test in the stated analytic spaces. If (24) is nonzero, the full two-component operator, not a scalar division, handles those points. If (24) vanishes, this is failure of this Fredholm formulation, not physical nonexistence or actual residual nonmembership.

## 4. Executed full physical base calculation

We check (24) on the actual l0/l3 auxiliary base, not on arbitrary normal functions. Define at k=1
T0=(-15+sqrt(160pi^2-375))/4,
a=-pi+sqrt(pi^2+T0), b=a+2pi, Q=a/b,
phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
U=phi0+(u+i v)phi3 P3, v!=0.
The identity phi_l=-i H_l(a)j_l+i j_l(a)H_l gives a globally entire incidence and an outgoing field. The l0 field vanishes at both radii. For l3 use
r^4 j3=(15-6r^2)sin r+(r^3-15r)cos r,
r^4 y3=-(15-6r^2)cos r+(r^3-15r)sin r.
Since b-a=2pi, their determinant vanishes exactly when
15(a^2+b^2)-75ab-225-6a^2b^2=0,
which is 2T0^2+15T0+75-20pi^2=0. Thus both WHOLE physical spheres are zero. Also 0<a<pi: that quadratic is negative at0 and positive at3pi^2, increasing on positive T, so T0<3pi^2. Consequently Q<1/3 and j0(a)>0, making the outgoing l0 coefficient nonzero. The auxiliary incidence is not the original plane.

The actual normals are
gamma_a=gamma(1+(u+iv)P3), gamma=-1/a^2,
gamma_b=alpha+beta(u+iv)P3,
alpha=-1/(ab), beta=-1/(b^2 E3), E3=H3(b)/H3(a).
The outer derivatives follow from the same radial Wronskian. E3 is REAL and nonzero because the real pairs (j3,y3) at a,b are proportional at their common zero determinant and H3 never vanishes. Moreover the exact finite formula gives
|H3(r)|^2=r^(-2)[1+6/r^2+45/r^4+225/r^6].
This strictly decreasing bracket implies |E3|<Q and hence |beta|>|alpha|.

For these actual normals (24) becomes
Delta_sigma(z)=gamma v[beta P3(x_T(z))-alpha P3(x_sigma(z))]. (25)
The u terms cancel EXACTLY; no signed term is dropped. For r=e^tau,
P3(x_tau(z))=(5r^3 z^3+3r z+3r^(-1)z^(-1)+5r^(-3)z^(-3))/16.
In the Laurent polynomial in brackets in (25), the leading z^3 coefficient has modulus at least
(5/16)|beta|e^(3T)(1-1/27).
The sum of moduli of all OTHER coefficients is at most
(5/16)|beta|e^(3T)[(3/5)(1/9+1/81)+1/729+(11/5)/27].
Here T>log3, sigma>=0, |alpha/beta|<1 and e^(-3L)<1/27. The bracket is less than1/5, whereas 1-1/27>9/10. Thus the leading term strictly dominates the entire remaining Laurent sum on |z|=1. Delta_sigma has no circle zero for EVERY sigma>=0 with admitted width T. This is a complete all-mode analytic test and no old finite certificate is rerun.

The same nonvanishing persists under sufficiently small perturbations of the ACTUAL normals and geometry in the respective multiplier norms, by uniform convergence of (23)--(24). This last assertion is continuity, not a newly constructed physical family. The previously established local family is an antecedent; its existence is not re-proved or counted here.

For the already fixed general k and axis d, scale these auxiliary spheres by 1/k and rotate their axis to d. The field U(k R^T x) solves the original-frequency Helmholtz equation; both normal derivatives acquire the SAME positive factor k, so Delta acquires k^2 and its nonvanishing is unchanged. Incidence remains explicitly auxiliary, outgoingness and whole zero traces are preserved, and the far field is transformed by k^(-1) and the common rotation. No original-plane pair is claimed by this normalization.

## 5. Actual nonlinear flux coordinate and the base component index

The criterion handles a whole-wall point without requiring a normal phase to stay in a half-plane. At such a point gamma_b is not identically zero, since zero value and zero normal on the whole outer wall would make U zero by continuation. Set g0=i gamma_b as a FIXED function of the outer reference parameter at that point, and
ell0(f)=Im integral_(Gamma_b,base) f conjugate(gamma_b)dS.
Then ell0(g0)=integral |gamma_b|^2 dS>0. Let pi be the bounded real projection
pi f=f-g0 ell0(f)/ell0(g0)
onto Y0=ker ell0. There is no pointwise normal division.

For nearby ACTUAL inner-zero solutions and nearby whole outer surfaces, pull the outer residual F, its actual normal gamma_b,new and area density back to the fixed parameter. If pi F=0, then F=c g0 for a real c. The actual shell flux is
0=integral Im(conjugate(F)gamma_b,new)dS_new
  =c integral Im(conjugate(g0)gamma_b,new)dS_new.
The last integral tends to -integral |gamma_b|^2 dS, so remains nonzero locally. Hence c=0. Conversely F=0 implies pi F=0. This proves an EXACT nonlinear equivalence of the projected and full whole-boundary equations on a genuine neighborhood of the ACTUAL field, with the usual continuity of the real outgoing solution and its normals. No field with a nonzero discarded trace is accepted as a pair. Critical normal zeros are retained, and no terminal winding or constant-phase assumption is used.

At the base point, ell0 annihilates the full wall derivative and every entire-incidence response. For the inner term use Green's identity with conjugate U on the shell:
integral_b E f conjugate(gamma_b)=integral_a f conjugate(gamma_a).
For real h_i both resulting products gamma_i h_i conjugate(gamma_i) are real. For an entire incidence response, the actual inner-zero Helmholtz field gives zero outer pairing by the same identity. Thus projecting out g0 deletes exactly one genuine cokernel direction whenever the derivative is Fredholm. It raises its real Fredholm index by1.

For completeness the base index can be computed without a finite-core certificate. In (23) the base G=1. The constant row operation row1 minus (u/v)row2 makes the first row (-Q gamma,alpha). Eliminate the lower-left entry by the bounded triangular Toeplitz row operation with multiplier v P3(x_sigma), and then eliminate the constant upper-right entry by a constant column operation. Modulo compact operators this reduces to a nonzero constant and the scalar Toeplitz symbol v[beta P3(x_T)-alpha P3(x_sigma)]. Its leading z^3 term strictly dominates the rest by section4. Homotoping the rest to zero keeps the operator Fredholm and leads to a nonzero multiple of S^3, whose kernel is0 and cokernel has dimension3. The index is therefore -3.

Here is the finite-dimensional reason index is locally constant, if needed instead of importing an index theorem. For a Fredholm operator split domain into its finite kernel and a closed complement, and target into its closed range and finite cokernel. On the complementary block the operator is an isomorphism; small perturbations keep it invertible. Eliminating that block leaves a finite rectangular matrix from the old kernel to old cokernel. Its kernel dimension minus cokernel dimension equals the difference of those fixed finite dimensions. Thus the Fredholm index is unchanged locally, and along a compact continuous path by finitely many neighborhoods. A compact-perturbation path stays Fredholm by its same invertible-modulo-compact parametrix. This proves the claimed index calculation.

Consequently every point in the same operator-norm-continuous admitted elliptic component has unprojected index -3; at a whole-wall point the exact nonlinear flux projection has derivative index -2. Adding two real finite incidence/base parameters, irrespective of their ranks, makes this linearized index0, while possibly leaving a finite kernel and finite cokernel. Their solvability is not asserted by index counting. The already established local inverse with two controls is an antecedent, not a new consequence of a dimension count.

## 6. Concrete downstream use and the first unsupported step

P proved that the actual full plane residual and, at an actual whole-wall solution with a supplied full W, the actual quadratic source belong to the admitted analytic target. Equations (23)--(24) now prove when the actual real-wall operator there has ONLY FINITELY MANY analytic obstructions, without assuming a chosen augmented inverse exists. The base check shows this criterion is satisfied at the true nonconstant-phase base, including its complete source field; it is not an arbitrary-load model.

At any admitted actual point satisfying (24), one can take the orthogonal projections onto the finite kernel/cokernel and restrict D to the kernel complement. The resulting map onto its closed range has a bounded inverse. Therefore the exact second-order source R2 of P, plus finite incidence responses BQ_j, has a real-wall solution if and only if
Pi_coker[R2+sum_j d_j BQ_j]=0.                          (26)
The invertible complement then gives the full real velocities. This is a complete fixed-point LINEAR reduction, not a nonlinear Lyapunov-Schmidt theorem on an unproved common neighborhood. The actual flux functional vanishes on R2 as P proves, but (26) may contain other analytic functionals. Their values have not been computed at a new singular physical point, and no theorem that arbitrary finite entire controls remove them all is asserted.

For nonlinear continuation one still needs a common actual analytic geometry/source domain and parameter estimates, then either a solvable finite-dimensional reduced relation or an alternative physical argument. No physical point outside the established local family is created by (24). No uniform lower bound on Delta or certified H along a path toward t=1 is obtained. Hence this test advances the analytic derivative structure, but not the original endpoint sequence or full-class uniqueness. Original Goal remains UNRESOLVED.
