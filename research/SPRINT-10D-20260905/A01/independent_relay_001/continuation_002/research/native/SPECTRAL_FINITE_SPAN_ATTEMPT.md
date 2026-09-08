# From a sign condition to finite count, and an exact failed energy inference

RH_MODE=RETHLAS_ONLY. History visibility: authorized continuation002 input,
staged M3, native-correct M4 and earlier local memory. This is a substantive
conditional route and an auxiliary countertest, not an original solution.

## Definitions, hypotheses and dependencies

Fix the original k>0, d and p(x)=exp(ikx dot d). Let F be a nonempty
original physical equal-data family and W_D its continuous zero extension.
Suppose every D is compactly contained in one ball B_R. The earlier M2
localization result supplies such a ball for an equal-data family; the
following argument explicitly includes containment as a hypothesis so its
spectral step does not hide that dependency.

For u,v in H^1(B_R), set

    q_R(u,v)=integral_(B_R)(grad u dot conjugate(grad v)-k^2 u conjugate(v)).

Fix D_0 in F and put V_0=span_C{W_D-W_(D_0):D in F}, with finite linear
combinations understood. Every such difference belongs to H^1_0(B_R):
local zero extension is H^1 because the physical Dirichlet trace vanishes,
and equality of the common outer field makes the difference zero near
the outer sphere. No individual W_D is asserted to lie in global H^1.

Let N_R(k^2) be the number of Dirichlet eigenvalues of -Delta on B_R
not exceeding k^2, counted with multiplicity. The only spectral input is
the standard compact-resolvent expansion on a bounded smooth domain:
there are an L^2-orthonormal eigenbasis psi_j and positive eigenvalues
lambda_j tending to infinity, with

    ||u||_2^2=sum_j |u_j|^2,
    integral |grad u|^2=sum_j lambda_j |u_j|^2, u in H^1_0(B_R).

This is the exact Dirichlet spectral theorem used here, not an assertion
that physical differences solve a common homogeneous eigenvalue problem.
M4 is the separately native-correct finite-span trace-count theorem in
candidates/M4_trace_count_v1/. Its full input and output are preserved.

# lemma lem:conditional-spectral-count

## statement
Under the preceding hypotheses, if

    q_R(f,f)<=0 for every f in V_0,                         (SIGN)

then dim_C V_0<=N_R(k^2), and

    |F|<=3^(N_R(k^2)).

The assertion SIGN is an additional, unproved physical hypothesis here.

## proof
Project V_0 onto the span of all psi_j with lambda_j<=k^2. If an element
f is in the kernel of this projection and is nonzero, its expansion has
only strictly positive coefficients lambda_j-k^2 in q_R(f,f), and hence
q_R(f,f)>0, contradicting SIGN. The projection is therefore injective,
so dim_C V_0<=N_R(k^2), including when V_0 was not a priori finite.

Write V=span_C{W_D}. It equals C W_(D_0)+V_0. This sum is direct:
each element of V_0 is zero near infinity, while W_(D_0) equals a
nonzero physical total field there. If this total field were identically
zero near infinity, its scattered part would be -p, which violates the
Sommerfeld condition on the ray -d. Thus n=dim_C V=1+dim_C V_0. Applying
M4 gives |F|<=3^(n-1)<=3^(N_R(k^2)). QED.

## What the staged M3 identity does and does not supply

M3 expresses the Hermitian form on a finite family of differences through
the physical traces on hidden interfaces. It proves an identity and
support inclusion. It does not prove that every resulting finite matrix
is nonpositive. SIGN is exactly such a simultaneous form statement,
not merely a separate scalar identity for each physical field.

The attempted shortcut was to use equality of the individual self-energy
q_R(W_D,W_D), together with the common outer field, to deduce SIGN or
finite-dimensionality. The following exact example disproves that
shortcut after the whole-exterior PDE/Dirichlet structure is dropped.

# lemma lem:equal-self-energy-does-not-control-the-span

## statement
For each fixed k>0 and d there are continuous H^1_loc fields Z_j on R^3
which all equal the coefficient-one plane p outside one fixed ball, have
the same q_R self-energy zero, and whose pairwise differences span an
infinite-dimensional strictly positive subspace for q_R. The scattered
parts are compactly supported and thus outgoing near infinity. These
fields fail the original exterior Helmholtz and physical zero-extension
requirements; this is an auxiliary algebraic energy countertest only.

## proof
Choose R>pi/k. On B_R define, with the removable value at r=0 understood,

    phi_m(r)=(1/sqrt(2*pi*R))*sin(m*pi*r/R)/r, m=1,2,...,
    lambda_m=(m*pi/R)^2.

These are smooth radial Dirichlet eigenfunctions. The identity
4*pi*(1/(2*pi*R))*integral_0^R sin(m*pi*r/R)^2 dr=1 normalizes them in
L^2(B_R), and the elementary sine orthogonality gives their mutual
L^2 orthogonality. Integration by parts gives
q_R(phi_m,phi_l)=(lambda_m-k^2) delta_ml.

Let e_0=phi_1/sqrt(k^2-lambda_1), so q_R(e_0,e_0)=-1. Enumerate any
infinite set of integers m_j with lambda_(m_j)>k^2, and set

    e_j=phi_(m_j)/sqrt(lambda_(m_j)-k^2),
    f_j=e_0+e_j, j>=1.

Then q_R(e_i,e_j)=delta_ij for i,j>=1, and e_0 is q_R-orthogonal to
every e_j. In particular q_R(f_j,f_j)=0. Extend each f_j by zero
outside B_R; it is continuous and belongs to H^1(R^3). Set Z_j=p+f_j.
Because p solves Helmholtz and f_j has zero boundary trace, the weak
Green identity gives q_R(p,f_j)=0. Also q_R(p,p)=0 pointwise. Hence
q_R(Z_j,Z_j)=0 for every j.

For distinct j,l, Z_j-Z_l=e_j-e_l, so

    q_R(Z_j-Z_l,Z_j-Z_l)=2>0.

The sequence {e_j-e_1:j>=2} is linearly independent and its span is
strictly positive: for a finite combination, q_R is the sum of squared
coefficients on the orthogonal positive e_j basis. Thus the difference
space is infinite dimensional. All Z_j equal p outside the same B_R,
and their scattered parts vanish there identically.

The exact excluded physical condition is visible in the open ball:

    (Delta+k^2)f_j=(k^2-lambda_1)e_0
                    +(k^2-lambda_(m_j))e_j !=0.

The two terms are L^2 orthogonal nonzero functions, so this is not a
small residual or an untested claim. A derivative jump also occurs at
the outer sphere under zero extension. We have not produced a domain
on whose whole exterior each Z_j is Helmholtz and on whose whole
boundary it is zero. These defects preclude an original counterexample.
QED.

## Scope, first unsupported line and reproducibility

The conditional count is a deduction from SIGN and M4. No new search
claim or numerical eigenvalue is required; the auxiliary example uses
explicit eigenfunctions and exact orthogonality. Reproduce it by
differentiating sin(alpha r)/r, evaluating its elementary radial norm,
and expanding q_R bilinearly.

The first unsupported physical line in this route is:
**original equal-data Dirichlet fields force SIGN on the whole complex
difference span**. The example refutes only the proposed inference from
common outer data and equal individual self-energy. It leaves this
genuinely physical line open. Even a finite-count conclusion would still
leave the task of excluding multiple candidates in that finite fiber.
