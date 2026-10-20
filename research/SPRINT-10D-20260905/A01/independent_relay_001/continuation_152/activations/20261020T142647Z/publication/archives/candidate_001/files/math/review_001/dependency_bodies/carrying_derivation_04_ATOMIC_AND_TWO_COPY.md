# Exact finite-atomic exclusion and doubled physical orbit

Status: AUTHOR_RESEARCH; independent derivation of the coordinator001 test.
The argument below avoids an unproved algebraic-to-analytic connectedness
step: it uses an explicit open family of quartic paths instead.

## 1. Finite incident exponential sums cannot vanish on this wall

Statement. If e_1,...,e_q are distinct real unit vectors, k>0, and
F(z)=sum c_j exp(i k e_j.z) vanishes on the complete real partial K,
then every c_j=0. The same holds on partial(a K) for every a>0.
No assertion about arbitrary Herglotz incident waves is needed in this
specialized proof. Historical correction: restored C143 packet007 proves
a stronger bounded-entire rigidity statement and therefore already implies
this finite-atomic conclusion. Section1 is a shorter independent proof,
not a new rigidity theorem.

Proof. Near (r_*,0,0), the implicit-function theorem solves P=0 for
z_1. Restrict F to that holomorphic graph. Its vanishing on the real
boundary patch, followed by successive one-variable identity in the
two tangential variables, makes it zero on the complex graph patch.

Let a=exp(i pi/4). Choose complex parameters b,c in a sufficiently small
open neighborhood of (a,0) such that

    |b^4+c^4+1|<1/4, |Re(b^2+c^2)|<1/4.

For t>=0 define

    z_2=t b, z_3=t c,
    z_1=sqrt((-1+sqrt(5-4t^4(b^4+c^4)-4t^2(b^2+c^2)))/2).       (A)

Choose both roots principal from t=0. The inner radical has real part
at least 5+3t^4-t^2 >=59/12>4. Its principal square root therefore
has real part >2, so the outer-root argument has positive real part.
Both roots are holomorphic near every real t>=0, and the path lies
on P=0, starts at (r_*,0,0), and stays on that continued graph branch.
The one-variable identity theorem along t gives F(z(t))=0 for all t.
Only F, an ENTIRE finite sum, is being continued here; no physical
scattered field or old Cauchy continuation is involved.

Put v_1(b,c)=(-b^4-c^4)^(1/4), the holomorphic branch near 1, and
v=(v_1,b,c). Expansion of (A) gives z(t)=t v+O(t^-1).
We can choose (b,c) in the indicated open set so the real growth rates
Re(i k e_j.v) are pairwise distinct. To check this crucial step, for a
nonzero REAL difference d=e_j-e_l consider the holomorphic function
d_1 v_1+d_2 b+d_3 c. If its imaginary part were identically zero on an
open set, it would be constant there. At (a,0), its derivatives would give

    d_3=0, d_2-d_1 a^3=0.

Since a^3 is nonreal and d_1,d_2 are real, this forces d=0, contradiction.
Thus the zero set of each rate difference has empty interior. It is
closed and real analytic locally. The complement of the finite union
is nonempty (successively intersect the open dense complements).
Fix such a parameter pair.

If any coefficient is nonzero, take among those the unique maximal
growth rate. Divide F(z(t))=0 by its exponential. Its own term is the
nonzero constant c_j; every other term tends to zero exponentially,
since z(t)=t v+O(t^-1). Contradiction.
For a scaled wall, apply the proven assertion to F(a z), with the
same distinct directions and positive frequency ak. This scaling is
only a proof of the wall lemma, not a change of the original experiment.

## 2. Actual non-scattering exclusion on finite atomic inputs

For a fixed obstacle aK, consider a finite linear combination of its
ACTUAL outgoing plane-wave scattering solutions, with distinct directions.
If its scattered far field is zero, outgoing Rellich implies that its
scattered field is zero in the connected exterior. The total combination
is then just F and has zero boundary trace. Section1 forces every
coefficient to be zero. Thus the actual scattering map is injective on
these finite atomic inputs. This statement uses linear combinations
only to test relations forced by a putative original single-wave collision.
It does not replace the prescribed incident datum by a freely chosen sum.

## 3. Unconditional independence of the doubled OUTER physical trace orbit

Let O=H delta, U_e the actual K total field for incident exp(i kappa e.x),
and g_e=partial_nuK U_e. The 2q functions

    {g_e:e in O} union {conjugate(g_e):e in O}

are complex-linearly independent.
Indeed assume sum(alpha_e g_e+beta_e conjugate(g_e))=0.
The corresponding total field combination has zero value and derivative
on partial K. Local weak zero extension and UCP give zero throughout
the real K exterior. Its nondecaying incident coefficients are
alpha_e+beta_{-e}, since -O=O. Spherical mean square, with cross terms
sinc(kappa R|e-f|), forces alpha_e+beta_{-e}=0 for every e.
The remainder is an outgoing field plus an incoming field, identically zero.
Writing its leading expansion as

    exp(i kappa R) A(omega)+exp(-i kappa R) B(omega)=O(R^-1)

and using radial sequences with exp(2i kappa R)=+1 and -1 gives A=B=0.
Outgoing Rellich applied to sum alpha_e u_e^s makes it zero. The total
sum alpha_e U_e is consequently the finite incident sum, zero on
partial K. Section1 gives alpha=0 and then beta=0.

