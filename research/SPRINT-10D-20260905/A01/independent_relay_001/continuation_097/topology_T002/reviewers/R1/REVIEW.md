# R1 independent review of submission01_shifted

Terminal verdict: AUDIT_FAILED

This is a completed independent informal review of the exact frozen object, not a service verdict. The all-scale far-field exclusion, its generalized finite-jet operator, positive energy argument, and full affine matching consequence withstand reconstruction. The reason the exact object is not accepted is a false literal geometry clause in the integrated statement: the **materials** do not meet only on the circle. Their **boundaries** do. This distinction is explicit and correct in the included author statement and in the carrying proof's computation. It should be repaired in the integrated statement, its repeated main-theorem statement, and Lemma R1's statement before a new exact object is submitted. No frozen file was modified by R1.

## Role, scope, bytes, and evidence boundary

Role: fresh NONAUTHOR R1; RH_MODE=AUDIT_RH; requested model gpt-6-astra, reasoning effort ultra, fork none; backend UNKNOWN. Runtime model identity was not independently attested. No model, verifier, nested-agent, Git, Goal, service, installation, account, public-upload, canonical-state, or Device-B call was made. No other reviewer directory, shared memory search, or author conversation was inspected. The only mathematical input read was the permitted submission packet. Writes are confined to this R1 directory and R1-tagged append-only native memory records. Native memory was not reinitialized.

Exact entry hashes checked against the supplied request:

| File | SHA256 |
|---|---|
| STATEMENT.md | 4849d86d48adb912295db45b0fd459681c8f8ef5c43ac17207fbd864a7387af2 |
| PROOF.md | 25c3e8fd1d19aa94f3cc3fdd1b60019336f714142d2f496f7a5a6a773e043f32 |
| REQUEST.json | a3283a92f0d52f5e365313eafe50162294e6c1d14ccfb084cb08cd1b10d97ae8 |
| BINDING.json | 13969fbf3d9f0baf14ff167628ebf6b2253be6f1e12beae4538b3880ab0e572e |
| C033_COMPLETE_SOURCE.md | afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c |

READ_HASHES.json records exact sizes and hashes for every bound packet entry actually read for the binding audit, including the author source/code/output files. The request's parsed statement and proof strings equal the frozen files exactly. Every embedded executable source in PROOF.md equals its corresponding source file, allowing only CRLF and terminal-whitespace representation differences. Packet status labels were not used as premises. Four author programs were rerun read-only, with raw stdout/stderr preserved here; their parsed outputs equal the frozen outputs. More importantly, the independent reconstruction below imports none of their arithmetic or recurrence code.

## First false line and required repair

STATEMENT.md line 15 says, with the two materials as grammatical subject, that they “meet only on x1=0, x2^2+x3^2=a^2”. This is false for every allowed parameter choice. The same scope error appears in PROOF.md line 107 and the repeated target at line 1340.

Indeed the independently verified radius bound is

\[
47a/160\leq\rho_\pm(\omega)\leq417a/160.
\]

Therefore

\[
B_{47a/160}(0)\subset D_+\cap D_-.
\]

In particular the origin belongs to both open materials and is not on the stated circle. This is an exact counterexample to the literal intersection clause, not a numerical concern or missing-evidence finding. The displayed circle is not contained in either open material at all: it belongs to both boundaries.

The correct assertion is

\[
\partial D_+\cap\partial D_-
=\{x_1=0,\ x_2^2+x_3^2=a^2\}.
\]

The packet's author_sources/STATEMENT.md line 24 already says “Their only boundary intersection”. Thus this is a statement-integration error with a precise local repair, not a counterexample to the far-field obstruction. I have not silently substituted that correct version for the byte-frozen target. For the intended boundary assertion and the carrying exclusion argument, no further unsupported implication was found in the reconstruction below.

## Geometry, topology, controls, and actual fields

