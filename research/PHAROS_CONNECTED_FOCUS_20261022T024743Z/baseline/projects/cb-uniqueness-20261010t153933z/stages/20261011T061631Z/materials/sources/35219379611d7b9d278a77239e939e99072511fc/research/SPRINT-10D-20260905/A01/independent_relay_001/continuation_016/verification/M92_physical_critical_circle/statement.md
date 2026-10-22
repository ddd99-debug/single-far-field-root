# Complete C016 physical critical-circle and second-wall candidate

Original full uniqueness problem remains OPEN. The following are scoped claims, not the original endpoint. No prior PASS is a premise.


# Part 1: genuine physical critical circle

# Exact scoped statement for independent verification

Fix normalized k=1 and d=e_z, with incident field exactly exp(i z), coefficient one. Let g0=2710564338967/10^12 and mu0=7894904058377/10^13.

Claim: there exist g in [g0−1/100000,g0+1/100000] and mu in [mu0−1/100000,mu0+1/100000] such that for D_g=B_3(0) union B_3((6+g)e_z), the genuine outgoing sound-soft total field U_g satisfies dU_g/dnu=0 at every point 3*xhat on the first sphere with xhat dot e_z=mu.

This is a circle of full spatial boundary critical points because U_g vanishes on the whole boundary. Both balls are disjoint, analytic, bounded, and have connected common exterior. The same intermediate statement transfers to every already fixed original k>0,d by radius/center scaling 1/k and a rotation sending e_z to d, preserving coefficient-one incidence.

This is NOT a construction of two distinct obstacles with identical far-field data. It does NOT resolve alternative A or B of ORIGINAL_PROBLEM.md. The verification target is exactly this intermediate physical critical-circle claim, supported by CERTIFICATE_PROOF.md, dyadic_interval.py, certify.py, the final actual certificate_output.txt, and exact JSON raw endpoint evidence. Numerical search and convergence files are discovery evidence only.

# Part 2: smooth second-wall phase obstruction

# Smooth simple critical curve: a second-wall phase obstruction

Status: CANDIDATE, fresh verification pending. Original problem UNRESOLVED.

**General smooth-wall assertion.** Let Sigma be a C∞ one-sided boundary
patch in R³ and let U be a complex C∞ solution of (Delta+k²)U=0 up to its
exterior side, with U=0 on the whole patch. Let q=partial_nu U on Sigma,
where nu points to that side. Suppose C is a smooth curve in Sigma on
which q vanishes, and p belongs to C. Choose a smooth unit tangent vector
tau to Sigma normal to C, and write c=partial_tau q on C. Suppose c(p)!=0.
If

 Im(Delta_Sigma q(p)/c(p)) != 0,

then U has no zeros on the exterior side in a sufficiently small tubular
neighborhood of p, apart from the original wall itself. The expression's
nonvanishing is unchanged by reversing tau. In particular no second
complex zero hypersurface can emerge from this simple critical curve
into that exterior neighborhood. No symmetry or analyticity of Sigma is
assumed in this local assertion.

The following spherical version includes its explicit numerical diagnostic.

Let a>0, k>0 and mu0 in (-1,1). Let a complex axisymmetric C∞ function
U(r,mu), defined for r>=a in a neighborhood of (a,mu0), satisfy

 U_rr+(2/r)U_r+r^(-2)L_mu U+k² U=0,
 L_mu f=(1-mu²)f''-2mu f',
 U(a,mu)=0.

