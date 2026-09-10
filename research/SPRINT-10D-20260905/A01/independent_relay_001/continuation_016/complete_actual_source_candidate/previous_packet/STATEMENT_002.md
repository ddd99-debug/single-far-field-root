# M97 complete tail, repaired original source bridges, and actual signed-source candidate

STATUS: AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION.
This is a NEW complete combined submission. The original fixed-plane-wave
problem remains unresolved. The three newly written author bridge proofs
are explicit additions after two preserved failed submissions; no prior
verdict, repaired verdict, helper reconstruction or absence of another gap
is a premise. Audit all exact statements below and all of their complete
proofs, including both full METHOD documents. The scope is not a hash-only
repair or a check confined to new summands.

SOURCE-BYTE CONTRACT: first recover all four full executable sources from
the complete SOURCE_BYTES.json with decode_sources.py, using exclusive
binary writes into a NEW verifier-owned reproduction tree. Mixed LF/CRLF
must survive. The actual 8670-byte certify_blocks.py has SHA
417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1;
the complete 125460-byte current raw M02 certificate has SHA
7dfe6350e70cb77a6b6d0450755a66b6291be9cba954c2651d1c0f53f1445472.
COMPUTATIONAL_GROUNDING supplies exact source diffs and explains how all
inherited finite mathematical premises are now bound to that current
complete executable/output, without silently conflating historical hashes.

Every tail Lemma1--2/Proposition3--6 claim is in scope, including exact
order/type and the actual QTAIL implication. Every actual-source Lemma0--6/
Theorem7 claim is in scope. The new S1--S3 bridge assertions and full proofs
are in scope. The full older m0 proof and the whole generic proof are also
included; only their needed m0/scalar results are used, and unrelated paired
blocks, changed incidence and higher-jet results are not new premises.
None of these auxiliary claims establishes the original complete target.

# Original complete target, unchanged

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


# New author bridge assertions

## Exact assertions and normalization

Use dimensionless r=k|x|, t=cos(theta), rho=sqrt(1-t^2), and
chi=rho exp(i phi). Let a<b be the first two positive zeros of j1 and
A_r=j1'(r) at a wall. The seed is U0=j1(r)chi. The selected first field is
F=u+v exp(2i phi), with incident part p=exp(irt), outgoing remainder, and
v=conjugate(u) at both walls. Put v=rho^2 E. Its complete M02 construction
gives factorial angular coefficients and smooth radial derivatives on the
whole shell; all products below consequently converge with all derivatives.
At a wall u=rho^2 E*, where star conjugates the Taylor coefficients and
equals complex conjugation for real t. Write B=v_r-(u_r)*.

The following are the new scoped assertions.

S1. For the affine incident path I(eps)=(1-eps)U0+eps p, the literal second
field derivative V has outgoing incident part zero. Its m=1 scalar imaginary
wall source is exactly

    g_r=2 Im(u v_r+v u_r)/(A_r rho),
    g_r/rho=(E* B-E B*)/(i A_r).                         (S1)

S2. The actual outgoing m=1 second derivative has coefficients
sigma_l=alpha_l^sc+i s_l, alpha_l^sc,s_l real. The two scalar wall equations
are exactly (S8) below. They have an outgoing solution smooth up to the
inner wall if and only if the actual QTAIL condition (S10) holds; the
resonant l=1 compatibility is automatic for the selected F. This is an
equivalence for the projected scalar two-wall problem, not a sufficiency
claim for all second-order Fourier components, a nonlinear wall family or
the original fixed-plane-wave endpoint.

S3. y_l(a) is nonzero for every integer l>=2, and the scalar determinant
Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a) is nonzero for every l>=2. These are two
separate facts. They justify every quotient in S2, including low degrees.

The selected quadratic QTAIL here is distinct from the fourth-order QTAIL4
on the fixed I3 incidence path. No equivalence between those conditions is
claimed, and neither one is decided by this repair.



# Full tail statements (original mathematical text)

# Complete scoped author statements