Write t=|omega1|. The inequalities 1-t+t^2/2>=1/2, omega1^2(1-omega1^2)<=1/4, and |omega1^2 omega2 omega3|<=1/8 give the uncontrolled lower and upper bounds 63/160 and 401/160. Adding the allowed control gives exactly 47/160 and 417/160. These bounds hold without derivative estimates on eta. Positivity makes each radial graph a smooth embedded sphere: its spherical tangential derivative has tangential part rho times the input vector, and radial projection is its smooth inverse. Radial contraction contracts the material, so path and simple connectivity hold. The positive radial profile gives actual interior/exterior sides; radial escape to radius 3a proves connectivity of each own exterior and of the entire common fluid

\[
E=\{r\omega:r>\max(\rho_+,\rho_-)\}.
\]

Thus there are no hidden common-fluid components. In particular every point of the seam is approached by the unbounded common fluid, locally the exterior wedge.

The exact profile difference divided by a is 2omega1+eta(omega)-eta(R omega). It has the sign of omega1: the error is zero for |omega1|<1/4 and at most 1/5 elsewhere, less than 2|omega1|. It vanishes only on the equator. This proves the boundary-intersection formula, no shared relatively open wall, and nonnesting. At +e1 the two radii lie respectively in [2.4a,2.6a] and [0.4a,0.6a]; -e1 reverses them. Hence the stated opposite witnesses lie in one actual material and outside the other's closure. At the equator the normals are (omega-e1)/sqrt(2) and (omega+e1)/sqrt(2), which have zero dot product. Arbitrary derivatives of eta away from the collar neither affect these calculations nor any seam jet; eta is identically zero on an open collar.

The fixed plane is invariant under R because d=e3. Consequently U_+ composed with R is an actual solution on G_-, with the same incident amplitude, zero on its complete wall, and an outgoing scattered part. Exterior Dirichlet uniqueness identifies it with U_-. For completeness, uniqueness follows by applying Green's identity to a homogeneous outgoing difference: the imaginary flux at infinity equals a positive constant times the squared full far field, while the zero wall trace gives zero inner flux. Thus the full far field vanishes, the outgoing expansion vanishes outside a sphere, and interior continuation on the connected exterior gives zero everywhere.

If the full far fields agreed, the difference expansion in every spherical harmonic would vanish beyond 3a and continuation would give U_+=U_- on E. No field is evaluated in its own solid. E is invariant under R, so this is actual reflection evenness on E. Boundary regularity and limits of all differentiated identities through the common wedge make every seam jet even in X. Smooth extensions only name boundary jets; they are not physical solutions in the solids.

There is a harmless normalization precision issue in the recalled Rellich paragraph: with the target convention s=e^(ikr)f/(4pi r)+O(r^-2), the coefficient of f is 4pi*(-i)^(ell+1)*a_lm/k, whereas the quoted expression without 4pi is the coefficient of the asymptotic amplitude f/(4pi). Only vanishing is used, so this constant does not affect any implication. The affine plane load below has the correct 4pi factor.

## Complete finite boundary-order dependency

The carrying imported result is local:C033/phase070, Lemma1, arXiv id not applicable: a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to and zero on that graph, has a nonzero derivative of some finite order at every graph point. There is no uniform order hypothesis or conclusion. Only this local lemma, not C033's broader contact conclusions, carries into the present proof.

I reconstructed its signed-frequency proof. For the harmonic problem, the zero trace and the weights w=s^2-|x-y|^2 give

\[
I=4\int v(X\cdot\nabla v)w,\quad
sH'=(n+2)H+I/2,\quad
sI'=(n+2)I+8J+B,
\]

where B is the graph integral of (X dot nu)|grad v|^2 w^2. The sign is correct: the outward flux of |grad v|^2 X-2(X dot grad v)grad v is minus this integrand on the zero-trace graph, so rearranging puts +B in sI'. Cauchy--Schwarz gives I^2<=16HJ. Thus (I/H)' >=0 whenever X dot nu>=0.