Write q(mu)=U_r(a,mu). Suppose q(mu0)=0 and c=q'(mu0)!=0.
If Im(q''(mu0)/q'(mu0))!=0, there are eps,delta>0 such that

 U(r,mu)!=0 for a<r<a+eps and |mu-mu0|<delta.

Thus a simple critical latitude can coexist with a local absence of any
second complex zero wall in the exterior side. More precisely, a C² real
graph mu(t), mu(0)=mu0, t=r-a>=0, satisfying U(a+t,mu(t))=0 for all small
t>0 would require

 mu'(0)=0,
 mu''(0)/2 = L_mu q(mu0)/(6 a² q'(mu0)).

The right side would have to be real, so the displayed nonzero-imaginary-part
condition rules it out. The stronger no-other-zero conclusion above follows
from the real implicit function theorem, not just from excluding graphs.

The spherical PDE assertion applies to a genuine axisymmetric physical total
field when its stated q values have been established. The general version
above does not require symmetry but retains its specified simple critical
curve hypotheses. Neither version settles the case where the phase ratio
is real or imposes a new restriction on the original uniqueness target.

There is also an exact auxiliary Helmholtz example on a spherical annulus
with k=a=1 whose q(mu)=mu+i mu². It has a whole critical equatorial circle
and satisfies this phase obstruction. This auxiliary field is not claimed
to have coefficient-one plane incidence plus an outgoing scattered part.

The numerical two-ball root and its approximate ratio in OUTPUT.json remain
DIAGNOSTIC_ONLY. Neither its exact existence nor the sign of its exact ratio
is certified by the numerical file. No physical equal-far-field pair is claimed.

# Part 3: exact all-degree coaxial translation

# Exact coaxial outgoing-to-regular translation, k=1

Use standard Legendre polynomials P_n with P_n(1)=1, spherical Bessel
j_n, and outgoing spherical Hankel h_n=h_n^(1)=j_n+i y_n. Thus
h_0(r)=-i exp(i r)/r. All polar axes in this statement point along the
same fixed global +e_z direction.

Put the target center at zero and the source center at +R e_z. Let
a_i,a_j>0 and R>a_i+a_j. For x=r omega write mu=omega dot e_z,
rho=|x-R e_z|, and mu_s=(x_z-R)/rho. The unit source surface mode is

    f_m^+(x)=h_m(rho) P_m(mu_s)/h_m(a_j),      m>=0.

Its value on the source sphere is P_m(mu_s), so a source surface
Legendre coefficient b_m multiplies this function without any further
angular normalization factor. The denominator h_m(a_j) is nonzero.

Write

    P_m(t)=sum_{j=0}^{floor(m/2)} c_mj t^(m-2j),
    c_mj=(-1)^j (2m-2j)!/[2^m j!(m-j)!(m-2j)!],
    L_m(D)=sum_j c_mj (-1)^j D^(m-2j).

Then for every m>=0 and every 0<=r<R,

    f_m^+(r,mu)
      = sum_{l=0}^infinity (2l+1) j_l(r)
          [L_m(partial_R) h_l(R)/h_m(a_j)] P_l(mu).       (T1)

The series is absolutely and uniformly convergent on every compact
r<=a<R, mu in [-1,1]. For fixed m, all finitely many R derivatives
used to obtain (T1) can be interchanged with the full series. A radial
derivative can also be interchanged on compact positive-r intervals.
The center value at r=0 is interpreted by continuous extension.

In particular the target surface Legendre coefficient, with normalization
T_lm^+=(2l+1)/2 integral_{-1}^1 f_m^+(a_i,mu)P_l(mu)dmu, is exactly

    T_lm^+=(2l+1) j_l(a_i) L_m(partial_R)h_l(R)/h_m(a_j). (T2)

The coefficient of the outward radial derivative on that target sphere
is the same expression with j_l(a_i) replaced by j_l'(a_i).

For a source center at -R e_z, still keeping both local Legendre axes
along the same global +e_z direction, the corresponding coefficients are

    T_lm^-=(-1)^(l+m) T_lm^+,                           (T3)

with the identical parity rule for the radial derivative coefficients.

There is also a finite expression suitable for interval implementation.
With A_lq=(l+q)!/[2^q q!(l-q)!],

    h_l(R)=exp(iR) sum_{q=0}^l i^(q-l-1) A_lq R^(-q-1).

Applying L_m(partial_R) gives exp(iR) times a finite Laurent polynomial
with exact Gaussian-rational coefficients. The code constructs those
coefficients using Fraction arithmetic; its subsequent floating evaluations
are diagnostics, not certified interval evaluations.

These statements remove angular quadrature from each individual transfer
entry. They do not establish boundedness of an infinite matrix in a
chosen norm, a truncation-error certificate, invertibility of the full
two-ball scattering system, or existence of a physical zero circle.
The original fixed-plane inverse problem remains unresolved by this lemma.

# Original endpoint context (not a claimed conclusion)

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.