In particular conjugate fields were used as INCOMING solutions; they
were never identified with the independent outgoing -e fields.

## 4. Equivariant doubled injection at a collision

The real Dirichlet shell operator commutes with every h in H and with
complex conjugation. Its outer normal trace intertwines the H action
and conjugation. If g_delta belongs to TE, covariance therefore puts
every g_e and every conjugate(g_e) in TE. Section3 and trace injectivity
give an H-equivariant injection

    C[H delta] direct-sum C[H delta] -> E_{rho,kappa}.             (B)

Both copies carry the usual real permutation matrices; scalar conjugation
of coefficients is not built into this complex-linear map. Therefore for
every irreducible complex sigma,

    mult_sigma(E)>=2 dim(sigma^Stab(delta)),
    dim_C E>=2q.

All stabilizers and accidental eigenvalue multiplicities remain.
The total multiplicity budget gives at most floor(N_</(2q)) events passing
even the doubled dimension test. Representation tests may remove more.
This is a strictly stronger NECESSARY CONDITION than the one-copy test.
We have not located a particular event which passes the old test but fails
this one; that stronger factual assertion is not needed or made.

## 5. Explicit sector exclusion for all radii

Let C=(-r_*,r_*)^3 and c_cube=pi^2/(4r_*^2).
Zero extension from Omega_rho into C is H-equivariant. In each complete
isotypic sector apply scalar min-max with multiplicity. The strictness
proof is exactly the finite-dimensional intersection/UCP proof in
RESONANCE_LEDGER, restricted to that sector: if equality held, a nonzero
extended vector orthogonal to lower ambient sector eigenmodes would be
an ambient eigenfunction vanishing on an open subset of C. This is
impossible. Thus every ORDERED sector eigenvalue of Omega_rho is strictly
larger than the same ordered sector eigenvalue of C.

If delta's squared coordinates are not all equal, its orbit module contains
V_even, the two-dimensional standard S3 module with coordinate sign flips
acting trivially. Explicitly, the functions
e->sum_j a_j e_j^2 for real sum a_j=0 give a nonzero S3-equivariant map
from the irreducible standard module, hence an injection.
Nonzero follows because some squared coordinates differ and permutations
place them in different positions.

Cube modes are separated products. Coordinate-flip-even modes have all
three indices positive odd integers. Up to energy19 c_cube the only index
orbits are (1,1,1), (3,1,1) and (3,3,1), at energies3,11,19 respectively.
The first is trivial. Each three-element permutation orbit at11 and19
is one trivial line plus one V_even. Hence scalar sector eigenvalues
1 and2 for V_even are11 c_cube, and3 and4 are19 c_cube.
Two copies of V_even in E require at least four scalar sector eigenvectors
at kappa^2, so

    kappa^2 >= lambda_4^{V_even}(Omega_rho)
             > lambda_4^{V_even}(C)=19 c_cube.                    (C)

If all |delta_j|=1/sqrt(3), the orbit contains the character chi of H
given by the product of coordinate signs, trivial on permutations.
The nonzero function e->e_1 e_2 e_3 realizes it.
Its cube sector consists of functions odd in all three coordinates
and symmetric under permutations, hence even positive indices.
The first symmetric product is(2,2,2), energy12 c_cube.
The next is the symmetric sum over(4,2,2), energy24 c_cube.
There are no intervening even-index orbits. The first two scalar chi
sector eigenvalues are therefore12 and24 c_cube.
Two copies of chi in E force

    kappa^2 >= lambda_2^chi(Omega_rho)>24 c_cube.                   (D)

Consequently ALL rho in(0,1) are excluded for every delta whenever
kappa^2<=19 c_cube. For diagonal directions the exclusion extends to
kappa^2<=24 c_cube. Equality is included because sector comparison is
strict. This is an explicitly declared parameter range, not a substitution
for an arbitrary original fixed kappa.

## 6. Nonempty resonant range and honest scope

The ball B_{r_*} is inside K. Its first Dirichlet eigenfunction is
sin(pi r/r_*)/r with regular value at0, and eigenvalue pi^2/r_*^2=4 c_cube.
The strict domain argument gives lambda_1(K)<4 c_cube.
Thus for EVERY kappa^2 in[4 c_cube,19 c_cube], the first shell eigenvalue
has a unique resonant radius, yet the whole family is excluded for all
delta by sections3--5. This certifies that the stated exclusion range is
not merely an empty-resonance range.
The first event alone is already incompatible with simpler tests; its
existence is not evidence of a newly eliminated old-filter survivor.

Old G003/G004 gives only real/imaginary independence for one field.
The supplied MATH-004 is the trace-source correction; MATH-005 concerns a
local toroidal family. These three statements do not contain the explicit
doubled sector bound. The subsequently restored C143 packet007 DOES
subsume the finite-atomic wall-rigidity conclusion; its full proof has now
been read. The finite atomic proof here is only a shorter specialized
derivation. The doubled equivariant injection and explicit cube-sector
consequences must be judged separately, without claiming a new general
non-scattering mechanism.
No exhaustive primary-literature novelty audit or world-first claim is made.

Outside these parameter ranges, (B) remains only a necessary condition.
The complete survivor set may be empty or nonempty; no accidental
multiplicity bound has been assumed. Full physical trace separation
still needs proof for any surviving high block.

Reproduction uses the displayed root family and maximum exponential
comparison, the spherical mean, two radiation sequences, and exact
cube product modes. No numerical search or finite-mode approximation
of a physical field occurs.