# Definitions

Use the fixed physical frame (e1,e2,d), r=k|x|, t=x dot d/|x| and
rho=sqrt(1-t^2). Thus p=exp(irt) is precisely the coefficient-one prescribed
plane wave. Let a<b be the first two positive zeros of j1 and A_r=j1'(r).
The seed j1(r)rho exp(i phi) is auxiliary. No physical normalization changes.

The radial normalization, Legendre polynomials P_l(1)=1, and associated
functions R_l^(m)=rho^m P_l^(m) are as in the matching PROOF.md. Explicitly,

    j_l(r)=r^l sum_{v>=0}(-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

Set B_l=(2l-1)!!, alpha=a/b, c=alpha^2, beta=b^2/a and
C_a=(b/a)/[2(1-c)]. Throughout, l tending to infinity means every integer
degree, not a fitted or selected finite subsequence. O-constants depend only
on the fixed a,b (and, when indicated, a fixed radius). The proofs give
uniform remainder inequalities, not merely a formal asymptotic expansion.

Write q_l=h_l(b)/h_l(a), delta_l=q_l-conjugate(q_l),
d_l=conjugate(q_(l+2))-conjugate(q_l), and

    kappa_l=l(l-1)/[2(2l+1)],
    p_l=kappa_l delta_l/d_l,
    t_l=-(kappa_(l+2)+1)delta_(l+2)/d_l,
    G_l=(-i)^l [j_l(b)-conjugate(q_l)j_l(a)]/2,
    f_l=(G_l-G_(l+2))/d_l.                         (1)

The actual selected outgoing first field is

    F=u+v exp(2i phi),
    u=p+sum c_l h_l P_l,
    v=sum_(l>=2) e_l h_l rho^2 P_l'',
    x_l=e_l h_l(a), x_0=x_1=0.                    (2)

Here the c_l are scattering coefficients, distinct from the constant c.
At r=a,b, v=conjugate(u). Put X_l(r)=e_l h_l(r) and
E_r(t)=sum X_l(r)P_l''(t), so v=rho^2 E_r.



# Lemma 1: the actual infinite M02 solution is well defined

## statement

Equations (1)--(2) determine one bounded x, and it is factorial:
|x_l|<=C K^l/l!. It obeys, in every degree l>=2,

    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                      =f_(l-2)-f_l.       (3)

The reconstructed c_l h_l(a) are also factorial. Both walls satisfy the
full equation v=conjugate(u), including degrees zero and one and both poles.



# Lemma 2: radial asymptotics with uniform remainders

## statement

For fixed r in [a,b], uniformly as l tends to infinity,

    j_l(r)=r^l/(2l+1)!! [1-r^2/(4l)+O(l^-2)],
    h_l(r)=-i B_l/r^(l+1) [1+r^2/(4l)+O(l^-2)],
    y_l(r)=-B_l/r^(l+1) [1+r^2/(4l)+O(l^-2)].           (9)

Define Q_l=y_l(b)/y_l(a) and eta_l(r)=j_l(r)/y_l(r). For all l>=128
these are defined, Q_l>0 and Q_(l+2)/Q_l<3/4. In addition

    Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)],
    Q_(l+2)/Q_l=c[1+O(l^-2)],
    theta_l=eta_l(a)-eta_l(b)
      =b^(2l+1)/[(2l-1)!!(2l+1)!!] [1+O(l^-1)]>0       (10)

for sufficiently large l. The final positivity claim is asymptotic; it is
not needed in low degrees.



# Proposition 3: a sharp actual first-derivative tail

## statement

For every sufficiently large integer l,

    x_l=(-i)^l C_a beta^(l-2)/(2l-3)!!
              [1-(2b^2-a^2)/(4l)+O(l^-2)].             (14)

For r=a,b (also for any fixed r in [a,b]), put gamma_r=b^2/r and
C_r=b a^2/[2r^3(1-c)]. Then

    X_l(r)=(-i)^l C_r gamma_r^(l-2)/(2l-3)!!
              [1-(2b^2-r^2)/(4l)+O(l^-2)].             (15)

