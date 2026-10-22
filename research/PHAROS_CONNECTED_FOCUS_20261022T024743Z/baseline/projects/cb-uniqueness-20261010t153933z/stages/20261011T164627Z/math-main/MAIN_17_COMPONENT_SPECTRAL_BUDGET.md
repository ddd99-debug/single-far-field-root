# Main17 — a finite spectral budget for complete nonzero components

2026-10-11 19:59UTC. PERSONAL DERIVATION, UNVERIFIED, no submission.
This reuses the known two-real-field/min-max mechanism, not a claimed new
bridge. Main opened the ACTUAL fixed C029 carrying proof P5.md, lines1--190,
especially its complete general zero-free reference criterion and rough-domain
H0^1 argument. The radial certification/code later in that file was not rerun
or fully reread. Fixed source ref35219379611d7b9d278a77239e939e99072511fc,
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/
native_phase_015/P5.md. Native overlap search found no accepted version of
this component budget; absence of a search hit does not imply novelty.

## 1. Fixed actual pair and the form-domain step

Retain the SAME strictly nested pair/common U and full bounded smooth shell
Omega of accepted ccec61f8b1a236b2. No physical parameter, obstacle or mode is
varied. For any complete connected component C of {U!=0} in Omega, set
v=Re U, w=Im U and rho=|U| on C.

All three belong to H0^1(C), even without a smooth/finite-perimeter boundary.
Here is a direct verification for U. Choose a smooth cutoff H(t), zero for
t<=1 and one for t>=2. The functions H(rho/e)U have compact support within C
and are smooth there, since the cutoff stays away from rho=0 and the physical
walls. Their derivatives are bounded by a fixed multiple of |grad U|, because
|U|/e<=2 on the transition. They converge in H1(C) to U by dominated
convergence; at every point of C rho>0. Interior smooth approximation if needed
gives Re U,Im U in H0^1(C). The same argument with a smooth truncated modulus,
or the beta_e threshold of MAIN14 with its own direct proof, gives rho in
H0^1(C). Zero extensions belong to H0^1(Omega), with no assertion that their
normal-source jumps vanish in the global PDE.

Testing the weak Helmholtz equations on C against arbitrary H0^1(C) tests
is justified by density. Hence, with the real Dirichlet form a,

    a(v,phi)=k^2(v,phi),  a(w,phi)=k^2(w,phi).             (1)

These are equations on C, not distributional homogeneous equations after
zero extension across its nodal sheets.

## 2. Three directions of nonpositive shifted energy per component

The real functions v,w are linearly independent on C. One may use the
accepted nonzero component phase-period clause e1a550f65eb9c368. Independently,
a real relation on C would analytically continue to the connected full own
exterior G_-; the two remote sequences with unit-plane values1 and i force
both coefficients to vanish. This is the exact C029 two-real-field reasoning,
valid on any nonempty open C, with the original outgoing correction tending0.
Let V_C=span_R{v,w}, a genuine two-dimensional space.

Off zeros the pointwise polar identity is

    |grad U|^2=|grad rho|^2+|J|^2/rho^2,
    J=Im(bar U grad U).

The second term is nonnegative and integrable, bounded by |grad U|^2. By(1),

    a(rho,rho)-k^2||rho||^2
                  =-integral_C |J|^2/rho^2 <0.            (2)

Strictness follows from the accepted nonzero phase period: J cannot vanish
identically on C; continuity then supplies an open positive contribution.
Equivalently, J=0 on connected C would make the local phase locally constant
and hence the field lie in one real complex line, contradicting independence.
This needs no choice of a global argument and no integral at a singular wall.

Let pi_C be the L2 orthogonal projection onto V_C and t_C=rho-pi_C rho.
Equation(1) implies the shifted form b=a-k^2(.,.) annihilates V_C against
ALL H0^1(C) tests. Therefore

    b(t_C,t_C)=b(rho,rho)<0,
    t_C perpendicular V_C in L2, and a(t_C,V_C)=0.         (3)

In particular t_C is nonzero and W_C=V_C+R t_C is three-dimensional.
For every nonzero z in W_C its Rayleigh quotient is <=k^2, with strict
inequality if the t_C coefficient is nonzero. The positive modulus itself
is NOT an additional Helmholtz eigenfunction; its strict energy deficit is
exactly what supplies this third form direction.

## 3. Finite count, with every mode retained

Take ANY finite collection of distinct complete components C_1,...,C_M.
Their zero-extended spaces W_C are orthogonal in both L2 and the Dirichlet
form, since weak gradients are zero off the respective components. Thus
there is a3M-dimensional subspace of H0^1(Omega) with every Rayleigh quotient
<=k^2, and an M-dimensional subspace spanned by their t_C with every quotient
strictly <k^2. For a fixed finite collection, the latter supremum is the
maximum of finitely many numbers below k^2 and is therefore still strict.

Let N_Omega^le(k^2) and N_Omega^lt(k^2) count the full Dirichlet spectrum
with multiplicities, respectively <= and <k^2. Bounded-domain compactness
and the min-max principle give

    3M <= N_Omega^le(k^2),    M <= N_Omega^lt(k^2).          (4)

Both right sides are finite. Since(4) applies to every finite collection,
the total number M_total of nonzero components is FINITE, with

    M_total <= min(floor(N_Omega^le(k^2)/3),
                                     N_Omega^lt(k^2)).   (5)

No resonance is removed: the count includes every eigenvalue at k^2 and its
multiplicity. No uniform bound on the number over arbitrary geometries is
claimed. The proof uses no compactness of source-response balls at a wall.
For the original pair it gives in particular lambda3(Omega)<=k^2.
By form-domain zero extension to D_+, also lambda3(D_+)<=k^2.
This is still compatible with an arbitrary large or complicated CB obstacle.

## 4. Conditional reference consumer and limits

The same form proof suggests a modest sharpening of the spectral clause in
C029's existing zero-free-reference criterion. After its FULL actual exterior
nonvanishing has forced an arbitrary competitor inside D0, choose any nonempty
connected nonzero component of the actual mismatch field. The carrying proof
already establishes H1 regularity/zero traces in the possibly touching mismatch;
the amplitude-threshold argument above supplies H0^1 on that component.
The three-dimensional form space gives lambda3(D0)<=k^2 for a proper competitor.
Thus the CONDITIONAL pair of assumptions

    actual U0 nowhere zero in its entire own exterior,
    lambda3(D0)>k^2,

would exclude every competitor by this argument. This is an UNVERIFIED
consumer of the precise C029 inclusion proof; it is not an accepted theorem,
not a new explicit reference family and not a global-CB result. In the ball
example lambda2=lambda3 by angular multiplicity, so this does not improve its
certified radius. No new radius/root/geometry is selected or optimized.

For general CB the crucial nonvanishing or spectral bound is still unproved.
The existing period theorem already forces phase variation; finite component
count and a third min-max direction do not provide the missing physical sign.
MAIN14 allowed countably many components to avoid assumptions; (5), if checked,
would show that the actual fixed-pair case has finitely many. It does not
simplify away any internal sheet side, critical point or physical wall.
No change to the frozen N24 review or existing X22 assignment is requested.
