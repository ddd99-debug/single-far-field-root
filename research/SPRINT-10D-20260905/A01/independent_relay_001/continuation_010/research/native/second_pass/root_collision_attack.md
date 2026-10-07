# A tested complex-collision route for the actual highest channel

RH_MODE=RETHLAS_ONLY; Device A; configured mathematical model gpt-6-astra / ultra. This is fresh second-pass work. The supplied current input, its complete references, the allowed exact old seed, and public primary literature are the dependency boundary. All statements about the annular family are auxiliary to the unchanged fixed-plane obstacle problem. No full original proof is claimed.

## Exact starting point and a second coordinate form

The audited highest series is D(r,u,w)=sum_(n>=0) H_n(r,u)w^n. On its actual identity band it satisfies

    D_rr+2D_r/r+D
      +r^(-2){partial_u[(1-u^2)D_u]-(w partial_w+1)^2 D/(1-u^2)}=0.   (1)

Its two boundary identities are the germs D(R+B_R(w,u),u,w)=0, R=a,b, with the exact cubic B_R from the current input. These identities are initially germs, not assertions about all complex r,u,w.

An independent coordinate calculation gives a useful check. Put xi=x_1+i x_2, eta=x_1-i x_2, p=xi eta, v=x_3. A holomorphic azimuth-(n+1) term has the form xi^(n+1) a_n(p,v), locally away from the axis. Since Delta=4partial_xi partial_eta+partial_v^2, its Helmholtz equation is

    4p a_(n,pp)+4(n+2)a_(n,p)+a_(n,vv)+a_n=0.

For F(q,p,v)=sum q^n a_n(p,v), q=t xi, this becomes

    4p F_pp+8F_p+4q F_pq+F_vv+F=0.                         (2)

The summation is valid on a common local convergence domain, or coefficientwise formally. This is an exact reformulation, not a global entire bound. In particular the coefficient n in the first-order p derivative is not permission to discard latitude dependence.

## A conditional large-radius collision mechanism

Set s=(1-u^2)^(1/2) on a local branch away from u=+-1, A_R=-K_R/kappa_R, and let e_a(u)=ec s^2, e_b=0 be the actual quadratic controls. The full canonical cubic profiles are

    b_(R,1)=s A_R,
    b_(R,2)=s^2(e_R^constant+A_R^2/R),
    b_(R,3)=s^3(C_R A_R^3+2A_R e_R^constant/R),
    C_R=(R^2+4)/(6R^2),

where e_a^constant=ec and e_b^constant=0. Thus the difference of the two graph radii is

    a-b+s(A_a-A_b)w+s^2 G(u)w^2+s^3 F_3(u)w^3,            (3)
    G=ec+A_a^2/a-A_b^2/b,
    F_3=C_a A_a^3+2A_a ec/a-C_b A_b^3.