These are statements about the infinite solution, independent of any
diagnostic cutoff. They provide nonzero lower bounds in all sufficiently
large degrees for this first derivative only.



# Proposition 4: explicit comparison and sharp radiation remainder

## statement

For j>=128 define the real-radial comparison

    G0_j=(-i)^j [j_j(b)-Q_j j_j(a)]/2,
    f0_j=(G0_j-G0_(j+2))/(Q_(j+2)-Q_j),
    x0_l=f0_(l-2)-f0_l, l>=130; x0_l=0 for l<130.     (18)

The low-degree choice is explicit; replacing it by any finite polynomial
does not change the conclusions about order and type. This comparison is
not substituted for the outgoing field (2). Let R_l=x_l-x0_l. Then

    |R_l|<=C K^l/(l!)^3,                              (19)
    R_l= -2i kappa_(l-2) theta_(l-2) x0_(l-2)/(1-c)
                                            [1+O(l^-2)]. (20)

In particular, writing

    H_l= [2 kappa_(l-2) C_a/(1-c)]
          * beta^(l-4)b^(2l-3)
          /[(2l-7)!!(2l-5)!!(2l-3)!!],

one has H_l>0 and

    R_l=i(-i)^l H_l [1+O(l^-1)].                      (21)

For a fixed r in [a,b], compare X_l(r) with
X0_l(r)=y_l(r)x0_l/y_l(a). Its difference satisfies (19) with adjusted
constants and has the leading term (21) multiplied by (a/r)^(l+1).

Consequently the actual angular correction

    R_r(z)=sum_(l>=2) [X_l(r)-X0_l(r)] P_l''(z)         (22)

is a nonpolynomial entire function of exact order 1/3 and type

    tau_r=3 [b^4/(4r)]^(1/3).                         (23)

Here order and type use M(R)=max_(|z|=R)|R_r(z)|:
limsup log log M(R)/log R=1/3 and
limsup log M(R)/R^(1/3)=tau_r. In fact the latter limit holds on z=iR.



# Proposition 5: an exact commutator for the actual nonlinear source

## statement

At either wall define lambda_l(r)=h_l'(r)/h_l(r), and let the linear
angular map L from order two to order zero be

    (LZ)_n=-n(n-1)Z_n+2(2n+1)sum_(l>=n+2, parity)Z_l.

Then the entire function B_r(t)=v'(r,t)-conjugate(u'(r,t)) has its
ordinary Legendre coefficients given exactly by

    B_(r,n)=-n(n-1)(lambda_n-conjugate(lambda_n))X_n(r)
       +2(2n+1)sum_(l>=n+2, parity)
                        (lambda_l-conjugate(lambda_n))X_l(r)
       -i(2n+1)(-i)^n/[r^2 conjugate(h_n(r))].         (30)

The actual quadratic source is

    g_r(t)/rho = [E_r^*(t)B_r(t)-E_r(t)B_r^*(t)]/(i A_r), (31)

where V^*(z)=conjugate(V(conjugate(z))). Formula (31) is an entire
identity, including t=+/-1. No approximate radial replacement is used.

For additional comparison, the actual B coefficients have the high-degree
asymptotics

    B_(a,n)=[2 beta^2/(a n)]x_n[1+O(n^-1)],
    B_(b,n)=-(-i)^n b^(n-1)/(2n-3)!![1+O(n^-1)].      (32)



# Proposition 6: a necessary order-1/2 bound for the actual mismatch

## statement

Expand the actual real source in g_r=sum_(l>=1) g_(r,l)rho P_l'.
For l>=128 put

    dgamma_l=g_(b,l)-Q_l g_(a,l),
    Phi(z)=sum_(l>=128) dgamma_l P_l'(z).              (33)

This is an entire function of finite exponential type. If the original
actual QTAIL holds, then Phi has order at most 1/2, with

    limsup_(R->infinity) log max_(|z|=R)|Phi(z)|/sqrt(R)
                                                <=sqrt(2ab). (34)

