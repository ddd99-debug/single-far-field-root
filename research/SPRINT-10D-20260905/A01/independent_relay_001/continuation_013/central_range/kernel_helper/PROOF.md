# All smooth homogeneous tangents and their quadratic invariance

RH_MODE=RETHLAS_ONLY. Author-side supporting derivation, with inherited requested
gpt-6-astra / ultra and effective backend UNVERIFIED. No native verifier was
called. All older result namespaces are frozen. Only the current helper
directory and current append-only native memory are written.

## Scope and dependencies

This paper concerns the auxiliary complex-dipole base and the literal incident
interpolation specified below. It does not prove fixed-plane uniqueness or
produce a fixed-plane equal-data pair. Its two numerical/analytic operator
dependencies are explicit and owned by the root:

* **KERNEL-INVERSE:** For every integer p>=0 the operator H_p in (8) below is
  injective on bounded sequences on its two parity classes. Its denominators
  e_j are nonzero. The current root source is
  `../certify_homogeneous_family.py`; its output is
  `../HOMOGENEOUS_FAMILY.json`. The complete infinite-tail argument must
  accompany these finite records; the JSON alone is not this premise.
* **RADIAL-NONRESONANCE:**
  j_l(a)y_l(b)-j_l(b)y_l(a) is nonzero for l=2,...,7. The same root certificate
  supplies these interval assertions. The elementary argument below covers
  every l>=8.

For the stronger full quadratic solvability equivalence we also use the
quantitative part of the root operator argument, **REGULAR-RANGE**: for p=0,
H_0 has a bounded inverse on l-infinity, |e_j| has a positive geometric lower
bound, and the absolute row sum of H_0-I is bounded by
30j Hstar_(j-2), where
Hstar_l=8^(2l+1)/[(2l-1)!!(2l+1)!!], for all sufficiently large j.
These hypotheses are stated rather than independently recomputed here.
The root reports full inverse bounds <2000 for p<=125 and <2 for p>=126.
Those numerical constants are unnecessary for the kernel-exhaustion proof.

The complete current input, the complete staged radial exploration, the
complete audit mathematical report and next-input note, and the complete
staged M78 CORE_PROOF.md were read. The root's fresh finite certificate
source was read, but this helper did not rerun its certificate or any full
load computation. Thus the statements below are complete analytic
implications of identified author dependencies, not an independent final audit.

## 1. Setup and meaning of the kernel

Use k=1, d=e_z, t=theta_z, Psi=theta_x+i theta_y and M=1-t^2=|Psi|^2.
Let a in (4.493,4.494) and b in (7.725,7.726) be the first two positive
zeros of j_1; set kappa_R=j_1'(R), R=a,b. These are real nonzero numbers.
The spherical Hankel convention is h_l=j_l+i y_l. In particular

    h_1(R)=i y_1(R),  kappa_R y_1(R)=-1/R^2.             (1)

The second identity follows from j_1 y_1'-j_1' y_1=1/R^2.

Consider a complex Helmholtz field H, smooth on r>=a, outgoing at infinity,
and satisfying the two complete trace equations

    H(R,theta)=-kappa_R Psi(theta) h_R(theta),
    h_a,h_b real and C-infinity on S^2.                 (2)

Here h_R denotes a real boundary speed; h_l without subscript R denotes a
spherical Hankel function. No restriction on the azimuthal content of H or
the speeds is imposed. Both real and imaginary parts of H are included;
the kernel is a real vector space, not a complex vector space.

The conclusion proved in Sections 2-5 is

    H(r,theta)=i beta h_1(r) Psi(theta),
    h_R(theta)=beta y_1(R)/kappa_R,  beta in R.          (3)

All equalities are global in the indicated exterior. A field defined only
on the annulus without the outgoing condition is a different problem.

## 2. Smooth angular coefficients and polar divisibility

### Lemma

For a fixed integer m, let F_m be the mth rotation projection of any smooth
function F on S^2. Put q=|m| and

    T_l,m = Psi^q P_l^(q)(t)       if m>=0,
    T_l,m = conj(Psi)^q P_l^(q)(t) if m<0,   l>=q.

