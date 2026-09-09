# Independent review: complex collision reflection obstruction

RH_MODE=RETHLAS_ONLY; configured gpt-6-astra / ultra. This is a separate bounded mathematical review, with no edits to the frozen physical packet and no verifier request. The reported approximate seed root and cubic collision branch were not treated as proof inputs. The local reflection implication is valid under the precise hypotheses below. Reach of the two zero germs is a separate unresolved issue.

## 1. Exact principal-symbol data at a graph collision

Order the complex coordinates as (r,u,w), and suppose r!=0, w!=0, u^2!=1, so the displayed principal-symbol matrix is holomorphic and nondegenerate:

    A = diag(1, (1-u^2)/r^2, -w^2/[r^2(1-u^2)]),
    det A = -w^2/r^4.

For the graph f_R=r-R-B_R(w,u)=0 its normal covector is

    n_R=(1,-B_(R,u),-B_(R,w)).

At a common point define the bilinear, not Hermitian, Gram entries

    S_RS = n_R^T A n_S
         = 1 + (1-u^2) B_(R,u) B_(S,u)/r^2
             - w^2 B_(R,w) B_(S,w)/[r^2(1-u^2)].

The needed noncharacteristic conditions are S_aa S_bb!=0. The needed nondegenerate normal-span condition is Delta=S_aa S_bb-S_ab^2!=0. Put

    C2 = S_ab^2/(S_aa S_bb).

No complex conjugates, absolute values, or Hermitian angles belong in this formula. Normal rescaling does not change C2. Under Delta!=0, C2!=1. Transversality can be checked directly from the two graph gradients, equivalently d_(u,w)(B_a-B_b)!=0; Delta!=0 also implies it.

## 2. A complete local lemma and proof

Let L be a scalar second-order linear PDE with holomorphic coefficients near 0 in C^3 and nondegenerate symmetric principal-symbol matrix A_0 at 0. Let M_1,M_2 be smooth holomorphic hypersurface germs through 0, with independent defining covectors n_1,n_2. Assume n_i^T A_0 n_i!=0 and the Gram determinant of n_1,n_2 is nonzero. Suppose a holomorphic germ V satisfies LV=0 and V=0 on both entire hypersurface germs.

Then either V=0 as a germ, or

    (n_1^T A_0 n_2)^2/[(n_1^T A_0 n_1)(n_2^T A_0 n_2)]
       = cos^2(pi q/m)

for some integers q,m with 1<=m<=N, where N is the finite order of V at 0. Thus the proposed nonresonance condition excludes a nonzero holomorphic solution.

Proof. If V is not the zero germ, holomorphicity gives a first nonzero homogeneous Taylor polynomial P_N. The lowest-order part of LV=0 is

    A_0 : Hess P_N=0.

Variable principal coefficients and lower-order terms contribute only higher Taylor degrees. Restricting V to the two smooth hypersurface germs shows P_N=0 on their tangent planes n_i^T X=0.

Define the complex linear reflections

    R_i X = X - 2 A_0 n_i (n_i^T X)/(n_i^T A_0 n_i).

They fix their tangent planes pointwise and preserve the frozen principal operator. To verify oddness, split C^3 as the tangent plane plus its nonisotropic normal vector A_0 n_i. In these linear coordinates the frozen operator has no mixed normal-tangential second derivatives and a nonzero normal-square coefficient. The polynomial P_N+P_N composed with R_i has zero value and zero first normal derivative on the plane. Successive coefficient comparison in the normal coordinate forces all its coefficients to vanish. Consequently

    P_N composed with R_i = -P_N.

Let B(X,Y)=X^T A_0^{-1}Y, E=span(A_0 n_1,A_0 n_2), and K=E^perp for this complex bilinear form. Nondegeneracy gives C^3=E direct-sum K, with dim E=2 and dim K=1. Each R_i fixes K. On E the product T=R_1 R_2 has determinant 1 and

    trace(T|E)=4 C2-2,
    eigenvalues lambda,lambda^{-1}.

The trace follows directly by multiplying the two rank-one reflection formulas: the full trace is 3-2-2+4C2=4C2-1, and the fixed K contributes 1. We have P_N composed with T=P_N.

If C2=0, it is already cos^2(pi/2); moreover N>=2 because P_N vanishes on two distinct planes. Suppose C2!=0. Since also C2!=1, lambda!=plus/minus1 and the two eigenlines in E are distinct. In coordinates (xi,eta,z) along these eigenlines and K, T acts as

    (xi,eta,z) -> (lambda xi,lambda^{-1}eta,z).

The identity R_1 T R_1=T^{-1} implies R_1 exchanges the two eigenlines. Hence for some nonzero a it acts as

    (xi,eta,z) -> (a eta,a^{-1}xi,z).

Every monomial xi^j eta^l z^h with nonzero coefficient in a T-invariant polynomial satisfies lambda^{j-l}=1. If all its monomials had j=l, the polynomial would be a polynomial in xi eta and z, both fixed by R_1. It would then be even under R_1, contradicting its oddness. Thus some nonzero coefficient has j!=l. Put m=|j-l|, so 1<=m<=N. Then lambda^m=1; write lambda=exp(2pi i q/m). The trace identity gives

    C2=(2+lambda+lambda^{-1})/4=cos^2(pi q/m).

