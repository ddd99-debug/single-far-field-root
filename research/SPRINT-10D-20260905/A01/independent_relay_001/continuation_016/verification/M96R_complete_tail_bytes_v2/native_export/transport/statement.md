# M96: complete selected-first-field radiation remainder candidate

STATUS: AUTHOR_CANDIDATE_PENDING_FRESH_VERIFICATION. This document submits the complete scoped author claims; it does not assert a verifier verdict. The original target below remains unresolved. No M95 verdict or higher-jet premise is imported.

The normative objects are the exact Definitions and the exact six author statement sections reproduced below, together with every assertion in the complete attached PROOF.md. All author proofs and METHOD.md are supplied in full, not summarized. The first open implication and scope are retained verbatim. The only exact computational premise is the actual M02 certificate and unchanged code. The matching complete m=0 proof is supplied as a complete dependency, and current Lemma 1 reconstructs its use independently.

# Original target, unchanged and complete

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