Ordinary polynomial derivatives are intended; no associated-Legendre phase
convention is implicit. Then F_m=sum z_l T_l,m, where z_l decreases faster
than every inverse power of l. Consequently
sum z_l P_l^(q) belongs to C-infinity[-1,1], and the displayed factorization
holds at both poles. For each fixed m, sum |z_l| and every polynomially
weighted coefficient sum are finite.

### Proof

Rotation projection is integration of F over rotations about e_z against
exp(-im alpha); it preserves smoothness and commutes with the spherical
Laplacian. Direct substitution of the Legendre ODE gives
Delta_S T_l,m=-l(l+1)T_l,m. With normalized surface measure dOmega/(4pi),

    ||T_l,m||^2=(l+q)!/[(2l+1)(l-q)!].                 (4)

The underlying one-variable norm identity is
int_(−1)^1 M^q(P_l^(q))^2 dt=2(l+q)!/[(2l+1)(l-q)!].
It follows by q integrations by parts: the boundary terms vanish because
of M^q, and
d^q[M^q P_l^(q)]/dt^q=(-1)^q(l+q)!/(l-q)! P_l.
This last polynomial identity follows by differentiating the Legendre ODE,
or by Rodrigues' formula. The same integration proves orthogonality for
different l. Completeness at fixed m follows because the polynomials
P_l^(q), l>=q, have every successive degree and span all polynomials;
polynomials are dense in the positive weighted L2 space with weight M^q.
Equivalently these are precisely the spherical harmonics in that azimuth.

For l>=max(q,1), integration by parts N times on the closed sphere gives

    |z_l| <= [l(l+1)]^(-N)
             ||Delta_S^N F_m|| / ||T_l,m||.

For fixed q, the reciprocal norm in (4) grows at most polynomially in l.
This proves rapid decrease, with constants allowed to depend on m and N.
There is no assertion of a uniform bound as |m| tends to infinity.

Every fixed polynomial derivative of P_l is bounded on [-1,1] by a fixed
power of l. One elementary proof starts with |P_l|<=1 and repeatedly uses
P_l'=sum_(j<l,l-j odd)(2j+1)P_j. Hence the derivative series
sum z_l P_l^(q+s) converges uniformly for each s>=0. Its sum is C-infinity
on the closed interval. Multiplication by Psi^q or its conjugate gives a
globally smooth spherical function and agrees with F_m in L2, hence
everywhere. This also proves the asserted factorization at the poles,
without division there. The q=0,l=0 coefficient is a harmless finite term.

### Consequence for outgoing fields

Apply the lemma to H(a). Projection of the Helmholtz equation onto each
T_l,m gives the radial spherical Bessel ODE. Its outgoing solution is a
multiple of h_l. Since j_l and y_l cannot vanish simultaneously, h_l(a)
is nonzero, and the coefficient at radius R is

    tau_l(R) z_l,  tau_l(R)=h_l(R)/h_l(a).

This follows mode by mode and does not interchange a series with a limit
at infinity. In particular write tau_l=tau_l(b). The elementary positive
Hankel-square formula gives |tau_l|<=1 for b>a. Only this bound, or any
fixed polynomial bound, is needed for the residual limit below.

## 3. Exhaustion by the pairs (-p,p+2)

Away from the poles, equation (2) is equivalent to the reality of H/Psi,
since kappa_R is real. Multiplication by Psi shifts every azimuth by one.
Complex conjugation negates an azimuth. Thus the resulting involution on
the azimuths of H is

    m -> 2-m.

Its unique fixed point is m=1. Every other orbit is exactly
{-p,p+2} for one p>=0: take the lesser member m<=0 and p=-m.
This includes (0,2), (-1,3), and every arbitrarily high azimuth.

Fix p. By Section 2 write its two traces as

    H_(-p)(R)=conj(Psi)^p A_R(t),
    H_(p+2)(R)=Psi^(p+2) C_R(t),
    A_R,C_R in C-infinity[-1,1].