Polynomials and the identically zero function are allowed in this bound.
Equivalently (34) is a necessary bound, not a sufficiency statement.
In particular a proved order greater than 1/2, or a violation of (34),
would exclude QTAIL for this actual selected first derivative.



# The first unproved implication and exact scope

The first open arrow in this lane is:

> Prove a lower bound on an unbounded sequence of the actual dgamma_l in
> (33), after the exact cancellations in (30)--(31), that violates (36)
> (or prove a corresponding violation of (34)).

No such lower bound has been established here. Nor has (36), with all
rapid weights, been proved. QTAIL and QTAIL4 both remain undecided.
The proved sharp remainder (21) is a remainder in a first field, not in
the nonlinear mismatch. Auxiliary entire functions with nonzero sharp
remainders can nevertheless have Im(E^*B)=0; METHOD.md records the concrete
counterexample and the next necessary cancellation analysis.

Even an eventual exclusion of QTAIL would only exclude the chosen affine
two-sphere jet (and its previously derived reappearance on I2). It would
not establish uniqueness for arbitrary smooth obstacles, exclude all paths,
decide QTAIL4 on I3, or solve the original endpoint. No verified blueprint
is asserted. Reproducibility and raw evidence are in RESUME.md and evidence/.


# Full actual-source statements (original mathematical text)

## Definitions and precise dependency boundary

Use r=k|x|, t=x dot d/|x|, rho=sqrt(1-t^2) in the fixed physical frame.
Then the coefficient-one plane wave is p=exp(irt). Let a<b be the first
two positive zeros of j_1, A_r=j_1'(r), alpha=a/b, c=alpha^2, beta=b^2/a,
and gamma_r=b^2/r. Thus A_a<0<A_b. These are auxiliary spheres for the
selected first variation, not a physical counterexample pair.

Use P_l(1)=1, B_l=(2l-1)!!, and the radial functions defined by

    j_l(r)=r^l sum_(v>=0) (-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

The actual selected M02 field is

    u=p+sum c_l h_l P_l,
    v=(1-t^2)E_r(t), E_r(t)=sum_(l>=2) X_l(r) P_l''(t),
    X_l(r)=e_l h_l(r), x_l=X_l(a), x_0=x_1=0.                 (1)

It obeys v=u* at both walls; star conjugates Taylor coefficients. Define

    B_r(t)=v_r-u_r*,
    g_r/rho=(E_r* B_r-E_r B_r*)/(i A_r),
    g_r/rho=sum_(l>=1) g_(r,l) P_l'.                         (2)

The symbol B_r(t) is a function; the previously defined B_l is a double
factorial. For r=a,b set

    i^l X_l(r)=U_l(r)+i V_l(r),
    i^l [P_l]B_r=D_l(r)+i T_l(r).                            (3)

All four quantities in (3) are real. They are rotated coefficient
components, not the physical total field U_D. For l>=128 let

    Q_l=y_l(b)/y_l(a), dgamma_l=g_(b,l)-Q_l g_(a,l).           (4)

All O-estimates below are inequalities with constants depending only on
a,b. A uniform O(m^-2+n^-1), for example, means a single constant bounds
the remainder for every sufficiently large m and n in the stated range.



# Lemma 0: reconstruction of the actual infinite input

## statement

The forced M02 inverse defines a unique bounded x with factorial decay.
It and the reconstructed c_l satisfy (1) at both walls in every degree.
With C_r=b a^2/[2r^3(1-c)], one has, at r=a,b,

    U_l(r)=C_r gamma_r^(l-2)/(2l-3)!!
              [1-(2b^2-r^2)/(4l)+O(l^-2)].                  (5)

For theta_j=j_j(a)/y_j(a)-j_j(b)/y_j(b), kappa_j=j(j-1)/[2(2j+1)],

    V_(j+2)(r)=(a/r)^2 2 kappa_j theta_j U_j(r)/(1-c)
                                                    [1+O(j^-2)], (6)
    V_(l+2)(r)/V_l(r)=gamma_r^2 b^4/(64l^6)[1+O(l^-1)].     (7)

In particular U_l and V_l are strictly positive in every sufficiently
large degree. The V_l have factorial-cubed upper bounds. Further,

    U_l(b)=Q_l U_l(a)[1+O(l^-8)],
    V_l(b)=Q_l V_l(a)[1+O(l^-7)],
    Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)].              (8)