**Conditional proposition.** Suppose the exact F_3 has a simple zero u_0 different from +-1 and b_(b,3)(u_0)!=0. Then the two exact cubic graphs have a complex intersection branch, for sufficiently large w,

    u(w)=u_0-G(u_0)/(s(u_0)F_3'(u_0)w)+O(w^(-2)),
    r(w)=b_(b,3)(u_0)w^3+O(w^2).                         (4)

**Proof.** Put tau=1/w and divide (3) by w^3. The resulting holomorphic equation is

    s^3 F_3+tau s^2 G+tau^2 s(A_a-A_b)+tau^3(a-b)=0.

At (u_0,0) its u derivative is s(u_0)^3 F_3'(u_0)!=0. The ordinary holomorphic implicit-function theorem gives u(tau) and its displayed derivative. Substitution into the outer cubic gives r. No Helmholtz continuation is asserted in this argument.

This mechanism was chosen because r grows cubically while w grows linearly. On a fixed compact u set, normalized Cauchy bounds for the outgoing highest series give a sufficient exterior convergence region of the form

    |r|>M_0 A,     A M_1 |w|/|r|<rho,                    (5)

with finite constants and a sufficiently enlarged angular constant A. Polynomial factors in n,l are harmless after strict inequalities. One obtains (5) by multiplying the outgoing jet bound by the fixed-r large-degree Hankel bound and the exponential-in-l spherical-harmonic bound on that compact u set, then summing l>=n+1 and n. The common factor exp(i r) in the integer Hankel formula is harmless at each finite r. The precise constants may be very poor; their values were not estimated here. Relation (4) eventually satisfies any such fixed region.

This observation addresses the *location of an endpoint* relative to outgoing analyticity. It does not establish the continuation of either boundary zero germ to that endpoint. That distinction is the central unresolved issue in this attempted route.

## The exact local obstruction at a reachable collision

For (1), the principal matrix at a point with rw(1-u^2)!=0 is

    g=diag(1,(1-u^2)/r^2,-w^2/[r^2(1-u^2)]).

For the two zero-graph normals n_R=(1,-B_(R,u),-B_(R,w)), use the complex bilinear form, without conjugation:

    S_RS=n_R^T g n_S
        =1+(1-u^2)B_(R,u)B_(S,u)/r^2
           -w^2 B_(R,w)B_(S,w)/[r^2(1-u^2)],
    chi=S_ab^2/(S_aa S_bb).                              (6)

**Local proposition.** Let a holomorphic solution of (1) be defined on a connected neighborhood of a transverse intersection of these analytic graphs, and vanish on both graph germs there. Suppose S_aa S_bb!=0 and S_aa S_bb-S_ab^2!=0. If chi is not cos^2(pi q/m) for any integers q,m with m>=1, the solution is identically zero in that neighborhood. In particular Im chi!=0 suffices.

**Proof.** If the solution is nonzero, let P_N be its first nonzero homogeneous Taylor polynomial at the intersection. The lowest-order PDE is the constant principal equation g:D^2 P_N=0, and P_N vanishes on the two tangent hyperplanes. The linear reflection

    R_i=I-2g n_i n_i^T/S_ii

preserves that principal equation. The polynomial P_N+P_N composed with R_i has zero value and zero conormal derivative on the i-th plane. Since S_ii!=0, the polynomial Cauchy recurrence in the noncharacteristic normal variable forces this polynomial to be zero. Thus P_N is odd under both reflections and invariant under their product.

The nondegenerate two-dimensional normal plane has product eigenvalues lambda,lambda^(-1), where lambda+lambda^(-1)=4chi-2. The one-dimensional common tangent space is fixed. If lambda is not a root of unity, an invariant polynomial in eigenvector coordinates can contain only monomials with equal exponents in the two normal coordinates. Each reflection interchanges those coordinates up to reciprocal factors and fixes their product and the tangent coordinate. It therefore fixes every invariant polynomial, contradicting the oddness of nonzero P_N. Hence lambda must be a root of unity, which gives chi=cos^2(pi q/m). This proves the assertion. The stated nondegeneracy excludes the exceptional Jordan case chi=1.

The technique was independently checked by the physical worker in `root_collision_review.md`. Public primary grounding was arXiv:1711.05520v2, Fernandez-Bertolin--Grochenig--Jaming, *From Heisenberg uniqueness pairs to properties of the Helmholtz and Laplace equations*, Theorem 4.1. Its complete relevant real statement is: in a domain of R^d, d>=3, two smooth hypersurfaces through a point whose unit normal angle is not in pi Q force any Helmholtz solution defined on that full domain and zero on both to be zero. The downloaded proof was read; it uses the first nonzero spherical-harmonic block and sin(m theta). That real theorem is not applied to complex points. The displayed reflection proof supplies the required complex version and its additional nondegeneracy hypotheses.

## Actual finite-seed tests and their limits

`root_collision_probe.py` uses the actual parity H systems, Y_l=S_l-S_(l+2), the complete K_R latitude sum, and the actual quadratic ec formula independently extracted in `highest_channel_test.md`. It uses the already installed flint runtime only; no software was installed. Both the infinite seed and the analytic graph were truncated only for exploration. Complex Newton steps and latitude evaluation use binary64 after a high-precision finite seed solve. This is not an interval certificate.

The two independent cutoffs L=40,Q=256 and L=64,Q=512 gave, for one selected root of F_3,

| quantity | L40/Q256 | L64/Q512 |
|---|---|---|
| Re u | 0.0763731263991115 | 0.0763731263991141 |
| Im u | -0.0860567602732334 | -0.0860567602732379 |

At the second cutoff G was approximately -3294.2500811+13887.1654539i, F_3' approximately 6.36714024e7-2.98528841e7i, and A_b approximately 2.50460984+1.34081818i. These values support the proposed simple-root and nonzero-cubic tests but do not certify them. High-l truncation creates additional apparent complex roots; the long root inventories must not be read as exact zero lists.

`root_collision_branch.py` then solved the *finite* collision equation at w=1,2,5,10,20,50,100,200. At w=1 it obtained r approximately 11.1118682+6.2839867i and chi approximately 0.99018484-0.01061867i. At w=100 it obtained r approximately 318676.767+4084486.600i, |r|/|w| approximately 40968.995, and chi approximately 0.98927373-0.00268223i. The relative graph residual there was about 7.1e-10; its growth reflects numerical cancellation and is not a bound on any mathematical error. Raw JSON retains every sample. No positivity, nonresonance or zero has been certified for the infinite actual functions by these floating-point outputs.

## Hostile check: why the route does not yet prove zero entire radius

Even granting exact counterparts of all the numerical zeros, the proposed proof still requires both identities D(a+B_a,u,w)=0 and D(b+B_b,u,w)=0 to hold for the *same holomorphic branch* near the far collision. Their known small-w germs lie at finite shell radii. The guaranteed region (5) can intersect a cubic graph in multiple components. It contains the far branch eventually because |r| grows like |w|^3, but it need not contain a path on that graph joining the original zero germ to that branch. The unknown analytic radius rho can be arbitrarily smaller than the scale needed for this joining argument. Endpoint membership in (5) is not a continuation proof.

The supplied translated outgoing dipole demonstrates the broader danger: a finite singularity of the total diagonal can be entirely outgoing while the incident field is zero. The new calculation does not erase that counterexample. The local proposition above only rules out a nonresonant collision if the total field is already known holomorphic there *and* both zero identities have reached it. Neither a formal substitution of large w into the boundary identity nor a chosen analytic branch is justified by the material pullback.

There is also a fresh exact counterexample to the proposed identity-theorem shortcut in a connected domain of precisely the linear-cone type. Let

    Omega={(r,w) in C^2: |r|>1+|w|},
    Gamma={r=2+w^3/1000}.

The domain Omega is connected: in coordinates (r,z=w/r) it is |z|<1, |r|>1/(1-|z|); first shrink z to zero at fixed r, then move in the connected exterior disk in r. Both (2,0) and (1002,100) are in Omega intersect Gamma. However no point of that intersection has |w|=4, because there |r|<=2+64/1000=2.064<5. Thus the two points belong to different components of the restricted graph.

For |z|<1 let R(z) be the unique root in |R-2|<1 of

    R-2-z^3 R^3/1000=0.

On |R-2|=1 the last term has modulus at most 27/1000<1. Rouche's theorem gives exactly one root counting multiplicity, hence a simple root, and the holomorphic implicit-function theorem and uniqueness give a single holomorphic R on |z|<1. Now

    V(r,w)=r-R(w/r)

is holomorphic on all of connected Omega. Near (2,0), a point on Gamma solves the defining equation for R and has |r-2|<1, so V vanishes on that graph germ. At (1002,100), |R(100/1002)|<3, so V is nonzero. This construction proves that connectedness of the ambient outgoing cone and membership of a distant graph point do not propagate the near zero identity. It is an analytic countertest of that particular inference; V is not asserted to solve the diagonal Helmholtz PDE. Extra PDE structure could in principle supply the missing connection, but none has been proved here.

The first unproved implication for this mechanism is therefore:

    the two canonical small-w boundary zero germs continue to the same
    nonresonant complex intersection inside a guaranteed outgoing
    holomorphy domain, under the hypothesis of entire incidence.

Certifying the selected finite-seed zero alone would leave this earlier analytic connection unresolved. That is why no unchanged seed certificate was rerun and no numerical root was promoted to a global obstruction.

## Reproduction

Use only the authorized existing interpreter. Run `root_collision_probe.py --L 40 --Q 256 --output <new allowed log filename>` and its L64/Q512 counterpart, then `root_collision_branch.py` after changing its output filename if preserving this frozen run. The source imports `highest_probe.py` only for existing radial/root/quadrature helper routines. `root_collision_branch.py` imports the new root probe. Checksums in the root packet bind all these dependencies. Outputs are explicitly EXPLORATORY_NONCERTIFIED. No verifier was called on this incomplete original-target route.
