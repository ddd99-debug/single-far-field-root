# C087 independent physical-return hostile tests

Status: preparatory independent review research. No frozen current candidate has been read or adjudicated. These calculations require independent checking if promoted as new carrying claims. Original target: UNRESOLVED. RH_MODE=RETHLAS_ONLY; configured gpt-6-astra/ultra; hidden backend UNVERIFIED.

## 1. Exact object and review boundary

Fix the original k>0, d in S^2, and p(x)=exp(ik x dot d) with coefficient one. For an actual admissible obstacle D, write G_D=R^3 minus closure(D), Gamma_D=boundary(D), U_D=p+u_D^s, and n_D for the unit normal from solid into fluid. The exterior is connected, the whole boundary is smooth and one-sided, and U_D=0 on every physical boundary component. Only u_D^s is outgoing.

The tests below distinguish: (i) an unchanged hypothetical same-data original pair; (ii) the actual physical unit-plane-wave solution for one admissible sphere; and (iii) auxiliary source, density and illumination models. None of (ii) or (iii) is a counterpair for the original inverse problem. No assumption of an equality-preserving path, a second incidence, or a wall through the other solid is introduced.

## 2. Full-wall zero extension and source audit

### Statement and hypotheses

For one actual physical solution define E_D=U_D in G_D and E_D=0 in D. Define q_D=partial_(n_D)^+ U_D on the complete boundary. Distributionally,

    (Delta+k^2) E_D = q_D delta_(Gamma_D).                 (2.1)

For an unchanged hypothetical same-data pair, let w=E_1-E_2. Equality of far fields gives U_1=U_2 on the unbounded component W of G_1 intersect G_2. Consequently w is compactly supported, but its complete equation is

    (Delta+k^2) w = q_1 delta_(Gamma_1)-q_2 delta_(Gamma_2). (2.2)

### Proof and dependencies

Let phi be a compactly supported smooth test function. Green's second identity in G_D, with the integration region truncated outside the support of phi, gives

    <(Delta+k^2)E_D,phi>
      = integral_(G_D) U_D (Delta+k^2)phi
      = integral_(Gamma_D) q_D phi.

The exterior integration region has outward normal -n_D at its inner boundary; U_D=0 removes the term containing the normal derivative of phi. This fixes the sign. A half-space check is E(x)=x_+, E''=delta_0, q=1.

For the pair, linearity proves (2.2). Compact support uses the standard exterior Rellich implication followed by unique continuation on W: an outgoing Helmholtz difference with zero complete far field is zero there. It does not require or imply equality in a different component of G_1 intersect G_2.

All complete original walls occur in (2.2). On a relatively open patch of Gamma_1 disjoint from Gamma_2, its source is exactly q_1 delta, regardless of which side of obstacle 2 the patch lies on. On a shared patch with the same material side and equal exterior Cauchy data the two source terms cancel; other configurations require their own orientation and trace calculation.

For a nonempty sound-soft obstacle, q_D cannot vanish identically on a relatively open smooth boundary patch. Otherwise U_D and its normal derivative vanish there. The local zero extension is then a distributional Helmholtz solution on a full ball crossing that patch by (2.1). Constant-coefficient elliptic regularity and analytic unique continuation make it zero near the patch and then throughout the connected exterior. This would force u_D^s=-p, which is not outgoing; along x=-rd its Sommerfeld residual has modulus 2k. Dependencies for this last observation are local elliptic regularity and unique continuation; no claim about isolated zeros of q_D is made.

### Obligation

At every claimed passage from compact support to a homogeneous PDE, identify exactly why the right side of (2.2) vanishes as a distribution. Testing only against entire Helmholtz waves is insufficient. A small or zero far field does not prove zero wall density.

### Scope limitation and first unsupported line

This is a source-accounting identity. It does not exclude an original same-data pair. The unsupported implication being tested is “compact difference, therefore a source-free global cavity mode.”

## 3. Hidden common-fluid chambers cannot be erased

The exact pointwise partition of w, away from walls, is

    w = U_1           in G_1 intersect D_2,
    w = -U_2          in D_1 intersect G_2,
    w = U_1-U_2       in G_1 intersect G_2,
    w = 0             in D_1 intersect D_2.

Only the unbounded common-fluid component W has U_1-U_2=0 supplied by the data. An original defect construction must retain the values on every bounded common-fluid component C until a separate proof removes them.

There is an exact local deletion test. Suppose C is smooth and bounded and v is smooth up to its boundary and solves (Delta+k^2)v=0 in C. Extending only this piece by zero gives

    <(Delta+k^2)(1_C v),phi>
      = integral_(boundary C) [v partial_n phi-(partial_n v)phi]. (3.1)