This proves the lemma, without invoking any real positivity or an undefined complex angle.

In particular, a certified nonzero imaginary part of C2, or a certified real value outside [0,1], excludes every resonance simultaneously. Merely approximate failure to match finitely many rational angles is insufficient.

## 3. Why the hypotheses matter and what was stress-tested

The frozen polynomial reflection is legitimate; reflecting the full variable-coefficient PDE or the nonlinear hypersurfaces is unnecessary and would not in general preserve the equation. The polynomial proof avoids that possible false step.

Resonant angles are a real exception. For A_0=I and constant-coefficient Laplace operator, the nonzero harmonic polynomial Im(x+iy)^m vanishes on the planes phi=0 and phi=q pi/m. Analytic Helmholtz versions are obtained by multiplying this harmonic angular polynomial by its entire cylindrical Bessel radial series and exp(i eta z), with transverse frequency squared plus eta squared equal to k^2. Thus the local principal-symbol theorem cannot remove the listed resonance set.

Noncharacteristicity is needed for each reflection and the polynomial Cauchy recurrence. Nondegeneracy of E is used to split off the fixed line and diagonalize the two-dimensional product away from C2=0,1. This review makes no claim in omitted characteristic or degenerate cases.

The native theorem search was called for the complex statement. It returned a related real-plane result (arXiv:2108.13874 Theorem 3.10) and unrelated results; none was imported. Public web searches did not supply a needed complex theorem. The proof above is elementary and complete. The already downloaded and independently read Fernandez-Bertolin--Grochenig--Jaming arXiv:1711.05520v2 Theorem 4.1 is the real full-neighborhood analogue; its proof uses the corresponding sin(m theta) obstruction. It is contextual literature, not a theorem silently extended from real to complex geometry.

## 4. A useful conditional large-cubic asymptotic calculation

This calculation applies only if, on the proposed branch, B_R(w,u)=D_R(u)w^3+O(w^2), with corresponding differentiated expansions uniform near u_0, and u(w)->u_0, r/w^3->c=D_a(u_0)=D_b(u_0)!=0. It does not assert these premises for the actual seed.

Put p=D_a'(u_0), q=D_b'(u_0), v=(1-u_0^2)/c^2 and t=1-9/(1-u_0^2). Then the exact Gram formula gives

    S_aa -> t+v p^2,
    S_ab -> t+v p q,
    S_bb -> t+v q^2,
    Delta -> t v (p-q)^2.

Thus if u_0^2 is neither 1 nor -8, c!=0, p!=q and (t+v p^2)(t+v q^2)!=0, the needed nondegenerate/noncharacteristic conditions persist for large w. A limit of C2 with certified nonzero imaginary part would also ensure nonresonance for all sufficiently large w. This is a conditional algebraic simplification, not a certificate for the reported floating-point root.

## 5. Exact failure of an automatic zero-germ reach shortcut

Even global holomorphicity in a linear outgoing-type cone does not by itself propagate a zero identity from a local cubic graph germ to its remote graph component. Here is an exact countertest, with no PDE claim.

Let

    Omega={(r,w) in C^2: |r|>1+|w|},
    Gamma={r=2+w^3/1000}.

Omega is connected: for fixed r, shrinking w linearly to 0 stays in Omega, and the region |r|>1 at w=0 is connected. The points (2,0) and (1002,100) are in Omega intersection Gamma. However, whenever |w|=4, the graph satisfies |r|<=2+64/1000=2.064<5=1+|w|. Thus these two points lie in different connected components of Omega intersection Gamma.

For |z|<1 let R(z) be the unique root in |R-2|<1 of

    R-2-z^3 R^3/1000=0.

On |R-2|=1 the perturbation has modulus less than 27/1000<1, so Rouche's theorem gives exactly one root counting multiplicity. It is therefore simple, and local holomorphic implicit solutions patch uniquely to a holomorphic R on |z|<1. Moreover |R(z)|<3.

The globally holomorphic function

    W(r,w)=r-R(w/r)

is defined throughout Omega. Near (2,0), restriction to Gamma gives a root r near 2 of the same defining equation with z=w/r, so uniqueness gives W=0 on that graph germ. At (1002,100), however, |R(100/1002)|<3 and hence W!=0.

This explicitly refutes the pure holomorphic identity-theorem inference from the seed component to the large cubic component, even for the exact linear-cone geometry. It neither refutes Helmholtz continuation by a separately proved mechanism nor provides a physical obstacle counterexample.

## Independent verdict and first open arrow

The local complex reflection obstruction is sound, under a single common nonzero holomorphic solution defined near the collision and vanishing on both full graph germs, plus the stated symbol and Gram conditions. The one first unsupported implication for applying it to the reported remote branch is:

    the actual canonical local zero identities continue, as zeros of the same
    holomorphic PDE solution, to both graph germs at a certified nonresonant
    large-w collision point inside its legitimate continuation domain.

The approximate root or growth of r relative to w does not prove this implication. No original alternative A or B is established by this review. Terminal verdict: CHECKPOINT.