Fourier uniqueness in phi applied at -1<t<1 gives exactly

    A_R=M conj(C_R).                                   (5)

Indeed the two coefficients of H/Psi are
(sin(theta))^(p-1) A_R and
(sin(theta))^(p+1) C_R. Equality to their conjugates yields (5).
Continuity extends (5) to the endpoints, including the case p=0, where
the first displayed factor before cancellation is singular. Formula (5)
is the nonsingular statement. It implies

    H_(-p)+H_(p+2)
      =Psi[conj(Psi)^(p+1) conj(C_R)+Psi^(p+1) C_R],

so this pair has the required smooth real quotient even at the poles.
The central mode has the form H_1(R)=Psi B_R(t) and satisfies
B_R real on the entire closed interval.

No smooth trace or speed can contain an additional contribution supported
only at the two poles: it vanishes on a dense open set and hence everywhere.
It is unnecessary to prove a uniform-in-p inverse estimate or to reconstruct
an arbitrary infinite collection of pairs. Each projection of the given
smooth field is treated separately and then Fourier uniqueness is used.

## 4. Exact fixed-p reduction to the root's operator

### Angular identity

For l>=p+2,

    M P_l^(p+2)=-(l-p)(l-p-1)P_l^(p)
       +2(p+1)sum_(p<=j<l,j=l mod2)(2j+1)P_j^(p).      (6)

For a direct all-degree proof, differentiate p times the identity
tP_l'=lP_l+sum_(j<l,j=l mod2)(2j+1)P_j. This gives
tP_l^(p+1)=(l-p)P_l^(p)+sum_(j<l,j=l mod2)(2j+1)P_j^(p).
Differentiate the Legendre ODE p times to obtain
M P_l^(p+2)=2(p+1)tP_l^(p+1)-[l(l+1)-p(p+1)]P_l^(p).
Substitution yields (6), including its diagonal coefficient. Terms j<p
vanish identically. The initial identity follows by the telescoping
Legendre derivative identity and the three-term multiplication recurrence.

Let B_p be the real matrix in (6). Expand the inner traces as

    A_a=sum_(l>=p) x_l P_l^(p),
    C_a=sum_(l>=p+2) y_l P_l^(p+2).

The two coefficient sequences are rapidly decreasing by Section 2. Set
y_p=y_(p+1)=0. The traces at b have coefficients tau_l x_l and tau_l y_l.
Equation (5) at a gives x=B_p conj(y); at b it gives
diag(tau)x=B_p diag(conj(tau))conj(y). Conjugating after elimination gives

    [B_p diag(tau)-diag(conj(tau))B_p]y=0.             (7)

All column sums here converge absolutely, including polynomial weights.

Put, for j>=p,

    d_j=(j-p)(j-p-1)/[2(p+1)(2j+1)],
    delta_j=tau_j-conj(tau_j),
    e_j=tau_j-conj(tau_(j-2)),  j>=p+2,
    S_j=sum_(l>=j,l=j mod2)y_l, j>=p+2.

In particular d_p=d_(p+1)=0. Rapid decrease implies S is bounded and
indeed rapidly decreasing. The operator is

    (H_p S)_j=[1+(d_j delta_j+d_(j-2)delta_(j-2))/e_j]S_j
       -d_(j-2)delta_(j-2)S_(j-2)/e_j
       -(1+d_j)delta_j S_(j+2)/e_j, j>=p+2.            (8)

At j=p+2 or p+3 the lower-index coefficient is zero, so no omitted S_p or
S_(p+1) boundary condition is being invented.

For completeness, divide row j of (7) by 2(p+1)(2j+1) and call it L_j:

    L_j=sum_(l>j,l=j mod2)(tau_l-conj(tau_j))y_l
                 -d_j delta_j y_j, j>=p.

Substituting y_j=S_j-S_(j+2), direct subtraction gives

    L_(j-2)-L_j=e_j(H_p S)_j.                          (9)