Here n points out of C. This is Green's identity, so no radiation or spectral hypothesis enters. If an argument replaces v by zero in C, it changes the global source by the negative of (3.1). When v has a nonzero trace, a dipole-type term appears as well as the normal-flux term. When v has zero trace, its normal-flux source still survives. Even for a global chamber with a nonsmooth boundary, (3.1) holds with test functions supported on an individual smooth interface patch; a global formula then needs the corresponding trace and domain justification.

On a boundary piece belonging only to Gamma_1, the trace of U_1-U_2 is generally -U_2, not automatically zero. Deleting such a chamber silently changes Cauchy data and can insert an artificial wall. No evaluation of U_2 inside D_2 is required or permitted in this test.

Obligation: provide an explicit partition table with each field's actual domain, value trace and normal trace before and after any recombination or fill operation. A valid deletion must prove that its full distribution (3.1) is removed or correctly carried elsewhere.

## 4. Exact resonant-sphere test for density identification and source deletion

### Statement and scope

Take the actual admissible ball D=B_a(0), a=pi/k. Let

    Phi_k(x,y)=exp(ik|x-y|)/(4 pi |x-y|),
    (S sigma)(x)=integral_(|y|=a) Phi_k(x,y) sigma(y) dS_y.

The constant density sigma=1 is a nonzero kernel density whose exterior field and complete far field vanish. It gives a nonzero interior field. This is an auxiliary representation/source countertest on an actual physical geometry, not a second obstacle.

### Complete elementary calculation

By rotation invariance S1 depends only on r=|x|. For r>0, put s=|x-y| in the polar integral:

    S1(r) = (a/(2r)) integral_(|r-a|)^(r+a) exp(iks) ds
           = a[exp(ik(r+a))-exp(ik|r-a|)]/(2ikr).

Therefore

    S1(r) = a exp(ikr) sin(ka)/(kr),    r>a,
    S1(r) = a exp(ika) sin(kr)/(kr),    0<r<a.

At a=pi/k this becomes

    S1(r)=0                            for r>a,
    S1(r)=-a sin(kr)/(kr)               for r<a,
    S1(0)=-a.

Both traces at r=a are zero. The interior normal derivative is 1 and the exterior normal derivative is 0. The interior function solves Helmholtz, as is checked directly from f(t)=sin(t)/t and f''+2f'/t+f=0. Thus this explicitly realizes the derivative jump

    partial_n^- S1 - partial_n^+ S1 = 1.

For every observation direction omega,

    integral_(|y|=a) exp(-ik omega dot y) dS_y
      = 4 pi a^2 sin(ka)/(ka) = 0.                         (4.1)

Yet the surface measure has mass 4 pi a^2>0. Equation (4.1) exactly refutes unrestricted injectivity of the fixed-frequency plane-wave moment map on surface sources.

For an explicit compact field, put F=-S1 inside the ball and F=0 outside. Then F=a sin(kr)/(kr) inside, F has zero boundary value and interior outward derivative -1, and

    (Delta+k^2)F = delta_(|x|=a).                          (4.2)

Take a smooth compactly supported phi equal to one on a neighborhood of the closed ball. Its source pairing is

    <(Delta+k^2)F,phi> = k^2 integral_(B_a) F
       = 4 pi a/k integral_0^pi t sin(t) dt
       = 4 pi a^2 > 0,

where the primitive is sin(t)-t cos(t). Thus this source is missed by every real k-shell plane-wave moment but detected by a compact test function. The exact distinction between those test classes is operationally relevant to every proposed source-deletion proof.

### Actual physical density versus auxiliary density

Let q_phys=partial_n^+ U_D for the actual coefficient-one plane-wave solution of this ball. Its physical representation is U_D=p-S q_phys outside, with V q_phys=p on the whole boundary, where V is the common trace of S. For every constant c in C set

    q_c=q_phys+c.

Then V q_c=p and p-S q_c=U_D everywhere outside the ball, with exactly the same complete far field. Nevertheless q_c is the physical normal derivative only when c=0. The exact Cauchy residual is

    q_c - partial_n^+(p-S q_c) = c.                       (4.3)

The continuation p-S q_c inside the ball equals c a sin(kr)/(kr), with interior normal derivative -c, whereas the physical zero extension is zero there. This difference is precisely the hidden resonant interior mode.

The physical representation itself follows from the full-wall source identity and outgoing whole-space uniqueness: E_D-p+S q_phys is globally homogeneous and outgoing, hence zero. Equivalently it follows from the exterior Green representation formula. No nonresonance assumption is needed for the actual q_phys.

At any fixed point x0 of the sphere, p(x0) is nonzero and

    q_c(x0)/p(x0)=q_phys(x0)/p(x0)+c/p(x0).

As c varies this fills the complex plane while all exterior observations and whole-wall Dirichlet data stay fixed. Consequently no pointwise half-plane or sign property of the alleged density ratio can follow from those density equations alone. This does not refute a sign property proved specifically for the uniquely defined physical q_phys under additional same-pair constraints.

