# Two-axis common-nodal-surface rigidity and the two-window leading model

Status: AUTHOR_CANDIDATE_UNVERIFIED. This is a separate exact obstruction to a proposed construction route. It is not an original uniqueness proof. No native verifier was started by this helper. The frozen physical-vortex inputs are unchanged.

## 1. An exact common-surface rigidity lemma

Let B_R be the centered ball in R^3. Let u_1,u_2 be nontrivial real solutions of (Delta+k^2)u_j=0 in B_R. Suppose u_j is invariant under all rotations about the line R omega_j, where omega_1 and omega_2 are nonparallel unit vectors. If a connected embedded C-infinity two-dimensional surface M in B_R satisfies u_1=u_2=0 on M, then M is contained in a centered sphere of positive radius. A surface here is allowed to be only a patch: compactness and absence of a boundary are not necessary for this local conclusion, applied to its manifold interior. In particular a connected compact surface without boundary must equal a centered sphere.

Proof. Write X_j(x)=omega_j cross x for the ambient rotation vector fields. Invariance gives X_j u_j=0 everywhere. Since u_j vanishes on M, its gradient is normal to M. At every point of M where grad u_j is nonzero, X_j u_j=0 therefore implies that X_j is tangent to M.

Those points are dense in M. Otherwise some relatively open patch of M would have both u_j=0 and grad u_j=0. In a small smooth two-sided chart around that patch, extend the solution on one side by zero onto the other side. Its zero value and normal derivative imply, by integration by parts, that this extension is a weak Helmholtz solution on the entire chart. A weak constant-coefficient Helmholtz solution is analytic: multiplication by exp(kt) gives a weak harmonic solution in one additional real variable, to which harmonic interior regularity and analyticity apply. The extension is zero on an open set, so it vanishes on the chart. The original solution then vanishes on an open subset of the connected ball and hence everywhere by the same continuation argument, contradicting nontriviality.

Continuity of the tangent plane and of X_j makes X_j tangent at every point of M. Lie brackets of smooth ambient vector fields tangent to a smooth embedded surface are tangent as well. For a direct verification, in a local defining function rho for M, X rho and Y rho vanish along M; their tangential derivatives along M also vanish, so [X,Y]rho=0. The bracket of the two rotation fields is, up to sign, the rotation field (omega_1 cross omega_2) cross x. Since omega_1, omega_2 and their cross product span R^3, every rotation field a cross x is tangent to M.

For x !=0 these rotation fields span exactly x-perp, a two-dimensional space. Therefore T_x M=x-perp. The restriction of r=|x| to M has zero differential away from the origin and is locally constant there. M cannot contain the origin: a punctured sufficiently small surface-coordinate disk centered at such a point is connected, so r would be a positive constant on it, contradicting continuity as x tends to zero. Consequently r is locally constant on all of connected M and hence is one positive constant a. Thus M is contained in S_a. If M is compact without boundary, its inclusion in S_a is locally open (equal tangent dimension) and its image is closed, so connectedness of S_a implies M=S_a. This proves the lemma.

The proof uses no nodal-set classification and no analyticity assumption on M. The smooth zero-Cauchy extension proves the needed density of nonzero normal derivatives.

## 2. Application to real interior Helmholtz Poisson kernels

Fix k>0 and R>0 with j_l(kR)!=0 for every integer l>=0, where j_l denotes the spherical Bessel function. Let

    K_j(x)=K_R(x,R omega_j)
      =1/(4 pi R^2) sum_(l>=0) (2l+1)
           [j_l(k|x|)/j_l(kR)] P_l(xhat dot omega_j),

with its smooth value at x=0. This is the exact interior Dirichlet Poisson kernel of the ball, evaluated at one fixed boundary point. On every compact interior ball its expansion and all derivatives converge. It is real valued, nontrivial and invariant under rotations about omega_j. Nontriviality can already be read from

    K_j(0)=1/[4 pi R^2 j_0(kR)] !=0.

For nonparallel omega_1,omega_2, the kernels K_1,K_2 have no common C-infinity two-dimensional zero patch in B_R.