For the graph x_n=f(x') tangent to zero with Hessian bounded by M, move the center to y=A r^2 e_n, A>M+1. At graph points of B_r(0), x' dot Df-f+A r^2>=0; the Hessian estimate follows by integrating t*x'^T D^2f(tx')x'. All graph points of B_(r-Ar^2)(y) lie in B_r(0). This justifies the signed range, rather than discarding a boundary term.

The pointwise positive-weight comparisons give H_y(r/4-Ar^2)<=G(r/4), H_y(r/2+Ar^2)>=G(r/2), and H_y(r-Ar^2)<=G(r). Logarithmic convexity therefore has the direction claimed in the packet. Its factor is 1+O(r). On dyadic scales the product of these factors is finite; hence G has a finite-power lower bound. A flat smooth boundary jet would instead give G(r)=O(r^(2m+n+2)) for every m, a contradiction. Finally e^(kt)u(x) is harmonic on the four-dimensional product chart and preserves flatness and zero trace. These steps establish exactly the imported lemma in its needed smooth one-sided scope.

Re U_+ is nonzero on every open fluid set: otherwise interior continuation and connectedness give zero everywhere, contradicting Re U_+((2pi n/k)d)=1+O(1/n). Applying the lemma is therefore legitimate. If every transverse Taylor coefficient function vanished identically along the circle, all its psi derivatives would vanish too, making the entire own-wall jet flat. Consequently there is a least globally nonzero transverse degree N. This argument does not assume constant pointwise order; A may vanish at individual points.

## Independent derivation of the finite-jet operator

The transformed equation was checked directly from cylindrical coordinates and W=sqrt(1+T)U:

\[
(\partial_X^2+\partial_T^2)W+
[\lambda+(1+T)^{-2}(\partial_\psi^2+1/4)]W=0,
\quad\lambda=(ka)^2.
\]

All lower transverse coefficient functions, including their psi derivatives, vanish. The leading even harmonic polynomial is A(psi)H_N(T,X), with H_N=Re(T+iX)^N. The tangent wall T=X requires cos(N*pi/4)=0, hence N=2 mod 4, N>=2. A is complex, smooth, periodic, and not identically zero.

The actual wall follows from X=w+w^2+(1/2+b)w^3-bw^5 and 1+T=(1+w+(1/2+b)w^2-bw^4)sqrt(1-w^2). Independently inverting the first series and substituting into the second gives precisely

\[
g=X+(b-1)X^2+(1-3b)X^3+
(-11/8+15b/2-2b^2)X^4+
(15/8-35b/2+15b^2)X^5+O(X^6).
\]

The own-side Taylor identities use this actual zero wall. Terms of order X^6 in g first affect total degree N+5, so the five-jet is sufficient for the necessary condition at N+4. This is a finite Taylor consequence of a smooth solution, not an assumed convergent formal solution.

The independent executable reconstruct.js uses newly written rational/polynomial arithmetic and a complex-coordinate primitive instead of invoking the packet's checker. Put z=T+iX and w=T-iX, so Delta=4*d_z*d_w. Define the even symmetric monomials

\[
S_{q,r}=(z^{N+q}w^r+z^rw^{N+q})/2.
\]

Multiplication by T sends S_(q,r) to (S_(q+1,r)+S_(q,r+1))/2. A particular inverse Laplacian sends it to

\[
S_{q+1,r+1}/[4(N+q+1)(r+1)].
\]

These identities follow by ordinary differentiation, including when the two displayed monomials coincide at the smallest N. At each new degree the entire even harmonic kernel is one coefficient times S_(j,0), so no freedom is lost.

Expanding (1+T)^(-2), I compute the degree N+j forcing as

\[
-\lambda W_{N+j-2}
-\sum_{h=0}^{j-2}(-1)^{j-2-h}(j-1-h)T^{j-2-h}D W_{N+h},
\quad D=\partial_\psi^2+1/4.
\]

