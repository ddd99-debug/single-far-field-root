# The complete character Schur operator and an all-order row obstruction

Author max2, controlled round16. **UNVERIFIED author proof.** This is
part of the integrated first-wall/second-wall theorem being prepared in
this round. It has not been submitted. No individual canonical column
is proved convergent or divergent here.

## 1. Exact objects and the question

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), a,a2,epsilon real, r a positive integer, and

    g(theta)=epsilon cos(r theta), theta in R/(2pi Z),
    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)), lambda=e^(-2i alpha).

Thus lambda is a primitive cube root of unity. The original equation is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,

with the two entire wall germs

    (z1,w1)=(t+i a t^4,t-i a t^4),
    (z2,w2)=(e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5)).

All series below vanish at transverse degree zero. Define

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    c=A+B L,
    A=k^2 Phi_+'(x)Phi_-'(y),
    B=Phi_+'(x)Phi_-'(y)
                [1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R F=(1/4) int_y^x ds int_0^y dt F(s,t),
    S h=sum_(j>=0)(-R c)^j[h(x)-h(y)].                  (1)

The proof of the integrated theorem includes the formal uniqueness,
analytic estimate and both pure-coordinate bounds for (1). In
particular S h is the full first-wall solution, not a projected PDE
inverse. Each L in (1) acts before a wall evaluation.

For the exact second wall put

    xi2(t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2(t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)),
    beta=ups2 o xi2^(-1),
    E h=(S h)(theta,z,beta(theta,z))
       =h(theta,z)-h(theta,beta(theta,z))
                     -[R(c S h)](theta,z,beta(theta,z)). (2)

The inverse of xi2 exists because xi2'(0)=e^(i alpha). Compositions
are at fixed theta; no theta derivative is commuted past an evaluation.
These are complete analytic formulas. Their lowest expansion is

    beta=lambda z-2i eta D lambda z^4-2i g z^5+O(z^7).  (3)

Thus E is EXACTLY the operator I-Cwall-Jwall in round15, with the
first coordinate parametrizing the same second wall. No averaged
return equation or altered residual is substituted for it. A check
with the original linear parameter is included at the end of section5.

For any degree p, let Pi_c retain its powers z^p with p=c modulo3,
c=0,1,2. Write Pi_perp=Pi_1+Pi_2 and

    C0 h=h(theta,lambda z), A0=I-C0, F=A0-E,
    A_perp^(-1) z^p=(1-lambda^p)^(-1)z^p, p notin3Z.

Every positive-degree coefficient of F comes from an integral of
degree cost at least2 or a wall displacement of degree cost at least3.
Thus F raises degree by at least2. A_perp^(-1) is only applied on the
two indicated characters; its multipliers have absolute value1/sqrt3.

## 2. Exact elimination, including an arbitrary complete forcing

Define the degree-raising formal operators

    N=A_perp^(-1) Pi_perp F Pi_perp,
    Q=sum_(j>=0)N^j A_perp^(-1) Pi_perp F Pi_0,
    U=sum_(j>=0)N^j A_perp^(-1) Pi_perp,
    H=Pi_0+Q.                                           (4)

Every coefficient in (4) is a finite sum: N raises degree by at least2.
The sums are formal identities, not assertions of bounded analytic
inverses. The range of Q and U is the nonresonant character subspace.

For the complete inhomogeneous equation E h=f, put a0=Pi_0 h.
Its two nonresonant equations have the unique solution

    Pi_perp h=Q a0+U f, h=H a0+U f.                      (5)

Indeed projection of (A0-F)h=f gives

    (I-N)Pi_perp h=A_perp^(-1)Pi_perp(F a0+f),

which has the finite triangular inverse in (4). Its remaining
equation is exactly

    ScrE a0=Pi_0 f+Pi_0 F U f,
    ScrE=Pi_0 E H=-Pi_0 F H.                            (6)

Conversely (5)--(6) imply all three projections of E h=f, hence that
entire equation. This is a full Schur equivalence, not a necessary
averaged equation. In particular the term Pi_0 F U f cannot be
deleted when an inherited residual is present. No angular inverse
or actual periodic kernel is divided in this character elimination.

## 3. The leading joint Euler/angular indicial operator

Let p be a positive multiple of3 and let v(theta) be arbitrary.
The degree-(p+2) term of R(k^2+L)[v(x^p-y^p)] at y=lambda x is

    (k^2+L)v *lambda(1-lambda^p)z^(p+2)/[4(p+1)]=0.

The degree-(p+3) term of the wall part of E(v z^p) is
2i eta D p v z^(p+3). The degree-one coefficient of c is
kappa(x+y)L. Integrating its four monomials gives the trace

    kappa(lambda-lambda^2)p Lv/[8(p+1)(p+2)] z^(p+3)
      =i eta kappa zeta p Lv/[4(p+1)(p+2)] z^(p+3).

For clarity, the four denominators are 4(p+2),8(p+1),8(p+1),
4(p+2); the square integral is zero because its integrand is
antisymmetric. The fourth-degree terms of Phi do not enter c below
degree3. There is no degree-one integral term or second integral
below degree4. Therefore

    [z^(p+3)]E(vz^p)=-gamma_p T_p v,
    gamma_p=i eta kappa zeta p/[4(p+1)(p+2)],
    T_p=L+kappa^2 b(p+1)(p+2).                          (7)

At degrees p+1 and p+2 the nonresonant forcing is zero; at p+3 the
output is resonant. Consequently Q(z^p v) begins at degree p+4.
Since F raises degree by at least2, Pi_0 F Q cannot alter (7).

Let D_z=z partial_z. On positive resonant powers define the exact
normalized operator

    ScrT=-gamma(D_z)^(-1) z^(-3) ScrE,
    gamma(D_z)z^p=gamma_p z^p.                          (8)

The division z^(-3) is legitimate because ScrE on a resonant input
raises degree at least3. Its diagonal is the JOINT operator

    T(D_z,L)=L+kappa^2 b(D_z+1)(D_z+2).

Thus write

    ScrT=T(D_z,L)-Bscr,
    (Bscr a0)_d=sum_(p<d, p,d in3N)Bscr_(d,p)a0_p.      (9)

Equations (1)--(4),(6),(8) are a finite coefficient prescription for
EVERY entry in (9). They keep the complete transformed potential,
the full cosine wall, and all inherited terms of both characters.

On z^p exp(i ell theta), the diagonal multiplier is

    kappa^2[1/4+b(p+1)(p+2)-ell^2].                    (10)

It is not a scalar polynomial in p independent of the angular operator.
The angular second derivative survives in (10) at leading order.
Accordingly the scalar indicial polynomial of Belarbi--Mechab's
weight-zero operator(3.1), whose tangential terms have a vanishing
t factor, is not the indicial object here. No convergence theorem
from that paper is being applied.

## 4. The complete cone and later kernel coordinates

Now impose exactly the strict-slope assumptions of accepted fact
c3b12ad171482057: an existing n in3N, mu(n) a positive integer,
and mu'(x)>=r/3+delta for x>=n with delta>0. Let q>=n be ANY existing
admissible degree, with either sign sigma in {+1,-1}.

Every theta frequency shift comes from a factor of g in a wall map.
Counting one g factor with degree cost4 is valid in the full inverse
maps in (2): the inverse-series equation preserves this grading.
The factors involving a and a2 cost multiples of3. Integrations cost
at least2; theta differentiation changes no frequency. Composing
finite entries in (4) adds these costs. Thus an entry of ScrE with
total gap3(h+1) has at most floor(3(h+1)/4)<=h factors of g.
It follows that Bscr_(p+3h,p) shifts frequency by at most hr, h>=1.
The entry of H from degree p to degree d shifts by at most
r floor((d-p)/4), which is within r floor((d-p)/3).

The actual canonical columns and their cone uniqueness can be invoked
directly from c3b12ad171482057, after the invertible coordinate and
character transformations proved above. At d_j=q+3j, the resonant
column a_j has frequencies

    Omega_j={sigma mu(q)+t r: t integer, |t|<=j}.

For j>=1 every denominator that is actually inverted obeys

    kappa^2(mu(d_j)^2-ell^2)
        >=3kappa^2 delta j mu(d_j)
        >=3kappa^2 delta sqrt(b) j(d_j+1), ell in Omega_j. (11)

At the origin there is no inverse: T_q annihilates the leading
coefficient exp(i sigma mu(q)theta)/(2i). At a later admissible degree,
the two periodic zero modes lie outside every lower origin's cone.
Their forcing is zero before a canonical column sets their amplitudes
to zero. In the complete formal family their two coefficients are
independent parameters. Equation (5) never deletes either of them.
Since H has identity resonant part and Phi has identity linear part,
those origin coefficients retain exactly the convention of the
accepted formal product, with the displayed factor1/(2i) for a pure
plus trace.

The proof of (11) is also immediate from the accepted hypothesis:
mu(d_j)>=mu(q)+rj+3delta j while |ell|<=mu(q)+rj. The second factor
of the difference of squares is at least mu(d_j). The dependence on
j, the distance from the selected origin, is retained throughout.

## 5. An all-order obstruction to a quadratic raw Schur-row majorant

This is an obstruction for the EXACT operator (9), not for its
individual solutions. Fix any integer ell once and for all. For every
integer h>=1, as p tends to infinity through positive multiples of3,
the coefficient of exp(i ell theta) in
Bscr_(p+3h,p) exp(i ell theta) satisfies

    [same frequency] Bscr_(p+3h,p)
       =-4(-2i eta D)^(h+1)/[i eta kappa zeta(h+1)!]
                          *p^(h+2)+O_(h,ell)(p^(h+1)). (12)

All parameters, including the actual epsilon,r,a,a2,k,kappa, are
fixed in this limit. The constant may depend on h and ell. In
particular (12) is NOT a bound uniform as h grows, and no exchange
of the h and p limits is used. Its leading coefficient is nonzero
because D<0. Both full wall and PDE sources are still present.

Here is a finite-word proof that controls the whole coefficient,
including every nonresonant feedback path. Fix a total gap e. At
this gap, all expansions of (1)--(4) contain finitely many words.
Every coefficient of a transverse analytic multiplier is independent
of p. Every wall substitution uses a power of a germ z times a unit;
choosing v nonconstant factors from that unit contributes a falling
factorial polynomial of degree at most v in p. Each chosen factor
costs at least3 degrees. Its cost is at least4 if it contains g.
Higher quartic inverse coefficients have cost at least6 and still
count as only one selected factor in this binomial expansion.

Every application of R costs at least2 degrees and introduces an
O(1/p) factor for a fixed gap and fixed input frequency. To check
this without a pointwise estimate, integrate a monomial x^u y^v:
R gives two monomials with common denominator4(u+1)(v+1).
Their total degree before integration is p+O_e(1), so
(u+1)(v+1)>=u+v+1>=p-O_e(1). This argument also covers the pure
term produced by the moving lower limit. The number of monomials
at fixed gap is bounded independently of p. At an intermediate
theta frequency only O_e(1) shifts of the fixed ell can have
occurred, so every L multiplier is O_(e,ell)(1). Theta derivatives
of wall coefficients introduce factors depending on e,r,ell, not p.
This proves the stated O(1/p) loss for each R in a finite word.

For a total gap3s, a word involving at least one R therefore has
at most floor((3s-2)/3)=s-1 selected wall factors and an additional
negative power of p. It is O_(s,ell)(p^(s-2)), or smaller. A
geometric word containing a g factor has at most s-1 selected
factors, because one factor costs at least4. A word containing a
higher-cost quartic unit coefficient likewise has at most s-1
factors unless some other portion of the word carries positive
degree; the bound only improves in that case.

It remains to exclude p^s contributions from Schur feedback. A
pure geometry operator built only from quartic coefficients preserves
degree modulo3. Thus a word passing from Pi_0 into Pi_perp and back
must contain either an integral, a g-dependent coefficient, or at
least two non-multiple-of3 degree increments. The first two cases
have already lost at least one power of p. In the last case, if
the increments are e_i with sum e_i=3s, then
sum_i floor(e_i/3)<=s-1. Each A_perp^(-1) is a fixed nonzero
character multiplier and adds no power of p. Hence EVERY Q-feedback
word in Pi_0 E H is O_(s,ell)(p^(s-1)). These estimates apply after
all operator products and theta derivatives are put in their actual
order. They do not discard any word.

The only possible p^s term of [z^(p+3s)]ScrE(z^p exp(i ell theta))
therefore comes from the direct geometry h(z)-h(beta), choosing s times
the first quartic coefficient in beta/(lambda z) from (3). Since
lambda^p=1, it is

    -binom(p,s)(-2i eta D)^s exp(i ell theta).

It equals -(-2i eta D)^s p^s/s!+O_s(p^(s-1)). This argument also
shows that the leading term has no
nonzero angular shift. Multiplying by -gamma_(p+3(s-1))^(-1) as
in (8) gives the off-diagonal coefficient of ScrT

    4(-2i eta D)^s p^(s+1)/[i eta kappa zeta s!]
                                 +O_(s,ell)(p^s).

Set s=h+1. The sign change in (9) proves (12). No numerical asymptotics or
special parameter instance is used.

Consequently, for this exact raw Schur operator there are NO constants
B,A>0 for which, for every p in3N,h>=1 and all trigonometric F with
support |ell|<=mu(p),

    ||Bscr_(p+3h,p)F||_tau
                     <=B A^h(p+1)^2||F||_tau.           (13)

To prove the failure, fix any h>=1 and take F=exp(i ell theta)
with a single fixed ell, and let p grow. That input is in the printed
bandwidth for every sufficiently large p. The norm of the whole
output is at least its same-frequency coefficient times exp(tau|ell|).
The nonzero p^(h+2) term contradicts (13). This is an infinite
family of actual rows with increasing degree, not an extrapolation
from a finite number of strips. The test does not choose a new seed,
root or physical mode: one may keep ell=sigma mu(q) of ANY already
existing canonical origin fixed. It belongs to that origin's
reachable cone at every later resonant degree.

The conclusion does not say that these single-mode old states are
independently attainable by a compatible canonical column. It refutes
only the operator norm estimate (13) on the stated full cone spaces.
In particular (12) is not a lower bound for a canonical coefficient
and does not establish divergence of any seed.

For a useful residual-parameter check, set

    x_lin(z)=xi2(e^(-i alpha)z),
    y_lin(z)=ups2(e^(-i alpha)z),
    E_lin h=(S h)(theta,x_lin(z),y_lin(z)).

Then E_lin=C_(x_lin) E EXACTLY, where C_(x_lin) composes the entire
output, including any forcing, with x_lin. Both x_lin and its inverse
are analytic tangent-to-identity maps with fixed-radius composition
bounds. Their initial terms are

    x_lin=z+i eta D z^4+O(z^5),
    y_lin=lambda z-i eta D lambda z^4+O(z^5).

Repeat the same three-character elimination and normalization for
E_lin. At every gap6m, m>=1, its resulting Bscr_lin has

    [same frequency] Bscr_lin_(p+6m,p)
       =8(-1)^m D^(2m+1)p^(2m+2)/[kappa zeta(2m+1)!]
                                 +O_(m,ell)(p^(2m+1)). (12a)

The direct geometric highest term is now
binom(p,s)[(i eta D)^s-(-i eta D)^s]; it is nonzero for s=2m+1.
All the feedback bounds just proved are unchanged. Thus the raw
quadratic-row obstruction also survives the original LINEAR wall
parameter on an infinite family of gaps. Equations(12) and(12a)
are not equated: the full residual composition changes the operator
coefficients. Both leave the actual canonical kernel unchanged.

There is a further precise structural consequence. The normalized
ScrT itself cannot be represented as a finite sum

    sum_(u+v<=M) a_(u,v)(theta,z) D_z^u partial_theta^v,  (12b)

with a fixed finite M and coefficients analytic in z at zero (and
smooth in theta). To prove this, fix ell and compare a single output
Fourier coefficient at degree p+3h. In (12b) that coefficient is a
polynomial in p of degree at most M, because the z^(3h) coefficient
of each a_(u,v) is independent of p and partial_theta^v acts on the
fixed input frequency. Formula(12), for h+2>M, contradicts this.
The same conclusion holds if only powers of z^3 are used in the
coefficient functions. This rules out treating this exact Schur
operator as a finite-order analytic Fuchsian PDE without a further
operator transformation. It does not rule out such a transformation,
and supplies no information about its boundedness.

## 6. Why residual covariance still matters after Schur elimination

At every finite cutoff, each entry Bscr_(d,p) is a finite angular
differential operator. Right division by T_p gives

    P=Q_p T_p+Rem_p(P), order Rem_p(P)<=1,

because the leading coefficient of T_p in partial_theta is the
nonzero constant kappa^2. Descending substitution of Q_p times the
ENTIRE earlier equation gives a reduced triangular matrix Bscr_red.
Writing its actual quotient matrix as Z gives the exact identity

    (diag(T)-Bscr)a0=(I-Z)(diag(T)-Bscr_red)a0.          (14)

This identity follows from the finite row operations and can be
reversed. The forcing also transforms by I-Z. Neither Z nor its
inverse has been shown bounded on an analytic sequence space.
The high powers in (12) can move through (14) into correlated older
rows; (12) does not prove the same growth for Bscr_red.

There are now three distinct operations: first-wall coordinate change,
character Schur elimination, and residual row reduction. All are exact
formally. Only the first-wall coordinate change and the forward S map
currently have cutoff-independent analytic norm bounds. The raw
all-gap envelope(13) is false, whereas an appropriate fully reduced
envelope or a signed resolvent bound remains unproved.

## 7. The exact remaining signed column norm

For an existing origin(q,sigma), define on the accepted cones

    K_(j,i)=T_(q+3j)^(-1)Bscr_(q+3j,q+3i), 0<=i<j.

The inverse uses precisely (11). Let e_(q,sigma) have only its origin
coefficient exp(i sigma mu(q)theta)/(2i). At a finite cutoff the
complete plus-axis column is EXACTLY

    h^(q,sigma)=H (I-K)^(-1)e_(q,sigma).                (15)

The finite sum (I-K)^(-1 includes every inherited-degree path and
all intermediate Fourier indices. Its angular differential products
are ordered, and the two nonresonant character outputs in H remain.
There is no estimate of H on arbitrary resonant data in this proof.

With ||u||_tau=sum_ell|u_hat(ell)|exp(tau|ell|), the still-uncontrolled
bound is fixed s0,R>0, tau>=tau'>=0 and C<infinity such that

    sup_(q,sigma,N) [R^q exp(tau mu(q))]^(-1)
       sum_(d=q)^N s0^d
       ||[H(I-K)^(-1)e_(q,sigma)]_d||_(tau') <= C.       (16)

All suprema range only over EXISTING admissible q, both signs and
finite cutoffs. Equation(16) is exactly round15 equation(31), now
with an explicit unaveraged all-character Schur representation. Its
validity would control both original pure traces and the full field
by the already proved first-wall synthesis and coordinate bounds.
Conversely those full pure bounds imply(16) after fixed radius loss.

The obstruction(12)--(13) explains why the diagonal spectrum plus
analyticity of the exact coefficients cannot close(16) by an unsigned
quadratic raw-row estimate. It does not settle(16), a reduced version
of(13), or actual-field convergence/divergence. A further all-order
signed cancellation or a bound for a genuinely adapted complete state
is the remaining requirement.