The exponent 8 in the first relation is merely a convenient weakening of
a bound smaller than every inverse power.



# Lemma 1: the exact signed angular kernel

## statement

For l>=1, m>=2, n>=0, define

    K(l,m,n)=(2l+1)/(2l(l+1))
                   integral_-1^1 (1-t^2)P_l' P_m'' P_n dt. (14)

Then P_m''P_n=sum_l K(l,m,n)P_l'. The kernel vanishes unless
l<=m+n-1 and m+n-l is odd. With L=l(l+1) and
G(l,j,n)=(1/2)integral_-1^1 P_l P_j P_n,

    K(l,m,n)=(2l+1)/(2L)
      sum_(j=m-1,m-3,...>=1)(2j+1)[L+j(j+1)-n(n+1)]G(l,j,n). (15)

Writing L_l=(2l-1)!!/l! for the leading coefficient of P_l, the top case is

    K(m+n-1,m,n)=m(m-1)L_m L_n/[(m+n-1)L_(m+n-1)].          (16)

In particular, if l=m+n-1,

    K(l,n+2,m-2)/K(l,m,n)
                      =(2n+1)(2n+3)/[(2m-1)(2m-3)].        (17)



# Lemma 2: the imaginary commutator without subtractive roundoff

## statement

Put sigma_l=1/(r^2|h_l|^2), zeta_l=Re(h_l'/h_l). At either wall,

    T_n=-2n(n-1)sigma_n U_n -(2n+1)j_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
             [(zeta_j-zeta_n)V_j+(sigma_j+sigma_n)U_j].    (19)

The corresponding real component is

    D_n=2n(n-1)sigma_n V_n +(2n+1)y_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
             [(zeta_j-zeta_n)U_j-(sigma_j+sigma_n)V_j].    (20)

These are actual infinite identities, with absolutely convergent sums.



# Lemma 3: different imaginary mechanisms at the two radii

## statement

The actual coefficients satisfy

    D_n(a)/U_n(a)=2 beta^2/(a n)[1+O(n^-1)],
    D_n(b)/U_n(b)=-2b(1-c)/c+O(n^-1),                     (22)
    T_n(a)/V_n(a)=beta^2 b^4/(8a n^5)[1+O(n^-1)],
    T_n(b)/V_n(b)=-(1-c)b^7/(8a^2 n^4)[1+O(n^-1)].        (23)

The following shifted forms, including the second term at b, are needed
for cancellation in Theorem 7:

    T_j(a)/V_(j+2)(a)=8j/a+O(1),
    T_j(b)/V_(j+2)(b)
           =-2(1-c)(2j+1)^2/(c b)+8j/b+O(1).              (24)



# Lemma 4: both cross terms and every lower angular shell

## statement

For odd l>=129, define, for m>=2,n>=0,

    H_r(l;m,n)=K(l,n+2,m-2) U_(n+2)(r)T_(m-2)(r)
                         -K(l,m,n)V_m(r)D_n(r),
    M_l(m,n)=H_b(l;m,n)/A_b-Q_l H_a(l;m,n)/A_a.            (26)

The exact actual mismatch is

    dgamma_l=2(-1)^((l+1)/2)
      sum_(s>=0)(-1)^s
        sum_(m+n=l+1+2s, m>=2,n>=0)(-1)^m M_l(m,n).       (27)

The entire sum is absolutely convergent before signs are taken. Thus
reindexing it does not discard any cross term, low coefficient or lower
Legendre degree. The shell s=0 is only one part of (27).



# Lemma 5: an equivalent volume integral already includes the subtraction

## statement

Extend u and E from (1) throughout a<=r<=b using their actual radial
series, and set W(r,t)=2 rho Im(uE). Define

    F=-uE+2u_r E_r+r^-2[2(1-t^2)u_t E_t
                                +2t(uE_t-u_t E)+4uE],
    2rho Im F=sum_(l>=1) S_l(r)rho P_l'(t).               (29)

Let z_l solve the scalar homogeneous radial equation
z_l''+2z_l'/r+[1-l(l+1)/r^2]z_l=0 with

    z_l(a)=Q_l/(a^2 A_a), z_l(b)=1/(b^2 A_b).             (30)

For l>=128 the solution exists uniquely and

    dgamma_l=integral_a^b r^2 z_l(r)S_l(r)dr.             (31)



# Lemma 6: the proposed sublinear scale for actual unsigned top terms

## statement

For l=m+n-1 put w_l(m)=K(l,m,n)V_m(a)U_n(a). In the regime m,n->infinity,

    w_l(m+1)/w_l(m)=b^2 n/(4m^3)[1+O(m^-1+n^-1)].        (32)

Consequently its local maximal-term scale in windows m comparable to
l^(1/3) is m~(b^2 l/4)^(1/3). This is an unsigned scale, not a complex
saddle expansion or a lower bound for (27).



# Theorem 7: the first surviving matched top-shell amplitude

## statement

Use the actual field (1), the exact kernel (14), and M_l in (26).
Let l be odd, l=m+n-1, with m,n tending to infinity and m/n tending to
zero. Then

    M_l(m,n)=Q_l K(l,m,n)V_m(a)U_n(a)
                    [Lambda/m+O(m^-2+n^-1)],             (33)
    Lambda=2[b/A_b-b^4/(a^3 A_a)]>0.                     (34)

The O-bound in (33) is uniform for all sufficiently large m,n. In
particular, on any window delta l^(1/3)<=m<=C l^(1/3), with fixed
0<delta<C<infinity, the relative error is O(l^-1/3) and M_l(m,n)>0
for every sufficiently large odd l and every integer m in that window.
This includes both conjugate cross terms and both wall radii. It does
not assert that dgamma_l has one sign or is nonzero.



## Scope and the first unsupported implication

The statements above are author derivations about the actual infinite
first field and its actual source. The exact source still contains the
alternating sum over m and every lower shell s>=1 in (27).

The first open arrow is:

> Establish a nonzero lower bound on an unbounded sequence of the exact
> odd-degree sums (27), including all lower shells, that violates the
> QTAIL weighted estimate (40) below.

The unsupported implication would be to pass from positivity of (33) to
a lower bound for (27). It is not made. For an explicit diagnostic of
this logical issue, for any x>0,

    sum_(m>=0)(-1)^m(m^3+x)x^m/(m!)^3=0.

Indeed shift the m^3 term by one. Every unsigned amplitude is positive,
and it has the same cubic maximal-term scale. This is an auxiliary
counterexample to an inference, not a substitute for the physical source.

For reference the exact scalar coefficient is
s_l=dgamma_l/[j_l(b)-Q_l j_l(a)]. If QTAIL holds, then for every N

    |dgamma_l|<=C_N l^-N a^(l+1)b^l
                               /[(2l-1)!!(2l+1)!!].      (40)

This follows directly from rapidity of s_l h_l(a), the Hankel lower
bound, and |j_l(b)-Q_l j_l(a)|<=C j_l(b). A lower bound for a single
summand is not a violation of (40). No bound of the required kind, and
no positive QTAIL weighted estimate, has been established here.

Even a future failure of QTAIL would exclude only this selected affine
auxiliary construction. It would neither prove original alternative A
nor construct a coefficient-one plane-wave pair for alternative B.
No nonzero-parameter zero-wall family, endpoint pair, or verified proof
of the original problem is claimed. Reproduction and raw evidence are
specified in RESUME.md; METHOD.md records failures and the next test.