The primitive gives a particular solution; a fresh full harmonic coefficient is added. All wall substitutions are independently obtained in z,w. If h0=H_(N-1)(1,1) and N=4m+2, then (1+i)^N/h0=2i. Writing delta=g/X-1, the coefficient of delta^(u+v) in S_(q,r)/h0 on the wall is

\[
\binom{N+q}{u}\binom rv
\operatorname{Re}\{2i(1+i)^{q-u}(1-i)^{r-v}\}.
\]

This uses Gaussian rational arithmetic and polynomial binomials in the indeterminate N. Only u+v<=4 is needed. The tangent traces of the fresh harmonic terms for j=1,2,3,4 are respectively -2,-4,-4,0 after division by h0. Thus B1,B2,B3 are uniquely fixed by the wall identity, while B4 remains completely free and cannot affect the first compatibility. The recorded stage bases are

\[
\begin{array}{c|l}
j& (q,r)\ \text{in the primitive and harmonic terms}\\\hline
1&(1,0)\\
2&(1,1),(2,0)\\
3&(2,1),(1,2),(3,0)\\
4&(3,1),(2,2),(1,3),\ \text{plus free }(4,0).
\end{array}
\]

All b derivatives through b'''' and A derivatives through A'''' are available to the differentiator. No substitution b''=-4b or b''=-4(b+2/5) is made while deriving the identity. The fourth A derivative appears in the degree N+4 particular term proportional to S_(2,2), whose tangent trace vanishes; it is not omitted in advance. Terms of b''' or b'''' cannot survive here: only the degree N+2 data are differentiated twice at this order, and their harmonic coefficients depend on b but not its derivatives.

The independent exact identity is

\[
\frac{\text{degree }N+4\text{ wall residual}}{h_0}
=\frac{N}{(N+1)(N+3)}\,\mathcal L_N A,
\]

where

\[
\mathcal L_N A=b(1+2b)A''-(N+1)(1+4b)b'A'
+[\lambda(1-b+2b^2)+V_N]A,
\]

\[
V_N=-\frac{(N+1)(N+3)}8+\frac b4
+\frac{(N+2)^2b^2}2-5(N+1)(N+3)b^3-2(N+1)(N+3)b^4
+\frac{N^2-1}{2}(b')^2-\frac{N+1}{2}(1+4b)b''.
\]

Every coefficient agrees with the submission. In particular the independent b'' coefficient is exactly the stated one.

## All-order denominator and degree proof

This is not an inference from thirteen physical modes. The preceding symbolic recurrence itself proves the identity for every admissible N. Here is also an independent audit of the degree certificate used in the packet.

At offsets 2 and 3 the only primitive denominator factors in N are N+1 and N+2. At offset 4 the new factors are N+1, N+2, N+3; the sole twice-integrated path from the degree N term uses N+1 followed by N+2. B1 is polynomial. The degree N+2 particular wall trace vanishes, so B2 is in fact polynomial (the packet's weaker denominator bound is safe). B3 can involve (N+1)(N+2), but it is only wall-substituted at the final order and is never inverted again. The term obtained by inverting B2 at degree N+4 has factor N+3. Therefore every denominator divides Q=(N+1)(N+2)(N+3), up to a rational constant; no square of a factor is needed.

After normalization by h0 every phase factor in the wall substitution is a fixed Gaussian rational depending only on offsets, not exponentially on N. A substitution across j-h degrees uses binomial polynomials of degree at most j-h. The coefficient at offset h has rational growth degree at most h: differentiation in psi does not increase it, multiplication by T has constant coefficients, and a primitive divides by a linear N factor. The harmonic wall solves divide only by -2,-4,-4. It follows that the final residual, multiplied by Q, is a polynomial in N of degree at most 7. The expected expression after the same multiplication has degree at most 4. Thus even eight distinct exact samples would suffice; thirteen is a valid conservative choice once this argument has been supplied.

My implementation takes a stronger direct route: it multiplies the whole recurrence by Q from the start, treats N as a symbolic polynomial variable, and requires every division by N+c to have zero exact synthetic-division remainder. Every division succeeded. The recorded maximum numerator degrees at offsets 1,2,3 are 4,5,6; the final simplified Q-cleared residual has degree 4. Its exact difference from

\[
N(N+2)\mathcal L_NA
\]

is the zero polynomial in all variables. This avoids interpolation altogether. No author arithmetic was imported. N=2 is included: the smallest index corresponds to the coincident monomials S_(1,3)=z^3w^3, and the differentiation/inversion identities still hold. All positive allowed denominators and h0 are nonzero. The unbounded family of possible leading orders and all physical angular modes remain intact.

## Strict periodic energy and all real controls

For the actual b=-2/5+tau*cos(psi)*sin(psi), set t=-b. Then 3/8<=t<=17/40, |b''|<=1/10, and |1+4b|<=7/10. I checked that 5t^3-2t^4 increases throughout this interval and that

\[
-1/8+5t^3-2t^4\ge203/2048,\quad
t^2/2\ge9/128,\quad -t/4\ge-17/160.
\]

The (b')^2 term is nonnegative. With M=(N+1)(N+3),

\[
V_N\ge347M/2048-23/640-7(N+1)/200.
\]

Writing n=N-2>=0, this is

\[
(347/2048)n^2+(347/256-7/200)n+12/5+29/51200>12/5.
\]

The signs of a0=b(1+2b) and c=1-b+2b^2 are as claimed: -3/32<=a0<=-51/800<0 and c>1. The positive periodic weight mu=(-a0)^(-(N+2)) satisfies (mu*a0)'=-(N+1)mu*a0'. Hence integration against conjugate(A), taking real parts, gives

\[
0=\int(-\mu a_0)|A'|^2+
\int\mu(\lambda c+V_N)|A|^2.
\]

Both terms are nonnegative and the second is strictly positive for any nonzero smooth A. This is valid for complex A, zeros of A, every N>=2 in the admissible residue class, and every lambda>0. It rules out equal actual fields under the hypothesis of equal complete far fields. No stability assertion about small changes in fields or uniform eta derivative bounds is used. The controls preserve the entire collar exactly and change the actual scattering geometry everywhere else as permitted.

## Optional eta=0 moment assertion

The independent script expands rho=1+x+x^2/10+2x^4/5+tau*x^2*y*z, integrates its finite powers by exact sphere moments, and then forms the centered differences. Sphere monomial averaging is justified directly by comparing Cartesian Gaussian products with polar integration; odd powers integrate to zero and even moments are the double-factorial quotient displayed in the proof. The calculation uses no author arithmetic and reproduces all seven moment polynomials and rational interval endpoints.

The symmetry swapping x2 and x3, together with their simultaneous sign reversal, places the centroid on e1 and diagonalizes covariance in e1,(e2+e3)/sqrt(2),(e2-e3)/sqrt(2). T23>0 separates the latter two eigenvalues. The independently reproduced lower bounds for V*(T11-T22-T23)-M1^2 and V*(T11-T22+T23)-M1^2 are respectively

\[
443830293823774516073/11225890438963200000000>0,
\]

\[
5963506600023045965729/141125479804108800000000>0.
\]

Thus all three centered eigenvalues are distinct. Any continuous axis-rotation group preserving a bounded body fixes its centroid; its second-moment tensor must have a repeated transverse eigenvalue. This excludes a continuous rotation axis for eta=0. Reflection transfers the conclusion to the minus body; scaling a>0 preserves the strict distinctions. No axis assertion has been inferred for arbitrary eta.

## Full fluid bookkeeping, traces, forcing, and kernels

The difference lobes are the actual radial strips in the opposite body's exterior, not domains where a field is extended through its own solid. For L+=D+ minus closure(D-), the legitimate field is U-. Under equal data its inner minus-wall trace is zero by its own boundary condition, and its outer plus-wall trace is zero by equality from E and the plus-wall trace. Both faces meet transversely at the seam. The lobes are bounded Lipschitz domains, and the restrictions are H0^1 Dirichlet Helmholtz fields. No eigenvalue simplicity or nonresonance is needed. Gluing the identical fields on E is valid on G+ union G-, the exterior of the material intersection; neither the nonsmooth union nor intersection is promoted to a legal replacement material.

For each smooth annular Omega_j=B_(3a) minus closure(D_j), the complete relation uses H1 weak solutions with zero trace on every material wall. The conormal defined by a_j(u,R_j phi) is independent of the lift, since two such lifts differ by H0^1 and the weak PDE annihilates that difference. All h in the full H0^1 Dirichlet kernel contribute their actual outer conormal as (0,N_jh); no inverse of the interior Dirichlet problem is assumed. The relation definition is adequate at every resonance.

On the whole outer sphere the outgoing Hankel values h_l(kR0) are nonzero at real positive kR0, as the real j_l,y_l Wronskian forbids simultaneous zeros. Thus the outgoing DtN multiplier is k*h_l'/h_l in every l,m. The plane-wave expansion and the Wronskian give

\[
(b_p)_{lm}=-\frac{4\pi i^{l+1}\overline{Y_{lm}(d)}}{kR_0^2h_l(kR_0)}.
\]

In particular the load is affine and nonzero; U is not given a homogeneous outgoing boundary condition. The entire spherical harmonic basis is retained.

If an element of the matching set exists, solve the exterior-sphere outgoing problem with trace g-p and add p. This gives outer conormal Lambda_out*g+b_p. Equal H^(1/2) traces glue the outer and inner fields to H1 locally across the sphere. Matching radial conormals cancel the interface distributions: the outward normal of the exterior piece at its inner sphere is minus the interior radial normal. Green's formula therefore yields a genuine weak Helmholtz solution on each actual own exterior, zero on its wall, with incident p and outgoing remainder. Exterior uniqueness identifies these with the physical fields. Conversely equal actual far fields give precisely such a common trace and realizing fields. This proves the claimed equivalence and, by the energy contradiction, emptiness.

Here H1 on the unbounded own exterior means H1_loc, as usual for a total plane-wave field; on each bounded annulus it is genuinely H1. A difference of two witnesses with zero trace and zero conormal on the sphere extends weakly by zero and vanishes by interior continuation. This explains why resonant kernels cannot hide a match; they are included first, not deleted. There is no missing condition at an interior eigenfrequency or angular cutoff.

## Reproducibility and disposition

From the generation workspace, using the existing Node executable:

```text
node results/c018_topology/T002/reviewers/R1/reconstruct.js
node results/c018_topology/T002/reviewers/R1/audit_packet.js
```

The first command independently reconstructs the actual five-jet, all-N operator, denominator divisibility, and eta=0 moments. Its saved stdout is reconstruct.stdout.json and its saved stderr is empty. The second checks every packet binding, request-string equality, embedded-code consistency, and exact reproduction of the author outputs; the raw author stdout/stderr are retained here. No arithmetic exception, nonzero identity residual, or mismatch occurred. These computations are exact rational identities, not numerical scattering evidence or a formal proof-assistant certificate.

The scoped carrying mathematics has no remaining gap found in this review. The first false clause of the **exact submitted object** is the material-intersection wording identified above. A precise repair is to say that the boundaries meet only on the circle, as the included author statement already does. Such edits produce new hashes; this report is bound only to the current frozen bytes and does not automatically accept later edits. The normalization note is noncarrying but can also be clarified. General CB/SC uniqueness, construction of an equal-data pair, novelty, external acceptance, later service verification, and archive completion are outside this review's conclusion. No service request is pending and no other reviewer finding was consulted.