Indeed, the rigidity lemma would put such a patch in some S_a, 0<a<R. A surface patch contained in S_a is relatively open in S_a. The restriction K_1|S_a is real analytic, so zero on this patch implies zero on all of the connected sphere. Projecting the convergent spherical harmonic expansion onto degrees zero and one then gives

    j_0(ka)=0,       j_1(ka)=0.

These two functions have no common positive zero: j_0(z)=sin(z)/z, while j_1(z)=sin(z)/z^2-cos(z)/z; if sin(z)=0 at positive z, then cos(z)=+1 or -1 and j_1(z)!=0. This is a contradiction.

## 3. Exact exclusion for the complex two-point leading field

Let c_1,c_2 in C satisfy Im(conjugate(c_1)c_2)!=0, and let

    H(x)=c_1 K_1(x)+c_2 K_2(x).

Since K_1,K_2 are real, the real-linear coefficient matrix from (K_1,K_2) to (Re H,Im H) is invertible. Thus H(x)=0 if and only if K_1(x)=K_2(x)=0. Section 2 proves that H has no C-infinity two-dimensional zero patch anywhere in B_R. In particular there is no nonempty smooth bounded subdomain compactly contained in B_R whose entire boundary has H=0.

This conclusion holds at every fixed nonresonant R and for arbitrary independent complex coefficients; it does not need the special physical coefficients or small-window asymptotics. Multiplication by a nonzero normalization constant does not change it.

## 4. Why this is a substantive hostile test of the closed-node extension

In the separately frozen physical-vortex candidate, the exact small-window cavity limit at fixed R is

    epsilon^(-3) U_(R,epsilon)(x)
       -> kappa [g_R(R omega_1)K_1(x)+g_R(R omega_2)K_2(x)]

on compact interior sets. The two physical coefficients are real-linearly independent after R has been fixed sufficiently close to the selected degree-one pole. Therefore its exact leading field has no complete extra smooth zero surface, even if R is chosen near a higher radial degree-one pole whose pure resonant projection has an interior nodal sphere. The nonresonant angular remainder in the exact Poisson kernel cannot be silently removed when asking for a complete two-dimensional Dirichlet zero set.

There is a simple conditional compactness corollary using only uniform convergence from that separately submitted window theorem. Fix one such R and a compact K in B_R. Suppose epsilon_n tends to zero and exact screen fields have zero surfaces parameterized by continuous maps f_n:M_0->K from a fixed compact smooth surface M_0, with f_n converging uniformly to a smooth embedding f. Uniform convergence of the normalized fields then gives H(f(y))=0 for every y: estimate the field difference uniformly on K and use uniform continuity of H to pass from f_n(y) to f(y). The embedded image would be a common smooth zero surface, which section 3 excludes. Thus no such regular limiting family can exist at fixed R. This corollary explicitly depends on the frozen author-level small-window theorem; it is not a separate native certificate for that theorem.

The finite-window fields are not exactly sums of two real axially symmetric Poisson kernels. Their nonconstant trace profiles and mutual coupling introduce additional angular structure. Consequently the present theorem does not exclude an isolated exact finite-window zero surface, a family with degenerating geometry, or a coupled limit in which R approaches a pole while the windows shrink. It neither proves nor disproves existence of a second physical equal-data obstacle.

## 5. Provenance and source boundary

This proof was derived after freezing `../STATEMENT.md`, `../PROOF.md` and `../SOURCE_AUDIT.md`. It imports no conclusion from a pending native report and does not amend those frozen inputs.

The only analytic foundations are local smooth-interface integration by parts, harmonic analyticity and continuation, and the convergent spherical harmonic Poisson formula for a nonresonant ball. The harmonic-lift justification is the same elementary one explicitly stated above; an accessible primary source for harmonic analyticity is [Hunter, Notes on Partial Differential Equations, Theorem 2.10 and Corollary 2.11, printed pp.24-25](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). The spherical function conventions and recurrences are given in [NIST DLMF 10.47](https://dlmf.nist.gov/10.47) and [10.51](https://dlmf.nist.gov/10.51), already read during the phase construction. The axial vector-field and Lie-bracket argument is supplied in full, rather than cited as a black box.

No numeric computation, genericity assertion, theorem about an arbitrary complex nodal set, or hidden obstacle symmetry assumption is used to claim progress on the original full class. Symmetry appears only in this explicitly delimited two-point leading model.