A further physical check is the spherical mean. The mean of the incident plane wave is j0(kr)=sin(kr)/(kr). At ka=pi the mean scattered field is zero: it is an outgoing radial solution with zero value at r=a. Thus the mean physical normal derivative is k j0'(pi)=-1/a. A density gauge that sets this mean to zero has changed the physical flux even though the entire exterior representation is unchanged.

### Fair scope of this attack

An arbitrary density solving V q=p still gives the correct exterior physical solution by exterior Dirichlet uniqueness. Such densities can legitimately be used to construct an actual obstacle pair. It is unnecessary to impose (4.3)=0 merely to certify the exterior field. The extra obligation arises only where a proof identifies q with physical wall flux, uses zero extension into the solid, or derives a density positivity/Cauchy claim. This test must not be used to reject an otherwise valid exterior construction just because its density representation is nonunique.

### Source grounding and applicability

paper_id: RICAM-Report 2010-06. Authors: O. Steinbach and G. Unger. Title: *Convergence analysis of a Galerkin boundary element method for the Dirichlet Laplacian eigenvalue problem*. theorem_id: Theorem 2.1. arXiv id: none identified. [Primary source](https://www.ricam.oeaw.ac.at/files/reports/10/rep10-06.pdf); downloaded PDF and extracted text are in this directory. Section 2 definitions and the full proof on printed pages 3–4 were read.

The source result used for context is: for a bounded simply connected Lipschitz Omega in R^3 and real positive k, a nonzero Dirichlet eigenfunction u at k^2 has a nonzero outward normal derivative in the kernel of the Helmholtz single-layer boundary operator V(k). Conversely, nonzero t in H^(-1/2)(boundary Omega) with V(k)t=0 gives the interior Dirichlet eigenfunction u=S(k)t, whose normal derivative is t. The operator V is a boundary trace, while S is the potential. The ball meets all of these hypotheses. The source proof uses exterior uniqueness and the normal-derivative jump. The direct ball computation above does not require this theorem as a black box. Density nonuniqueness is not obstacle nonuniqueness.

### Executed certificate and limitation

The first script, exact_hostile_tests.py, failed honestly because SymPy is not installed. Its source and raw failure log are preserved. No package or alternate interpreter was installed. The repair exact_hostile_tests_stdlib.py uses only Fraction arithmetic to differentiate Laurent-polynomial coefficients of sin(t) and cos(t), proving the radial ODE and the antiderivative and checking the exact boundary derivative and nonzero compact-source pairing using sin(pi)=0, cos(pi)=-1. Its raw log reports ALL_EXACT_ASSERTIONS_PASSED. This executable checks the algebra, not obstacle-pair existence or the analytic dependencies of section 2.

## 5. Exact coefficient-one incidence test

### Modal formulation

Choose any orthonormal complex spherical-harmonic basis Y_lm on S^2. For r>R containing the actual obstacle, project an exterior Helmholtz field U into a single radial mode u_lm(r). The radial ODE has the form

    u_lm(r)=A_lm h_l^(1)(kr)+B_lm h_l^(2)(kr).

Here h^(1)=j+i y and h^(2)=j-i y; h^(1) is outgoing and h^(2) incoming. These are mode-by-mode identities. The two infinite series of incoming and outgoing pieces need not converge separately at a finite radius for a plane wave; no such separate convergence is assumed.

The coefficient B_lm is determined from exact Cauchy data at a single exterior sphere by

    B_lm = [h_l^(1)(kR) u_lm'(R)
             -k(h_l^(1))'(kR)u_lm(R)] / [-2i/(kR^2)].      (5.1)

The denominator is the radial Wronskian. Adding an outgoing field changes A_lm only and leaves (5.1) unchanged.

The coefficient-one plane wave has the regular expansion

    p_d(r theta)=4 pi sum_(l,m) i^l j_l(kr)
                         Y_lm(theta) conjugate(Y_lm(d)).

Since j_l=(h_l^(1)+h_l^(2))/2, its exact incoming coefficients are

    B_lm^(p)=2 pi i^l conjugate(Y_lm(d))   for every l,m.  (5.2)

An alleged physical field must satisfy (5.2) in every mode. Finite matching or matching after an unspecified entire-field change does not establish it. Equation (5.1) makes this obligation testable using only an outer sphere, so it never evaluates through a solid.

### Complete derivation and dependencies

Projecting the Helmholtz equation and using -Delta_(S^2)Y_lm=l(l+1)Y_lm gives u''+2u'/r+[k^2-l(l+1)/r^2]u=0. Its standard real basis is j_l(kr), y_l(kr), with W_z(j_l,y_l)=1/z^2; changing to h^(1), h^(2) gives W_r=-2i/(kr^2). Solving the two-by-two Cauchy system gives (5.1). For every l>=0 and z>0, the Legendre integral integral_(-1)^1 exp(izt)P_l(t)dt=2i^l j_l(z), combined with Legendre orthogonality, gives coefficient (2l+1)i^l j_l(z). Substituting the spherical-harmonic addition theorem P_l(theta dot d)=4 pi/(2l+1) sum_m Y_lm(theta) conjugate(Y_lm(d)) gives the precise plane-wave coefficient used above. The Wronskians, integral and addition theorem are [DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1), [10.54.2](https://dlmf.nist.gov/10.54.E2) and [14.30.9](https://dlmf.nist.gov/14.30.E9). These explicit classical identities are analytic dependencies of the modal test, not a new inverse-scattering theorem. SOURCE_NOTES.md records the primary-source definitions and normalization checks.

For a finite complex illumination measure mu, the same projection gives

    B_lm^(mu)=2 pi i^l integral_(S^2) conjugate(Y_lm(omega)) dmu(omega).

Equality with (5.2) for all modes implies mu=delta_d. Indeed the difference annihilates all spherical harmonics, hence all restrictions of polynomials (each polynomial restricts to a finite harmonic sum), hence all continuous functions by polynomial density on the compact sphere, hence is the zero finite measure. This uses uniqueness of finite measures, not an L2 identification of delta_d.

### Exact hostile examples

Standing incidence cos(kx dot d) has incoming coefficients equal to (5.2) times [1+(-1)^l]/2; all odd degrees are absent. Conjugating an actual total field produces p_(-d)+conjugate(u_d^s), whose scattered part is incoming, so conjugation alone does not produce the physical solution at -d.

For any finite cutoff L, take a nonzero real normalized spherical harmonic Y of degree L+1 and set mu=delta_d+c Y dS. Every incoming coefficient through degree L is exactly the plane-wave coefficient. At degree L+1 at least one changes. The entire Herglotz perturbation is a multiple of j_(L+1)(kr)Y(theta). Thus even exact finite-mode agreement is not complete incidence matching. This is an auxiliary illumination example, not an original physical pair.

A common nonzero scalar c multiplying delta_d can be removed by dividing both total fields by c; the full far fields scale by the same factor. A general measure c delta_d+eta cannot be repaired by that scalar operation unless eta=0. Any rotation, translation or scaling requires its exact transformation of k, d, amplitude, observation directions and far-field phase; it does not create new incidences on an unchanged obstacle without actual geometric symmetry.

### First unsupported line

The line to attack is the passage from an auxiliary entire illumination, finite modal identity, or coordinate-modified field to the exact infinite sequence (5.2) for the unchanged original geometry.

## 6. Candidate review obligations

| Candidate step | Required physical evidence | Exact hostile test |
|---|---|---|
| Uses q as physical density | q equals the exterior normal trace, on every original wall and with fixed normal convention | Sphere q_phys+c gives residual c while all exterior fields agree |
| Erases an original wall source | Full distribution (2.2) cancels, not only its Helmholtz moments | Constant sphere source: all shell moments zero, compact-cutoff pairing 4 pi a^2 |
| Deletes or fills common fluid | Correct value and normal trace transport across every retained interface | Formula (3.1), including the value/dipole term |
| Replaces illumination by p_d | Every incoming coefficient equals (5.2), including amplitude | Standing wave and degree-(L+1) Herglotz perturbation |
| Infers additional directions | Actual symmetry of the complete original pair or a separate measurement-preserving theorem | Conjugation changes outgoing to incoming; coordinates alone change the problem |
| Claims a new physical wall | Complete closed one-sided smooth boundary, correct material side, exterior connectedness, U=0 everywhere, actual p_d plus outgoing remainder | Local zero sheet or finite sampled wall is insufficient |
| Claims a distinct endpoint | Two actual admissible obstacles, exact full data equality, and a proof they differ after every normalization | No density gauge change, same-obstacle representation change or diagonal endpoint counts |

## 7. Current review conclusion and reproduction

No candidate verdict is available because no complete frozen statement/proof was supplied in this first independent round. The source and density calculations have complete local proofs and exact algebraic tests; the modal test has its explicit classical harmonic dependencies stated. They are an independently prepared attack packet, not independent acceptance of an author theorem. No formalization or verifier call was performed.

Reproduce the executed exact algebra by running the existing interpreter at

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe

on this directory's exact_hostile_tests_stdlib.py from the generation workspace. The PDF extraction used the already installed pdftotext executable. No installation, service, Git, Goal or other control operation occurred.

The first open review arrow is: obtain the complete frozen candidate statement and proof, then reconstruct its physical-return step against the complete domains, sources, Cauchy data and incoming coefficient test above. A failed test must be reported as the exact first unsupported or false implication, with missing evidence distinguished from a false mathematical claim.