The coefficient of S_j is e_j+d_j delta_j+d_(j-2)delta_(j-2);
the other two coefficients are those in (8). Thus every solution of the
original trace system gives a bounded solution H_p S=0. KERNEL-INVERSE
implies S=0, hence y=0 and x=0. There is no loss of the two low rows.
Conversely, for rapidly decreasing y, L_j tends to zero along both
parities because tau is bounded. If only the difference equations were
known, they would force the two constant residuals to be zero and recover
rows p and p+1. In the kernel proof they were already part of (7).

Every paired azimuth therefore vanishes. This conclusion uses injectivity
on the exact bounded sequence space supplied by smoothness; it does not
extend a finite matrix computation to an unproved function class.

## 5. The entire m=1 sector

The only remaining trace is

    H(R)=Psi sum_(l>=1)c_l h_l(R)P_l'(t).

Its quotient is real if and only if, writing c_l=u_l+i v_l with real u_l,v_l,

    y_l(R)u_l+j_l(R)v_l=0,  R=a,b.                    (10)

There is no l=0 member: P_0'=0 and |m|<=l. For l=2,...,7 the stated
RADIAL-NONRESONANCE determinant makes (10) invertible, so c_l=0.
For l>=8 a zero determinant would produce a nonzero radial solution w
vanishing at a and b. Multiplying its ODE by conjugate(w), integrating,
and using its zero boundary values gives

    int_a^b [r^2|w'|^2+l(l+1)|w|^2]dr
      =int_a^b r^2|w|^2dr <= b^2 int_a^b |w|^2dr.

But l(l+1)>=72>b^2, since b<7.726. This is impossible. This proves
nonresonance for every remaining central degree, not just finitely many.

At l=1 both j_1(R) vanish and y_1(R) is nonzero by (1). Equations (10)
reduce to u_1=0, with v_1=beta an arbitrary real number. Thus
H=i beta h_1 Psi. Substitution in (2) gives the constant speed in (3)
off the poles, and continuity fixes its value at the poles as well.
This proves the claimed complete classification.

An instructive failed counterexample is H=j_1(r)Psi: it is nonzero and
has zero trace on both spheres, but it is not outgoing. It cannot be added
as a homogeneous scattered derivative for the fixed incident path.
The l=1,m=-1 and l=1,m=0 radial resonances are not additional freedoms:
their azimuths belong respectively to (-1,3) and (0,2), already killed by
the full paired trace equations. Resonance of a radial ODE alone does not
remove the real shape constraint.

## 6. The radial freedom has an exact auxiliary integration

### Lemma

For real eta sufficiently near zero put

    c(eta)=-eta/(eta+i),
    U_eta=[j_1(r)+c(eta)h_1(r)]Psi
         =i/(eta+i)[j_1(r)-eta y_1(r)]Psi.              (11)

Let R_a(eta),R_b(eta) be the real roots near a,b of
j_1(R)-eta y_1(R)=0. These are smooth (in fact analytic) real roots since
kappa_R is nonzero. They remain positive, distinct and ordered for small
eta. The two balls of these radii have exactly the common scattered field
c(eta)h_1 Psi for the same fixed incident U_0=j_1 Psi.

### Proof and second derivative check

The algebraic identity in (11) is exact. The total field vanishes on both
complete spheres, solves Helmholtz in both exteriors, and has the indicated
outgoing scattered part. Thus it is the physical sound-soft total field
for each ball for this incident U_0. Exterior uniqueness can also be seen
directly by spherical expansion and the nonvanishing of h_l on real radii.

Differentiation at eta=0 gives

    c'(0)=i, c''(0)=-2,
    R'_R(0)=y_1(R)/kappa_R,
    R''_R(0)=2y_1(R)^2/[kappa_R^2 R]
                +2y_1(R)y_1'(R)/kappa_R^2.            (12)

For the radius formula, twice differentiate j_1(R(eta))-eta y_1(R(eta))=0
and use j_1''(R)=-2kappa_R/R. Replacing eta by beta epsilon produces
precisely the homogeneous first derivative in (3), and its scattered
second derivative is -2 beta^2 h_1 Psi. This is an exact integrable kernel
direction for an auxiliary equal-data family, not merely a formal jet.

The incident field in (11) is U_0 for every eta. It is not a plane wave.
There is no claim that combining (11) with another first derivative
integrates the mixed direction, nor any endpoint continuation to the plane.

## 7. Actual interpolation and invariance of the high central load

Take the exact retained first-order solution W_p=p+V with
p=exp(i x_z), U_0=j_1 Psi, and literal incident interpolation
v_epsilon=(1-epsilon)U_0+epsilon p. Then the first total derivative is
W=W_p-U_0. At R=a,b the selected tangent has

    f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R,
    partial_r W_p=P_R+Psi^2 L_R,                       (13)

where K_R,L_R,P_R are the complete entire functions of the retained proof.
In particular P_R includes the incident derivative and its residual G_R;
none of these terms is discarded here.

If W_tilde is any other smooth common first derivative for the same literal
incident path and f_tilde its real speeds, their difference has zero
incident derivative and is outgoing. It therefore satisfies (2). Sections
2-5 imply that for one beta in R,

    W_(p,beta)=W_p+i beta h_1 Psi,
    f_(beta,R)=f_R+s_R, s_R=beta y_1(R)/kappa_R.        (14)

This is now an exhaustive statement about all smooth homogeneous tangent
freedoms at this base, not just a restricted azimuthal ansatz.

Use literal radial graphs and Eulerian derivatives

    r_R(epsilon)=R+epsilon f_(beta,R)+epsilon^2 g_(beta,R)/2,
    U_epsilon=U_0+epsilon(W_(p,beta)-U_0)+epsilon^2 Z_beta/2.

At second order the exact trace equation is

    Z_beta=F_beta-kappa_R Psi gamma_beta,
    F_beta=-2f_(beta,R) partial_r W_(p,beta),
    gamma_beta=g_(beta,R)-2f_(beta,R)-2f_(beta,R)^2/R.   (15)

The subtraction -2f is essential for this interpolation. It follows by
twice differentiating the composed trace and using j_1''=-2kappa_R/R.
For every real smooth f, the map g -> gamma in (15) is an affine bijection
on real smooth functions, including at the poles.

Put v_R=i beta h_1'(R). The full difference from beta=0 is

    F_beta-F_0=J_(0,R)+Psi^2 J_(2,R)+Psi J_(1,R),
    J_(0,R)=-2s_R P_R+(2v_R/kappa_R)M conj(K_R),
    J_(2,R)=-2s_R L_R+(2v_R/kappa_R)K_R,
    J_(1,R)=-2s_R v_R.                                (16)

Every term has been retained. The first two functions have azimuths 0,2;
the third is a constant multiple of Psi, hence degree 1 and azimuth 1.
Consequently the azimuth-1 spherical coefficients of F_beta-F_0 vanish
for every l>=2, exactly. In particular the complete high central data
d_(R,l), their two-radius differences Delta_l, and the forced outgoing
inner coefficients z_l are independent of beta for every l>=2. This is an
exact angular identity about the full quadratic load, not a truncation or
an asymptotic estimate.

## 8. The stronger full quadratic solvability equivalence

### A paired entire-load fact

Under REGULAR-RANGE, for any two entire functions E_a,E_b there is a common
smooth outgoing field Z_side=A+Psi^2 C satisfying

    A_R-M conj(C_R)=E_R, R=a,b,                       (17)

with A_R,C_R entire in t. Here is the complete regularity implication,
separate from the root's inverse certificate. Let E_(R,j) be its P_j
coefficients; entireness makes them decrease faster than every geometric
sequence. Indeed approximate by a Taylor polynomial on [-1,1] with
arbitrarily prescribed geometric rate, and use Legendre orthogonality to
bound coefficient j by a polynomial factor times the approximation error.

The inner equations are x=E_a+B_0 conj(y) and, after elimination,

    [B_0 diag(tau)-diag(conj(tau))B_0]y
      =diag(conj(tau))conj(E_a)-conj(E_b)=T.

Divide row j by 2(2j+1), put R_j=T_j/[2(2j+1)], and use the same subtraction
as (9). The tail system is H_0 S=q with q_j=(R_(j-2)-R_j)/e_j.
The boundedness of tau and geometric upper bound for 1/|e_j| preserve the
supergeometric decrease of q. The bounded inverse supplies a bounded S.
In every sufficiently high row,

    |S_j| <= |q_j|+30j Hstar_(j-2)||S||_infinity.

Since Hstar also decreases faster than every geometric sequence, S does
too. Hence y_j=S_j-S_(j+2) and x=E_a+B_0 conj(y) do as well. The original
row residuals tend to zero on both parities; (9) recovers every row,
including j=0,1. The resulting polynomial series are entire in t, and
their outgoing spherical Poisson solutions are smooth up to the inner
sphere. Thus (17) follows with its full endpoint divisibility. This proof
uses the whole tail estimate, not bounded invertibility alone as an
unsupported smoothing theorem.

Here the outgoing reconstruction can be justified directly. The positive
Hankel-square formula implies |h_l(R)/h_l(a)|<=1 for R>=a and
|h_(l-1)(R)|<=|h_l(R)|. The recurrence
h_l'=h_(l-1)-(l+1)h_l/R therefore bounds every fixed radial derivative
of h_l(R)/h_l(a) by a fixed polynomial in l on a compact radial interval;
iteration uses only the same recurrence and R>=a>0. Angular derivatives
have the same polynomial property. Rapid inner coefficients give smooth
convergence up to a. To justify outgoing behavior separately, use the
terminating formula

    r exp(-ir)h_l(r)=(-i)^(l+1)
       sum_(s=0)^l i^s (l+s)!/[s!(l-s)!(2r)^s].

For fixed r0>a the absolute sum is at most
exp(2r0)(2l-1)!! r0^(-l): relative to the s=l term, the s=l-q term is
at most (2r0)^q/q!. Since |h_l(a)|>=(2l-1)!!a^(-l-1), the normalized
outgoing series and its Sommerfeld derivative are dominated for r>=r0
by a constant times a polynomial in l times (a/r0)^l times the inner
coefficient. Dominated convergence proves the radiation condition and
the far-field expansion. Thus no unproved interchange at infinity is
hidden in the word reconstruction.

### Proposition

For every real beta, a smooth outgoing Z and real smooth g_a,g_b solve the
full second-order equation (15) for the selected beta=0 tangent if and
only if such a solution exists for the beta tangent. This concerns formal
second-order boundary jets for the fixed literal incident interpolation.

### Proof

For (16) take the entire paired load

    E_R=J_(0,R)-M conj(J_(2,R)).

The preceding fact gives a common outgoing Z_side=A+Psi^2 C with (17).
Set Eplus_R=C_R-J_(2,R). Then
A_R-J_(0,R)=M conj(Eplus_R), so

    Z_side-[J_(0,R)+Psi^2 J_(2,R)]
      =Psi[conj(Psi)conj(Eplus_R)+Psi Eplus_R].

It is a smooth real multiple of Psi, globally. It can therefore be
absorbed into a real smooth correction of gamma in (15).

For the central term note that
v_R=-beta y_1'(R)+i beta kappa_R and s_R is real. Thus

    Im J_(1,R)=-2 beta^2 y_1(R).

The common outgoing field Z_c=-2 beta^2 h_1 Psi has exactly this imaginary
coefficient at both radii. Moreover its residual coefficient is real:

    [-2 beta^2 h_1(R)]-J_(1,R)
      =-2 beta^2 y_1(R)y_1'(R)/kappa_R.

This too is absorbed by a real constant correction of gamma. In particular
the required change in the real coefficient c_1 of h_1 Psi is
-2 beta^2; it agrees with the independently integrable family (11).

Explicitly the gamma correction is

    delta_gamma_R= -[conj(Psi)conj(Eplus_R)+Psi Eplus_R]/kappa_R
                     +2 beta^2 y_1(R)y_1'(R)/kappa_R^2.

Then Delta Z=Z_side+Z_c satisfies
Delta Z=(F_beta-F_0)-kappa_R Psi delta_gamma_R at both spheres.
Adding this pair to any beta=0 solution gives a beta solution. Subtracting
it gives the converse. Finally convert gamma to g by the bijection (15).
There is no division by Psi and no failure of smoothness at either pole.

## 9. Excluded freedoms and exact limits

Tangential velocities of a boundary parametrization contribute no first
shape trace at a zero surface: the tangential derivative of the zero trace
of U_0 is zero. They are coordinate changes. For a sufficiently small
smooth perturbation of either sphere, the surface can be written as a
radial graph by transversality of the rays; changing the parametrization
changes the representation of its acceleration but is already covered by
allowing arbitrary real smooth g in (15). Tangential coordinates do not
provide additional outgoing homogeneous fields.

The difference of two derivatives for the stated incident path is outgoing
because their incident derivatives are the same p-U_0. Adding an entire
Helmholtz wave, rotating the dipole incident density, changing its amplitude,
or allowing a second incident derivative changes the problem. A nonlinear
reparametrization of epsilon also changes the literal interpolation at
second order unless its second derivative vanishes; it is not an omitted
freedom in (15). A translation of both obstacles with the incident field
held fixed must satisfy (2) and is covered by the classification; translating
the incident U_0 simultaneously is a different incident path.

The helper's analytic classification has no remaining unproved implication
once KERNEL-INVERSE and RADIAL-NONRESONANCE are supplied. The full quadratic
equivalence also requires REGULAR-RANGE, explicitly isolated above. This
helper is not the root's fresh verification of those dependencies.

For the original research lane, the first open arrow remains exactly the
actual complete high central sequence -> either rapid decrease of z_l or
a proved infinite subsequence violating that condition. The present result
makes that criterion invariant under every smooth first-order homogeneous
freedom at this auxiliary base. It does not decide the criterion. The
exact auxiliary family (11) also does not contain the prescribed plane
wave, and a formal second-order jet alone would not supply a nonlinear
continuation to epsilon=1. Neither original alternative is proved here.

## 10. Sources, computation, and reproducibility

The derivations of the Fourier pairing, coefficient estimates, angular
identity, recurrence subtraction, quadratic difference, and exact radial
family are included above. The native theorem search returned generic
spherical-harmonic definitions (including arXiv:0907.2099, Definition A.1)
and unrelated results; none is imported as a theorem. Primary DLMF pages
https://dlmf.nist.gov/14.30 and https://dlmf.nist.gov/14.17 were consulted
for normalization only. The relevant context is integer l>=|m| on S^2,
with Ferrers associated Legendre functions; our explicit derivative basis
removes the optional (-1)^m convention. Formula (4) is derived here.
No unread paper proof is an existence or regularity premise.

The root's Hankel conventions and quantitative tail argument are the
identified retained/current operator dependencies. The elementary identity
used for |tau_l|<=1 is, for integer l>=0 and real r>0,

    |h_l(r)|^2=sum_(s=0)^l
      [(2s)!(l+s)!/(2^(2s)(s!)^2(l-s)!)]r^(-2s-2).

Its terms are positive and decrease with r. It follows by multiplying the
terminating Hankel polynomial by its conjugate; it is also DLMF 10.49.18,
paper_id=NIST_DLMF_Ch10, theorem_id=10.49.18, arXiv_id=none, primary URL
https://dlmf.nist.gov/10.49.E18. The complete retained proof read for this
task states this formula in precisely this real-integer setting.

`check_algebra.py` uses only Python standard-library exact rational
arithmetic. It checks finite instances of (6), (9), (11)-(12), and (16),
including low rows and all indicated polar factors. These are regression
tests of the formulas, not substitutes for the all-degree arguments or
for the root's inverse and infinite-range proofs. Execute with the allowed
installed interpreter, -B, and a new simple output filename in this helper
directory; the script refuses to overwrite an existing result. Its raw
stdout and exact JSON are retained here. No old script is executed.
