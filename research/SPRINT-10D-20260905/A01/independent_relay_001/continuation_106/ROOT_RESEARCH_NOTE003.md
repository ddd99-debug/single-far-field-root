# Actual screen comparison with coincident outer rims

ROOT AUTHOR RESEARCH, NOT INDEPENDENT REVIEW, NOT ACCEPTED. This is a proposed further physical diagnostic and route countertest. It must not inherit acceptance from A's previous draft or from C101. No numerical scattering, scanning or new model helper was used.

## Exact new input and why the former tail proof does not apply

Normalize only by the fixed similarity k=1, d=e3, with p=exp(ix3). Fix b,h,H>0 with H>h, and 0<c<1. Put Rcap=b+H, beta1=b, beta2=b+h and

    K1=closed B_b union {r omega:b<=r<=Rcap, omega3=c},
    K2=closed B_(b+h) union {r omega:b+h<=r<=Rcap, omega3=c}.

These are solely screen limits, not admissible endpoints. K1 is contained in K2 and their maximum radii agree. There is NO larger-screen open tail beyond all of K1, so the published author draft's interval J proof cannot be reused here.

For each j define the actual limit solution by the same fixed ambient H1(B_L) closed-union space construction as in A's Lemmas 2--5, with the complete outgoing sphere DtN and exact load (partial_r-T)p. This assumption is a carrying proof obligation below for the actual finite family, not a freely loaded screen field.

## Proposed complete screen contradiction

Assume these two exact fixed-p limit far fields agree. Both complete fluid complements are connected, by radial escape past the finite screen rim. Rellich and continuation then identify their total fields on G2=R3 minus K2. On the sphere r=beta2 away from omega3=c, U1 is a genuine smooth fluid field. U2 has its zero ball trace. Equality on the exterior side therefore gives U1(beta2,omega)=0 for every omega3 != c. Only U1 is used on this inner sphere; U2 is never evaluated in its solid.

Choose the open angular cap F={omega in S2:omega3>c}. Its boundary is a smooth circle. The whole cone r>b, omega in F is contained in U1's actual fluid, including all large r. On the spherical annulus b<r<beta2 with angular cap F, U1 has zero traces at r=b, r=beta2 and on the side cone omega3=c. The side trace is the retained screen constraint, since beta2<Rcap.

Let phi_n be a complete orthonormal Dirichlet eigenbasis of -Delta_(S2) on F, with eigenvalues lambda_n>=0 tending to infinity, including all multiplicities. This is the ordinary compact-resolvent Dirichlet problem on the fixed smooth cap; no azimuthal projection or mode cutoff is imposed. Define

    a_n(r)=integral_F U1(r,omega) conjugate(phi_n(omega)) d omega.

Angular integration by parts, retaining both zero side traces, gives in distributions and then classically on b<r<beta2

    (r^2 a_n')'+(r^2-lambda_n)a_n=0,
    a_n(b)=a_n(beta2)=0.

Multiplying by conjugate(a_n), integrating and using the real part yields

    integral_b^beta2 [r^2 |a_n'|^2+(lambda_n-r^2)|a_n|^2] dr=0.

Thus every coefficient with lambda_n>beta2^2 vanishes identically. Only finitely many angular eigenfunctions remain; no claim that their coefficients are freely assignable, single-phase, or independently real-loaded is made. Completeness identifies U1 on the whole open cap annulus with that finite separated sum. Each remaining radial solution extends by its ODE to every r>b. Each phi_n is real analytic in the interior of F. The finite sum is a source-free analytic Helmholtz field on the entire cone r>b, omega in F. It agrees with actual U1 on an open annulus there, so unique continuation identifies it with U1 on that whole connected actual cone. This continuation never crosses material or a screen.

For each retained coefficient let q_n=r a_n. It solves

    q_n''+(1-lambda_n/r^2)q_n=0.

With E_n=|q_n|^2+|q_n'|^2,

    |E_n'| <= lambda_n E_n/r^2.

Gronwall from any fixed r0>b bounds E_n for all r>=r0, because integral_r0^infinity r^(-2)dr is finite. Hence a_n=O(1/r). At any fixed interior angular point, the finite sum is O(1/r). The actual field instead is exp(ir omega3)+O(1/r), from the exact coefficient-one plane and outgoing exterior reconstruction. Its modulus is bounded below for all sufficiently large r. Contradiction.

This candidate proof excludes equal limit far fields without an exposed straight-screen tail. The nonautomatic input is the complete cap spectral reduction from a second FULL sphere zero trace plus the retained entire cone side trace. Its elementary finite-partial-wave far-radius obstruction has method ancestry in the existing finite-support records; that ancestry must be recorded and is not a new worldwide claim.

## A positive-width SC family with these exact limits

Let e_delta(mu)=exp(-((mu-c)/delta)^2), 0<delta<1, and define the whole finite radial bodies

    R1_delta(mu)=b+H e_delta(mu),
    R2_delta(mu)=b+h+(H-h+delta)e_delta(mu),
    Dj_delta={r omega:0<=r<Rj_delta(omega3)}.

Their radial difference is h(1-e_delta)+delta e_delta>0 everywhere. Each complete material is a smooth ball-like domain with connected whole boundary and exterior, as in A's exact radial topology construction. At positive delta there is no shared point or common wall. No component is left detached. For fixed parameters these closed materials decrease as delta decreases: e_delta and (H-h+delta)e_delta both do so. Their intersections are exactly K1,K2 above. They lie inside a single fixed outer ball for delta<1.

The existing closed-union-space argument must be explicitly specialized to each of these monotone families: zero screen traces, compactly supported actual-fluid tests, common outer collar, full spherical DtN, limiting kernel zero, and strong H1/full far-field convergence. Its proof depends on monotonicity, support and connected limiting fluid, not on identical Gaussian amplitudes. If all these steps are checked for this exact second family, the proposed screen contradiction gives q=||f1_*-f2_*||>0 and then an existential q/2 lower bound on the full normalized far-field distance for every sufficiently small positive delta. Scaling back gives q/(2k). No numerical threshold, uniform Euclidean separation or all-derivative bound as delta->0 is claimed.

## Scope and first remaining arrow

This is a further specified CB/SC construction diagnostic, not P1/P2, a connected return, an enlargement of C105's protected range, or general uniqueness. It changes the specific attempted escape of aligning screen outer rims; it does not exclude arbitrary port geometries, finite moderate widths, nonaxisymmetric designs, or original nonnested pairs.

Before using it as a carrying result: check cap H1 projections and both side/radial trace conditions, the finite spectral identity and continuation on the complete actual cone, all-mode physical limit construction, and exact old finite-support scope. If this can be incorporated before independent reviews, include its full new statement/proof/dependencies explicitly. Otherwise preserve it as unsubmitted author follow-through. Do not call this root note an independent report or let a narrower fresh return cover it implicitly.
