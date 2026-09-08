# Root mathematical work, continuation 005

Contract A_INDEPENDENT_RELAY_V1_20260908. This is an exploratory record,
not an accepted theorem and not a solution of the original Goal.

## Physical radiation-range test

Let U be the actual coefficient-one-plane total field of any admissible D,
g its exterior normal derivative, T the outgoing exterior Dirichlet-to-Neumann
operator, and J=(T-conjugation*T*conjugation)/(2i). For real H^(1/2) boundary
data mu, the imaginary part of its outgoing Poisson field V has Dirichlet
trace zero and normal trace J mu. If J mu=Im(eta*g), with |eta|=1, equality
of Cauchy data and unique continuation would give Im(V)=Im(eta*U) throughout
the connected exterior. The first decays as O(1/r); the second contains the
nondecaying sine of the prescribed plane. This is a contradiction.

Thus the H^(1/2) version of a range obstruction has a direct physical proof.
The all-finite-order-distribution version needs generalized Poisson traces
and zero-Cauchy uniqueness, not an unproved pointwise interpretation. The
nested worker is supplying those details in a separate complete packet.

This does not solve the nested-pair problem: an annular eigenfunction normal
trace need not belong to J(E'). Density, approximate Runge approximation,
unitarity and positivity do not supply exact range membership. A spherical
harmonic counterconstruction was proposed by the nested worker to test that
precise missing implication, rather than treating it as an available lemma.

## Explicit multiplicity-two seed supplied to the nested worker

To test the stronger possible bridge that a two-dimensional annular trace
space must meet J(E') nontrivially, take R=2pi/k and define

    phi_l(r)=k R^2 [j_l(kR)y_l(kr)-y_l(kR)j_l(kr)].

The spherical Bessel Wronskian gives phi_l(R)=0 and phi_l'(R)=1.
For l=1 this simplifies exactly to

    phi_1(r)=[j_1(kr)-2pi*y_1(kr)]/k.

The elementary formulas j_1(t)=sin(t)/t^2-cos(t)/t and
y_1(t)=-cos(t)/t^2-sin(t)/t show phi_1(pi/(2k))>0 and
phi_1(pi/k)=-1/(k*pi)<0. There is an inner root a in that interval.
Every such positive root is transverse: simultaneous value and derivative
zero would force the nonzero radial ODE solution to vanish identically.

Use azimuth m=1 and a small geometrically decaying tail with degrees l>=2.
Since P_l^1(t)=-sqrt(1-t^2)*P_l'(t), dividing out sin(theta) leaves a
nonvanishing degree-one angular factor and a candidate scalar equation to
which the implicit function theorem can apply at r=a. The intended new inner
surface r=r(cos(theta)) is axisymmetric and smooth across both poles.
Real and imaginary azimuthal parts would give two independent real annular
Dirichlet eigenfunctions. Any nonzero real combination retains infinitely
many geometrically decaying spherical harmonic coefficients. Dividing those
by the superfactorially small spherical eigenvalues of J would violate the
polynomial coefficient bound for distributions.

This was supplied as a concrete unproved extension, with exact seed and sign
checks. The full convergence, boundary smoothness, exact eigenspace dimension
needed (at least two, not exactly two), and range assertion must be proved in
the worker's complete frozen candidate before acceptance. No physical
equal-far-field pair for the prescribed plane is claimed by this construction.

## A proposed complex-nodal refinement of the new finite-envelope theorem

The native lead supplied a full original-class finite-envelope proof using
localized components of {Re U != 0}, each contributing one vector of exact
Rayleigh quotient k^2 to a fixed containing cube. Root read the complete
proof and proposed using components of {U != 0} instead. On the whole
boundary of each bounded component Omega, U=0. Both real and imaginary
parts have compact cutoff approximants chi(|U|/epsilon)Re U and
chi(|U|/epsilon)Im U. On the cutoff transition, the ratio of either
component to epsilon is bounded, so all derivative errors are bounded by
a constant times |grad U| and tend to zero in L2. This should yield two
H_0^1 functions, not just one, on every bounded complex nodal component.

Every nontrivial real linear combination of those two functions is nonzero:
otherwise unique continuation from Omega makes that real linear combination
of the full physical field vanish on its connected exterior, contradicting
the nondecaying prescribed plane. Weak testing gives the exact k^2
Rayleigh identity for all combinations; distinct components have disjoint
supports. Thus the proposed count is floor(M/2) instead of M, followed by
the same relative regular-open reconstruction of the full common exterior.
This would give 2^floor(M/2) common exteriors and chain length at most
floor(M/2)+1 even for crossing pairs and bounded common-exterior pockets.

This proposal was sent for a complete independent author derivation in
complex_envelope_refinement/. Until its full proof and fresh verification
are complete, it is an exploratory refinement, not an accepted theorem.
It does not turn finite envelopes into finite fibers or prove uniqueness.

## Source retrieval boundary

Targeted public searches were actually run on single-plane nested obstacles,
monotonicity and factorization. The KIT full manuscript retrieval initially
timed out in the browser. Search hits for different media, all incidences,
polyhedra, flat screens and added reference fields were not imported as
theorems for the present unrestricted sound-soft class. Search publication
dates are not assumed to be the papers' actual publication dates. The native
lead and nested worker continue primary full-proof retrieval in their own
bounded tasks; this note imports no theorem on the basis of a search snippet.
# Additional root derivation: singular three-axis phase branches

## Later extension under current examination: finite complex centers

After M29 and M30 passed their actual complete native checks, root tested
the next exact physical ansatz: complex-source beams with a compact branch
cut hidden inside a smooth obstacle. For one axial complex source the
oblate variables r_c=xi-i*eta, z=xi*eta/a give modulus
xi^2+eta^2=|c|^2 exp(2k eta). Differentiating its exact phase gives
[k^2(a-eta)-k]|c|^2 exp(2k eta)+a-2ka eta+2k eta^2=0 on any zero-surface
interval. Its fourth derivative minus2k times its third is the nonzero
-8|c|^2k^5 exp(2k eta). The worker checked this and wrote a complete
NOT_RUN diagnostic. No ellipsoid restriction is used.

Root then proposed the following finite-complex-center extension. Require
a connected real branch domain containing the exterior of a ball, with
nonzero analytic square roots r_j^2=sum(x-a_j)^2 and outgoing branches
r_j=R-hat(x).a_j+O(1/R). Complete the active center set under conjugation;
the new roots can be taken by conjugating the existing ones. If both
centers already occur, connectedness and the identical infinity branch
force consistency. Use M phase variables E_j=exp(ik(r_j-z)). The zero
equation is 1+sum_active A_j E_j=0, and the conjugate is
1+sum_active A_j^# /E_bar(j)=0. If the active set is not conjugation-closed,
eliminating one active variable leaves a nonzero inverse term in a missing
conjugate variable, so the second rational equation is not identically
zero on the first hyperplane. If it is closed, normalize by A_j and use
the already explicit degree-M polynomial with leading coefficient -1.
For M>=2 this should give phase transcendence degree at most M-2, allowing
the same plane-slice/SF/countable synchronization argument.

To show that its rational distance relation is not an ambient identity,
root supplied an elementary monodromy proof. For Q_j=sum(x-a_j)^2, use
x=a_j+s(1-t^2,i(1+t^2),2t). It is a smooth Q_j=0 point if s!=0. Each
other Q_l restricts to a nonzero polynomial in s,t because a_l!=a_j.
Choose s,t avoiding their finite product. A small transverse loop around
this one quadratic hypersurface flips only r_j. Paths to that loop exist
in C^3 minus the finite hypersurface union: any complex affine line
between two complement points meets the union in only finitely many
parameter values, which can be avoided. A putative ambient relation
continues along these algebraic-root germs; subtracting after the loop
forces its r_j coefficient to be zero. This is not continuation of an
unknown physical field through an obstacle or gluing pocket solutions.

The relation constant can be complex. A nonzero real or imaginary part,
or the squared modulus of a polynomial constant coefficient, provides the
required real polynomial constraint. For Nash finishing, a nonreal center
cannot have r_j-z constant on a real two-dimensional patch. Squaring gives
an imaginary affine equation. If it is nonzero, the patch lies openly in
a real plane, where the real quadratic part |x_perp|^2 cannot vanish
identically. If the imaginary equation is identically zero, its vector
and constant coefficients reduce the real equation to a transverse
squared norm zero, again only a line. The incident phase group can
therefore contain only a real center; the real-center paraboloid uniqueness
and that single amplitude's decay then give the final contradiction.

This is a concrete full-proof construction under active independent
examination. It is not yet an accepted theorem in this live record. It
retains an explicit branch-domain condition and finite source formula,
and supplies no inference for arbitrary continuous physical sources.


Root supplied the following new algebraic route after the conditional Ax
packet, without assuming that differentiated rank implies phase transport.
For b_j=|c_j|^2/r_j^2 and v_j=u_j/p, zero and formal-conjugate zero give
sum(v_j)=-1 and sum(b_j/v_j)=-1. With three phases this is a projective
cubic. For large transverse radius, sum sqrt(b_j)<1 excludes its torus
singularities; direct gradients check every boundary point. The cubic is
smooth and irreducible. On a branch v1=1, v2=-2+O(rho^-2),
v3=-b3+O(rho^-4), the rank residual divided by2i has real part
-k/rho+O(rho^-2), hence does not vanish identically on that cubic.

To avoid an unsupported assertion about special fibers, root proposed
the explicit resultant Res_Y(F,H), where F is the cubic after eliminating
v3 and H=XYZ times the rank residual. A nonzero coefficient at the fixed
large-radius sample gives a proper Nash exceptional set. Exclude also
b1=1: at v1=-b1 the constant coefficient of F(v1,Y) is
b1*b2*(1-b1), so F cannot vanish as a polynomial in Y. Off that proper
set the actual phases along any analytic zero arc are algebraic over
C(rho,z,r1,r2,r3). Ax then supplies a rational phase relation, whose
eight signed-root product is a nonzero spatial polynomial. On the
exceptional set a spatial polynomial already exists. In either case
the arc has a Nash subarc and the full algebraic-exponential argument
excludes it. Root also supplied the minimum finite vanishing-order
argument extracting an analytic arc at singular zeros.

The bounded author wrote the complete proof and exact symbolic program
in three_center_attack/ax_degenerate/. Root read the complete proof;
M28 fresh verification and a separate full author-side hostile audit are
pending at this live note. This paragraph records actual research, not
an accepted theorem or an extension to infinite physical source fields.
