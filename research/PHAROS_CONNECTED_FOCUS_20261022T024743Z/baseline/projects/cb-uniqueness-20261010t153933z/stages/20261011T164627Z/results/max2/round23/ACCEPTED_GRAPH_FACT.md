---
fact_id: d293f2d5cf2747e2
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [3a277d1db76a1842, d4f96bc7e23da36d, 11da2d95328e9c19, 652aba28e912217b, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Exact off-solution logarithmic transport, changed-state compensation, and same-state source invariance

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, and omega=exp(-2i alpha). Let a,a2,epsilon
be real, r>=1 an integer, theta in T=R/(2pi Z), and set

    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0, g(theta)=epsilon cos(r theta),
    mu(t)=sqrt(1/4+b(t+1)(t+2)), L=kappa^2(partial_theta^2+1/4),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Assume an existing n in {3,6,9,...} has mu(n) a positive integer, and
mu'(t)>=r/3+delta for every real t>=n, where delta>0. Put
A_n={q>=n:q in 3N and mu(q) is a positive integer}. Fix any q in A_n
and sigma in {+1,-1}; write m=mu(q) and F(theta)=exp(i sigma m theta)/(2i).
No infinitude of A_n is assumed. All series below have complex
trigonometric-polynomial coefficients and are formal in transverse degree.
Formal logs and functional series are expanded at their displayed unit
constant; all their coefficients are finite sums. Differential products
are ordered composition, including differentiation of their coefficients.

The full two-wall model in independent transverse variables z,w is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
            e^(-i alpha)(t-i a2 t^4-i g t^5))=0.

The canonical column at (q,sigma) is the solution with leading
F(z^q-w^q) and degree-d frequencies in
|ell-sigma m|<=r floor((d-q)/3), as in fact c3b12ad171482057.
All independent kernels at later origins remain separate seed inputs
in the full solution space. No logarithm of a superposition of seeds
is used. Every axis considered for the linear operators vanishes below n.

Define the exact first-wall coordinates and complete coefficients

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    A=k^2 Phi_+'(x)Phi_-'(y),
    B=Phi_+'(x)Phi_-'(y)[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    I0 C=(1/4) integral_0^x ds integral_0^y dt C(theta,s,t),
    R0 C=(1/4) integral_y^x ds integral_0^y dt C(theta,s,t),
    G H=sum_(j>=0)[-I0(A+B L)]^j H,
    S h=sum_(j>=0)[-R0(A+B L)]^j[h(theta,x)-h(theta,y)],
    M_a h(theta,y)=-[S h](theta,0,y),
    xi(theta,t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups(theta,t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).

Inverse germs are tangent to identity. Angular differentiation precedes
wall substitution in these definitions. For any positive-degree axis
log f with degree-s offset frequencies |nu|<=r floor(s/3), put

    h=F z^q exp(q f), Yplus=G h, Yminus=G M_a h,
    chi_plus=q^(-1)Log(Yplus/(F x^q)),
    chi_minus=q^(-1)Log(Yminus/(F y^q)),
    Bcal[f]=Log(xi/(e^(i alpha)t))-Log(ups/(e^(-i alpha)t))
              +chi_plus(theta,xi,ups)-chi_minus(theta,xi,ups),
    C_f=(S h)(theta,xi,ups), Y_f=Yminus(theta,xi,ups), v_f=C_f/Y_f.

Division by Y_f first extracts F e^(-i q alpha)t^q; v_f has positive
degree. The minus branch is G M_a h for general a. The two branches
satisfy the full equations of fact 3a277d1db76a1842: with

    Q_q(chi)=chi_theta^2+2i sigma(m/q)chi_theta+chi_thetatheta/q
                   -b(1+3/q+2/q^2),

they obey

    4(1+x chi_plus,x)chi_plus,y+(4x/q)chi_plus,xy
                     +kappa^2 x B Q_q(chi_plus)+x A/q^2=0,
    4(1+y chi_minus,y)chi_minus,x+(4y/q)chi_minus,xy
                     +kappa^2 y B Q_q(chi_minus)+y A/q^2=0,
    chi_plus(theta,t,t)=chi_minus(theta,t,t).

Commas in these subscripts denote partial derivatives. Both equations
use the same ordered A(x,y),B(x,y), not a transposed coefficient pair.

Here are the complete linear reduction operators. Let Jxi c be c
composed in t with xi(theta,.)^(-1)(z), and put

    beta_wall(theta,z)=ups(theta,xi(theta,.)^(-1)(z)),
    Cwall h=h(theta,beta_wall),
    Jwall h=[R0(A+B L)S h](theta,z,beta_wall), E=I-Cwall-Jwall.

Let P keep absolute degrees divisible by3 and Q=I-P keep both other
characters. Define

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(z partial_z)^(-1)z^(-3), Dcal=diag(T_p).

The Q inverse is triangular, with nonzero diagonal 1-omega^p. N acts
only on the resonant range shifted up by three degrees. Define the
fixed joint change from fact 11da2d95328e9c19 by

    C0=kappa^3(b-1)/8-20eta zeta a,
    u=-C0/6-2epsilon(6b-r^2)cos(r theta)/[kappa eta zeta(9b-r^2)],
    v=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v z^3,z+u z^4), T h=h composed with phi,
    T_P=T restricted to P,
    E'=TET^(-1), U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),
    Dcal-Braw'=N Sigma'.

The slope hypothesis implies 9b-r^2>0. Use the unique ordered
right factorization of fact d4f96bc7e23da36d,

    Dcal-Braw'=(I-Z')(Dcal-R'),

where Z',R' are strictly lower differential matrices and each R'
entry has angular order at most one. It is obtained by descending
earlier input degree p in each row d, dividing
Braw'_(d,p)+sum_(p<t<d) Z'_(d,t)R'_(t,p) on the right by T_p;
the quotient is Z'_(d,p) and the remainder is R'_(d,p).
Let Pi_shift keep resonant degrees at least n+3, and set

    Lred=(I-Z')^(-1)N Pi_shift Gamma'.

The following conclusions form one proposition about this exact model.

1. For every supplied f, not only a zero, the normalized phase is
e^(2i q alpha)=1 and the exact residual identities are

    Bcal[f]=q^(-1)Log(1+v_f),
    C_f=q Y_f Junit(q Bcal[f]) Bcal[f],
    Junit(w)=(exp(w)-1)/w, Junit(0)=1.

For a variation varphi put Zminus=G M_a(h varphi)|wall. Then

    D Bcal[f](varphi)
        =[S(h varphi)|wall-v_f Zminus]/[Y_f(1+v_f)].

Both the off-zero numerator correction and denominator are retained.
Writing r_f=Bcal[f], h'=T h, a'=P h', and

    rho_f'=T Jxi[q Y_f Junit(q r_f) r_f],

the complete forced equations are

    E'h'=rho_f', h'=H'a'+U'rho_f', Gamma'rho_f'=Sigma'a',
    (Dcal-R')a'=Lred rho_f'.

The entire residual product is transformed before reduction. For
arbitrary prescribed forcing, all coefficients below n must vanish,
and every coefficient of Gamma' forcing below n+3 is a separate
compatibility condition. For rho_f' these conditions hold identically.
A normalized final row M needs the unnormalized residual through M+3.

For any inherited axis h0' with a0'=P h0', set delta h'=h'-h0',
delta a'=a'-a0'. The complete old residual is retained in

    E' delta h'=rho_f'-E'h0',
    (Dcal-R')delta a'=Lred rho_f'-(Dcal-R')a0',
    delta h'=H'delta a'+U'(rho_f'-E'h0').

Let e have sole degree-q coefficient F, and write a'=e+w. Then

    (Dcal-R')w=R'e+Lred rho_f'.

At the canonical zero the full seed R'e remains. With
Kred'_(d,p)=T_d^(-1)R'_(d,p) for q<=p<d in q+3N, using the inverse
only on this origin's cone, the exact complete column is
h'=H'(I-Kred')^(-1)e. Later independent kernels are never inverted.

2. Define the changed resonant state and its exact lower operator by

    ell=q^(-1)Log(a'/(F z^q)), Eell=exp(q ell), Dz=z partial_z,
    Rhat c=(F z^q)^(-1)R'[F z^q c],
    Rhat_(s,t)=F^(-1)R'_(q+s,q+t)F, 0<=t<s, s,t in 3N,
    A_q=kappa^2[partial_theta^2+2i sigma m partial_theta
                                  +b Dz(Dz+2q+3)],
    J_f=(F z^q)^(-1)Lred rho_f'.

Here ell has positive degrees in3N, and degree zero is allowed for
Eell. Each angular derivative in Rhat includes its shift by i sigma m.
The exact off-solution and logarithmic equations are

    (A_q-Rhat)Eell=J_f,
    A_q ell+q kappa^2[ell_theta^2+b(Dz ell)^2]
           =q^(-1)exp(-q ell)Rhat exp(q ell)
                         +q^(-1)exp(-q ell)J_f.

Operator action is intended in Rhat exp(q ell). At the canonical
zero, for s>0 divisible by3 the actual current recurrence is

    A_(q,s) ell_s=Load_s(ell_<s),
    A_(q,s)=kappa^2[partial_theta^2+2i sigma m partial_theta
                                          +b s(2q+s+3)],
    Load_s=[q^(-1)exp(-q ell)Rhat exp(q ell)
                         -q kappa^2(ell_theta^2+b(Dz ell)^2)]_s.

It retains the full seed portion q^(-1)[exp(-q ell)Rhat 1]_s.
Every Load_s is a finite polynomial in earlier coefficients. On the
offsets |nu|<=r s/3 its diagonal is positive and obeys

    kappa^2[mu(q+s)^2-(sigma m+nu)^2]
                        >=kappa^2 delta sqrt(b) s(q+s+1).

No current degree is reset to the clean origin. In particular the
same-state linearization and this changed resonant state are distinct.
Precisely, let P0 keep excess degrees divisible by3, Q0=I-P0, and put

    f_phi=Log(1+u z^3)+i sigma(m/q)v z^3
                            +f(theta+v z^3,z+u z^4).

Then Eell=P0 exp(q f_phi), ell=q^(-1)Log(P0 exp(q f_phi)). On a
fixed formal elimination of Q0 f its resonant coefficient diagonal is
one; no analytic bound for this transformation is asserted. Off the
zero h'=H'[F z^q exp(q ell)]+U'rho_f'. At the zero its last term
vanishes, and for rdot=D Bcal[f]varphi the full derivative identities are

    (Dcal-R')P T(h varphi)=Lred T Jxi[Y_f rdot],
    T(h varphi)=H'P T(h varphi)+U'T Jxi[Y_f rdot].

The two nonresonant equations Q0 Bcal[f]=0 determine a unique formal
f=f(x) with P0 f=x for any positive resonant log x. Their coefficient
diagonals are 2i sin(s alpha) on both nonresonant characters. On this
manifold r_f=P0 r_f but rho_f' need not be resonant; in particular
J_f=(Fz^q)^(-1)Lred T Jxi[qY_f Junit(q r_f)r_f] retains all characters.

3. Fix one existing q,sigma. All following large-excess estimates
hold for each fixed gap and each fixed finite set of input offset
frequencies, with constants allowed to depend on the fixed model,
q,sigma,gap,set and angular strip, but not on s tending to infinity
through3N. They are not estimates on a growing cone or uniform in gap.
For a Fourier polynomial v put ||v||_tau=sum_nu |vhat(nu)|exp(tau|nu|).
Operator remainders refer to this norm restricted to the fixed input
set, including all output shifts at the fixed gap.

At the canonical f let L_f=D Bcal[f] and let its full logarithmic
Schur derivative be

    Lscr=P0 L_f[P0-(Q0 L_f Q0)^(-1)Q0 L_f P0].

For every fixed integer j>=1,

    Lscr_(s+3j,s)
      =e^(i s alpha)[(iD)^j-(-iD)^j]s^j/j!*I+O(s^(j-1)).

Thus at raw row s+9 the affine update coefficient from x_s to the
actual current unknown x_(s+6) is D^2 s^2/6+O(s), for large s.

Only in the scalar subfamily a=epsilon=0, alpha=2pi/3, with the
same arbitrary fixed k,kappa and any existing q of either sign, put
P3(b)=108b^3+11b^2-382b+5. The complete changed-state recurrence in
assertion2 has affine current coefficients from ell_s to ell_(s+d)

    d=6: -kappa^6 P3(b)/768+O_q(1/s),
    d=9: -9kappa^9 b^2(b-1)s/64+O_q(1).

Other earlier values are held at their actual canonical values. This
follows with the true diagonal kappa^2 b(s+d)(2q+s+d+3), and includes
all state and source transformations, not a tangent substitution for
an off-zero residual. Since an existing origin rules out b=1, the
gap-nine leading coefficient is nonzero. The bounded gap-six result
is a signed compensation in this particular changed row, not a bound
for an individual canonical coefficient. No canonical divergence or
obstruction to a bound with fixed positive radius losses is inferred.

4. For the same resonant state x=P0 f define its full nonlinear
Schur residual and a fixed output phase by

    Glog(x)=Theta P0 Bcal[f(x)],
    (Theta w)_v=e^(-i(v-3)alpha)w_v, R(x)=D Glog(x).

R(x) raises positive resonant degree by at least3 for every formal x.
At the actual zero x_* put Rcal=R(x_*). For a degree-raising
differential matrix R define the coefficientwise formal function

    Psi(R)=2arsinh(R/2)/R=I-R^2/24+3R^4/640-... .

This uses the Taylor series at zero and no inverse of R. The exact
forced transformation is

    Rcal varphi=y  iff  Acal varphi=Psi(Rcal)y,
    Acal=Psi(Rcal)Rcal.

The entire source is transformed. For every fixed j>=2 and fixed
finite offset set as in assertion3,
Acal_(s+3j,s)=O(s^(j-1)); its gap-three leading coefficient stays
2iDs. Its scalar leading-symbol series is 2iDt, obtained from
2arsinh((2sinh(iDt))/2). This is only a fixed-gap highest-power gain.

The nonlinear preprocessing Glog_tilde(x)=Psi(R(x))Glog(x) has
exactly the same formal zeros. Away from a zero its full derivative is

    D Glog_tilde(x)[varphi]
      =Psi(R(x))R(x)varphi+D Psi[R(x)](D R(x)[varphi])Glog(x),
    D Psi[R](H)=sum_(j>=1) a_j sum_(l=0)^(j-1) R^l H R^(j-1-l),

where Psi(t)=sum a_j t^j. The extra term cannot be discarded off zero.

Here is the precise same-state invariance, including bottom rows and
nonlinear inherited sources. Let J drop the first three output degrees
on the compatible resonant range, keeping the degree-three bottom
equation separately; J^(-1) inserts a zero bottom row. For s in3N,
s>0, define

    c_(q,s)=-i kappa zeta(q+s)/[4(q+s+1)(q+s+2)],
    (Nlog z)_s=c_(q,s)^(-1)z_s, Dlog=diag(A_(q,s)).

At EVERY formal x the entry R(x)_(s+3,s) is
c_(q,s)A_(q,s), and Glog(x) has zero degree-three coefficient.
In particular Elog=Nlog J Rcal has diagonal Dlog. Let

    Elog=(I-Zlog)(Dlog-Rlog), Flog=Nlog J y,
    Mlog=Nlog J Psi(Rcal)J^(-1)Nlog^(-1),

where right division is by A_(q,s) and each strictly lower Rlog
entry has angular order at most one. For compatible y, namely y_3=0,
the transformed normalized equation has Enew=Mlog Elog and
Fnew=Mlog Flog. Its unique right remainder and source satisfy

    Rnew=Rlog, I-Znew=Mlog(I-Zlog),
    (I-Znew)^(-1)Fnew=(I-Zlog)^(-1)Flog.

These are exact at all degrees; no angular kernel is inverted. The
same conclusion holds for Flog-Elog x0 for any inherited state x0.

For the specified exact NONLINEAR averaged presentation, take any
positive resonant x0,v0 and any resonant forcing y, and define

    Eav(x0,v0)=Nlog J integral_0^1 D Glog(x0+t v0)dt,
    Fav(x0,y)=Nlog J[y-Glog(x0)].

The integral means polynomial integration at each transverse cutoff.
With [y-Glog(x0)]_3=0 retained separately, one has exactly

    Glog(x0+v0)=y  iff  Eav(x0,v0)v0=Fav(x0,y).

The diagonal of Eav is Dlog even off zero. At x=x0+v0 put
M(x)=Nlog J Psi(R(x))J^(-1)Nlog^(-1) and multiply BOTH sides of
this displayed equation by M(x). Equivalently the nonlinear equation
has transformed forcing Psi(R(x))y, which depends on the same current
x. If Eav=(I-Zav)(Dlog-Rav), the transformed factorization obeys

    Rav_new=Rav,
    (I-Zav_new)^(-1)M(x)Fav=(I-Zav)^(-1)Fav.

Thus the complete old residual Glog(x0), including the seed residual
Glog(0) when x0=0, retains the current left factor and its fully
reduced source is unchanged. This is invariance of THIS specified
averaged presentation; it is not uniqueness of every nonlinear
grouping into a matrix and an affine source. Replacing its nonlinear
equation by a tangent at the actual zero is not part of the assertion.

5. At the actual changed-state zero, the conjugated complete operator
exp(-q ell)(A_q-Rhat)exp(q ell) has degree diagonal A_q and angular
off-diagonal order at most one, and annihilates1 exactly. This accounts
for its entire effective seed column; finding and bounding that unit
is still the canonical solution problem, so it cannot delete Rhat1
in advance. All preceding statements are formal, except for the
stated fixed-gap asymptotics and the analytic hypotheses of the
accepted coordinate and supplied-data facts used as premises.

In particular no fixed s0,R_axis>0, tau>=tau'>=0, C<infinity are
proved here to satisfy the remaining full signed-column estimate

    sum_(d=q)^M s0^d ||[H'(I-Kred')^(-1)e]_d||_(tau')
                           <=C R_axis^q exp(tau mu(q))

for all existing q, both signs and every cutoff M. Such an axis bound
already pays full field reconstruction by fact652aba28e912217b; no
new bulk-log condition is imposed. This proposition constructs no
physical source or obstacle pair and proves no general N/X/CB/SC
uniqueness, no canonical convergence or divergence, and no analytic
operator norm for the formal source or state transformations.

## proof
# Independent completion of the whole off-solution proof

This supplement is part of the proof, not advice to a later author. All
five predecessors are accepted facts: 3a277d1db76a1842 supplies the exact
two-branch Goursat identity, derivative and delayed indicial calculation;
652aba28e912217b supplies the complete first-wall operator and full forced
Schur equivalence; 11da2d95328e9c19 supplies the fixed joint map and its
complete covariance; d4f96bc7e23da36d supplies ordered differential right
division, uniqueness, forcing, and the stated symbolic scalar rows;
c3b12ad171482057 supplies each existing formal cone column and separation
of its later true kernels. The manuscript below is carried in full, with
only the three integer-gap-index typos corrected. Its author-status and
reading-history remarks describe its round22 snapshot, not an additional
premise or a verdict on the present submission. No exposed advice or
unverified prior probe is used as a mathematical premise. The proofs
here strengthen the explicit justification of its nonlinear clauses.

## A. Formal domain, source, and the original branch pair

All linear constructions take place in the ring of formal transverse
series with trigonometric-polynomial coefficient functions. Products of
angular differential operators always include differentiation of these
functions. Fact3a277d1db76a1842 identifies G as the unique formal solution
for its prescribed two pure axes. The definition M_a h=-S h|_(x=0)
therefore gives G h-G M_a h=S h for every supplied h. The branches have
the same ordered A,B, and their finite-q equations follow from inserting
Yplus=F x^q exp(q chi_plus), respectively Yminus=F y^q exp(q chi_minus),
in 4Y_xy+(A+B L)Y=0. In this substitution
F^(-1)L F=kappa^2[partial_theta^2+2i sigma m partial_theta+1/4-m^2]
and 1/4-m^2=-b(q+1)(q+2); these are exactly all the terms printed
in Q_q. Thus the branch formulas in the statement include every finite-q
angular and mixed term, without needing a transposition when a is nonzero.

The leading wall quotient is exp(2i q alpha)=1 because q is divisible
by3 for each of the two stated angles. Removing that constant before
formal logarithms makes the logarithmic quotient identity unambiguous.
In differentiating it, delta h=q h varphi, delta C_f=qS(h varphi)|wall,
and delta Y_f=qZminus. Hence

    delta v_f=q[S(h varphi)|wall-v_f Zminus]/Y_f,
    delta Bcal=(1/q)delta v_f/(1+v_f).

This proves the full off-zero derivative, not only its zero-residual
specialization. Every quotient used here has a specified invertible
formal unit after its leading monomial is removed.

The forced equivalence in fact652aba28e912217b is
h=HPh+UEh and Gamma Eh=Sigma Ph. Conjugating in the exact order of
fact11da2d95328e9c19 and applying the full right factorization of
factd4f96bc7e23da36d yields the claimed equations for rho_f'. All
forcing characters remain in U' and Gamma'; N is applied only after
the low compatibility equations have been retained. This also proves
the three-degree final-cutoff delay. Applying the same linear identities
to h0' and subtracting proves the three inherited-state equations.
There is no compatibility hypothesis on h0' besides its permitted
axis domain. Finally Dcal e=0 at the existing origin, so its entire
residual is -R'e. This proves the sign and presence of R'e, including
all its rows, in the equation for w.

For later degree d=q+s on this one column, the physical frequency is
sigma m+nu. Since |nu|<=rs/3,

    mu(q+s)-|sigma m+nu|
       >=mu(q+s)-m-rs/3>=delta s,
    mu(q+s)+|sigma m+nu|>=mu(q+s)>=sqrt(b)(q+s+1).

Their product proves the lower bound in the statement and legitimate
inversion on the cone. An independent periodic kernel at that later
degree lies outside this earlier cone, by factc3b12ad171482057. Thus
the construction neither removes nor divides those other seed inputs.

## B. The off-zero delayed diagonal, proved before averaging

Let x be any positive resonant log, and solve Q0 Bcal[f]=0 with P0 f=x.
The unshifted coefficient diagonal is 2i sin(s alpha), from the
leading two wall rotations. This is nonzero on each nonresonant
character and independent of all coefficient values. Induction in
degree therefore defines f(x) uniquely, with each coefficient a
finite differential polynomial in earlier resonant coefficients and
fixed model data. Differentiating this triangular construction defines
the derivative of f(x) on any positive resonant variation.

For a resonant monomial v(theta)z^p, fact652aba28e912217b's indicial
calculation gives

    [E(vz^p)]_(p+1)=[E(vz^p)]_(p+2)=0,
    [E(vz^p)]_(p+3)=-gind_p T_p v.

These are identities for an arbitrary coefficient v, not equations
which assume T_pv=0. A direct reason for the gap-two vanishing is
that its integrated trace is proportional to
omega(1-omega^p)(k^2+L)v/[4(p+1)]; omega^p=1 on this character.
There is no gap-one wall or integral term. The quartic wall and the
linear term kappa(x+y)L in the potential give the displayed gap-three
coefficient; the cosine wall first enters the next gap.

For the leading p=q,F input this shows that the degree-one and
degree-two inhomogeneous terms of Bcal vanish. The Q0 equations
then force f1=f2=0. The coefficient f3 is resonant and has zero
unshifted wall character. The remaining degree-three term is the
indicial residual of the leading Fz^q, which vanishes because
T_qF=0. The degree-four and degree-five residuals vanish by the Q0
equations themselves. Consequently

    Bcal[f(x)]=O(z^6), v_f=exp(q Bcal[f(x)])-1=O(z^6)

for every x, with no assumption that its degree-six or higher
residuals vanish. In particular [Glog(x)]_3=0 identically.

Vary a resonant coefficient x_s by varphi_s, with s>0 divisible
by3, keeping its earlier resonant values fixed, and write p=q+s.
The full induced variation of f begins at s. Its degree-s axis
variation is qF varphi_s z^p. Since f1=f2=0, background multiplication
exp(qf) changes this leading variation first at degree p+3.
The intervening nonresonant variation coefficients are determined by
their retained Q0 equations. The displayed gap-one and gap-two
identities imply that these induced coefficients vanish at s+1,s+2.
Any extra background contribution at p+3 is itself resonant; its
unshifted trace vanishes because omega^(p+3)=1. Thus none of these
background terms changes the first delayed coefficient at s+3.

In the exact off-zero derivative, the term v_f Zminus/Y_f starts
at s+6, and (1+v_f)^(-1)-1 starts at6. Both are absent at s+3.
A positive-degree coefficient of the remaining quotient unit or
of the wall reparametrization can affect this row only by acting
on an earlier output coefficient. The outputs before s+3 are zero
after the two Q0 rows are imposed, including the unshifted resonant
row. This establishes the absence of such corrections directly
off the zero. No tangent-at-a-solution premise has entered.

It remains to track constants. Pulling the E-row back to the t wall
multiplies its leading coefficient by exp(i(p+3)alpha). Division
by F exp(-i q alpha)t^q gives the factor exp(i(s+3)alpha)
because exp(2iqalpha)=1. Since

    F^(-1)T_pF=A_(q,s),
    -exp(i(s+3)alpha)gind_p
        =-i exp(i s alpha)kappa zeta p/[4(p+1)(p+2)],

the unphased delayed coefficient is exactly the one in
fact3a277d1db76a1842. The phase Theta at output s+3 is exp(-i s alpha).
It therefore leaves c_(q,s)A_(q,s) at every formal x. At s=3
this determines the coefficient x3 through row6, while the row3
origin compatibility is already zero. This proves the claimed
diagonal including the first positive resonant index.

The same argument and triangular grading show that R(x) has no
entry of degree gap zero or negative and that its first possible
gap is3. Each of its entries is a finite angular differential
operator. It follows that Psi(R(x)) and its ordered derivative
are well-defined coefficientwise even off zero.

## C. Exact nonlinear averaged forcing and right uniqueness

At each transverse cutoff, each coefficient of Glog(x0+t v0)
is a polynomial in t: formal logarithms, exponentials, and the
nonresonant triangular inverse use only finitely many positive
degree factors. Polynomial integration gives the exact identity

    Glog(x0+v0)-Glog(x0)
                   =[integral_0^1 DGlog(x0+t v0)dt]v0.

Both x0 and v0 have only positive resonant degrees. Section B proves
that the normalized matrix on the right has diagonal Dlog for every
t, hence also after integration. Its coefficients retain their full
x0,v0 dependence. Dropping the first output row is equivalent to
the original equation only after the bottom condition
[y-Glog(x0)]_3=0 is kept. No inverse is defined on a failed bottom
condition. Since Glog(x0)_3=0, it is equivalently y3=0 here.

For compatible y the full equation at the current x=x0+v0 is

    Psi(R(x))[Glog(x0+v0)-Glog(x0)]
                           =Psi(R(x))[y-Glog(x0)].

Equivalently, Psi(R(x))Glog(x)=Psi(R(x))y. In particular y=0
gives exactly the zero equation for the nonlinear preprocessed map.
This statement does not set the transformed right side to a fixed y
when y is nonzero. After J,Nlog, its matrix and source are precisely
M(x)Eav and M(x)Fav. Replacing the inherited source factor by the
one at x0 would change the source by

    [Psi(R(x))-Psi(R(x0))][y-Glog(x0)]

before normalization. In particular its old-residual contribution is
minus [Psi(R(x))-Psi(R(x0))]Glog(x0), which must be retained.

Right division by A_(q,s) is algebraic differential division. Its
leading angular coefficient kappa^2 is a nonzero scalar, so a
finite differential operator admits a unique quotient and a
remainder of angular order at most one. Descending earlier columns
as in factd4f96bc7e23da36d gives the full lower-matrix factorization
of Eav and of each other normalized matrix used in the statement.

For completeness, uniqueness does not require invertibility of an
angular pencil. If E=U1(Dlog-R1)=U2(Dlog-R2), where U1,U2 are unit
lower differential matrices and the R entries have order at most
one, write W=U2^(-1)U1. At the first differing lower gap of
W(Dlog-R1)=Dlog-R2, all shorter-gap differences have vanished.
Its entry says an order-at-most-one remainder difference equals
W_(s,t) A_(q,t). A nonzero differential W_(s,t) has product order
ord(W_(s,t))+2, since the top coefficient of A_(q,t) is kappa^2.
This is impossible. Induction proves W=I and R1=R2.

If M is unit lower differential, M E=(M U1)(Dlog-R1), already
in such a factorization. Thus its right remainder is unchanged and
its reduced source is (M U1)^(-1)M F=U1^(-1)F. This argument
applies pointwise to the coefficient ring containing x0,v0 and their
angular derivatives. It proves the nonlinear averaged invariance
with the complete Fav, including Glog(x0), not a linearization
surrogate. Since Psi(R)-I starts six degrees above its input, it
preserves the compatible output range, and its conjugates by J,Nlog
are indeed unit lower differential matrices. The last old output
required for a normalized cutoff is still three degrees higher.

The derivative of a noncommuting power R^j has the ordered sum
sum_(l=0)^(j-1)R^l(delta R)R^(j-1-l). Applying this term by term
to Psi proves the extra derivative term in the statement. It
vanishes at a zero only because it multiplies Glog(x), not because
Psi is a constant function of the state.

## D. Fixed-gap estimate and scalar coefficient checks

The full S integration of x^A y^B has denominator
4(A+1)(B+1) and total degree gain2. At a fixed input excess s
and fixed output gap d, all A+B are at least q+s, whence
(A+1)(B+1)>=q+s+1. All angular frequencies encountered from a
fixed finite input-offset set lie in another fixed finite set:
each wall or coefficient factor contributing at this cutoff has
bounded degree and bounded Fourier support. Each angular
derivative is therefore bounded independently of s on that set.
There are only finitely many integration paths at fixed d. An
l-fold integration costs O(s^(-l)); subsequent wall displacement
has at most floor((d-2l)/3) powers of s. This justifies the
integration bound in the manuscript, including nonsymmetric a
and every cosine and angular term.

In the unintegrated part, the only degree-three displacement units
are 1+iDt^3 on xi and 1-iDt^3 on ups. A coefficient at gap3j
can have j powers of s only by taking j of these quartic-wall
displacements. A background term of positive degree, a higher
wall term, or an integration reduces that highest power. This
gives the printed principal coefficient. A full Q0 Schur path
that leaves and returns to the resonant character has positive
gaps d_i whose residues modulo3 sum to a positive multiple of3;
therefore sum floor(d_i/3)<=j-1. Its inverse character diagonals
have fixed nonzero modulus. This bounds all such terms one power
lower, retaining both characters. On fixed finite offset sets the
leading coefficient is scalar times identity. Shifted input powers
(s+c)^j have the same top coefficient as s^j. The leading-symbol
composition rule and the formal inverse identity for sinh/arsinh
therefore prove the all-fixed-gap cancellation; no uniformity in
j or in a growing frequency set is gained.

For the scalar changed-state diagnostic, factd4f96bc7e23da36d
assertion3 gives for symbolic p and K=(k/kappa)^2
c3(p)=b/4+O(1/p) and c6(p)=-P3(b)p/9216+O(1).
Its assertion2 gives R1'(p)=O(p) and the complete cubic R3'.
These right remainders are scalar and independent of the input
frequency in this epsilon=a=0 subfamily. In the dimensionless
symbolic-origin row at degree p+6 the same exact reduced system
therefore gives

    b[(p+7)(p+8)-(p+1)(p+2)]c6(p)
                          =R1'(p+3)c3(p)+R2'(p).

The bracket is 12p+54. The first term on the right is O(p),
so R2'(p)=-bP3(b)p^2/768+O(p). A gap-d row gains kappa^(d+2)
on returning to physical variables, as in that fact's proof
section12. Hence c2=-kappa^8 bP3(b)/768 and
c3=-9kappa^11 b^3(b-1)/64 in the manuscript are the full row
coefficients for arbitrary fixed k,kappa, not a new root assumption.

At fixed actual q, all coefficients of exp(+/-q ell) at a fixed
background degree are finite and independent of the large input
excess s. In the derivative of the full changed residual, R1 terms
are O(s), R2 terms O(s^2), and R3 terms O(s^3). At gap6 only the
unshifted R2 term can contribute its quadratic leading part; at
gap9 only the unshifted R3 term can contribute its cubic part.
The local radial cross term is O(s), and in this scalar subfamily
there is no angular cross term. The multiplication term from
Rhat Eell is independent of s at fixed gap. The diagonal of the
current output row is exactly kappa^2 b(s+d)(2q+s+d+3).
Moving the lower input term to the other side gives precisely
c2/(kappa^2b)+O_q(1/s) at gap6 and
c3 s/(kappa^2b)+O_q(1) at gap9, with the signs in the statement.
For s>d, two copies of the selected unknown would have degree
2s>s+d; the row is therefore affine in it. This explains why
its derivative equals its actual affine coefficient while all
other inherited values stay fixed. It is not a statement of
independence of those physical values.

The complete manuscript follows and carries the exact current-state
equations, both source maps, every kernel and cutoff condition,
the scalar compensation and the all-degree formal invariance.
No external theorem is imported by this proof. All new arguments
are coefficientwise finite algebra and the stated large-excess
estimates from explicit finite formulas; no mathematical computation
was required for this submission.


BEGIN COMPLETE NOTATION-CORRECTED SOURCE MANUSCRIPT

# Exact off-solution logarithmic residual and full source transport

Author max2, round22. AUTHOR-UNVERIFIED; no submission authorized.
This is a complete author proof attempt in the exact local model of accepted
facts 3a277d1db76a1842, 652aba28e912217b, 11da2d95328e9c19 and
d4f96bc7e23da36d. None of the new identities below is an accepted fact.

## Scope and definitions

Fix k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), real a,a2,epsilon, integer r>=1, D=a2-eta a<0,
b=-8D/(kappa^3 zeta), g(theta)=epsilon cos(r theta), theta in T=R/(2pi Z).
Put mu(t)=sqrt(1/4+b(t+1)(t+2)), L=kappa^2(partial_theta^2+1/4),
lambda_p=-kappa^2 b(p+1)(p+2), and T_p=L-lambda_p.
Assume an existing n in 3N has mu(n) a positive integer and that
mu'(t)>=r/3+delta for all real t>=n, with delta>0. Set
A_n={q>=n:q in 3N, mu(q) is a positive integer}; it need not be infinite.
Choose ANY existing q in A_n and sigma in {+1,-1}, put m=mu(q) and
F(theta)=exp(i sigma m theta)/(2i). Every construction is formal.
The variables x,y are the exact straightened first-wall coordinates.

Use the FULL coefficients A=k^2 Phi_+'(x)Phi_-'(y) and
B=Phi_+'(x)Phi_-'(y)[1-kappa(Phi_+(x)+Phi_-(y))/2]^-2,
Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4.
Let Psi_+,Psi_- be the tangent-to-identity inverses of Phi_+,Phi_-.
The full operators and wall coordinates of 3a277d1db76a1842 are
 I0 C=(1/4) integral_0^x ds integral_0^y dt C(theta,s,t),
 R0 C=(1/4) integral_y^x ds integral_0^y dt C(theta,s,t),
 G H=sum_(j>=0)[-I0(A+B L)]^j H,
 S h=sum_(j>=0)[-R0(A+B L)]^j[h(theta,x)-h(theta,y)],
 M_a h(theta,y)=-S h(theta,0,y),
 xi(theta,t)=Psi_+(exp(i alpha)(t+i a2 t^4+i g(theta)t^5)),
 ups(theta,t)=Psi_-(exp(-i alpha)(t-i a2 t^4-i g(theta)t^5)).
Thus G is the double-integral Goursat solution operator and S is its
full one-axis/zero-first-wall solution. Every sum is coefficientwise finite.
The minus branch is G M_a h, not a transposition of the plus branch.
All angular derivatives act before wall substitution.

Let f(theta,z) have positive degree and coefficient support
|nu|<=r floor(s/3) at excess degree s in its offset Fourier variable nu.
Set h=F z^q exp(qf), Yplus=G h, Yminus=G M_a h, and
chi_plus=q^-1 Log(Yplus/(F x^q)),
chi_minus=q^-1 Log(Yminus/(F y^q)).
Write
 Bcal[f]=Log(xi/(exp(i alpha)t))-Log(ups/(exp(-i alpha)t))
            +chi_plus(theta,xi,ups)-chi_minus(theta,xi,ups).
Let C_f(t)=(S h)(theta,xi,ups), Y_f(t)=Yminus(theta,xi,ups),
and v_f=C_f/Y_f. Extract the leading factor
F exp(-i q alpha)t^q before taking a quotient by Y_f.
Thus v_f has positive transverse degree.

## 1. Direct off-solution identity

The full Goursat uniqueness from the accepted facts gives
Yplus-Yminus=S h for EVERY supplied h, not only at a canonical zero.
Consequently
  1+v_f=Yplus|wall/Yminus|wall=exp(q Bcal[f]).
Indeed the leading constant from (xi/ups)^q is exp(2i q alpha)=1
for each permitted alpha and every q divisible by 3.
All remaining factors are formal units of constant 1, so their formal
logarithms add. There is no choice of a complex numerical log branch.

Put Aunit(v)=Log(1+v)/v, with Aunit(0)=1, and
Junit(w)=(exp(w)-1)/w, with Junit(0)=1. Then exactly
  Bcal[f]=q^-1 Aunit(v_f) v_f,
  C_f=q Y_f Junit(q Bcal[f]) Bcal[f].                    (1)
This verifies the proposed residual identity directly, for general a
and BOTH complete branches. No smallness or analyticity of f is assumed.

For a variation varphi, let Zminus=G M_a(h varphi)|wall.
Differentiation of the TWO ratios, before setting the residual to zero,
gives the exact identity
  D Bcal[f](varphi)
   ={S(h varphi)|wall-v_f Zminus}/{Y_f(1+v_f)}.          (2)
At a zero v_f=0 this reduces to the derivative in accepted3a277d1db76a1842.
Away from a zero the second term in its numerator cannot be dropped.

## 2. Full forced Schur and right reduction

Let Jxi be wall reparametrization,
 (Jxi c)(theta,z)=c(theta,xi(theta,.)^-1(z)).
Put beta_wall(theta,z)=ups(theta,xi(theta,.)^-1(z)),
Cwall h=h(theta,beta_wall), Jwall h=[R0(A+B L)S h](theta,z,beta_wall),
and E=I-Cwall-Jwall. Then Jxi C_f=E h by accepted652aba.
Let P keep absolute degrees divisible by 3, Q=I-P, and set
 U=(QEQ)^-1 Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
 gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
 N=-gind(z partial_z)^-1 z^-3, Dcal=diag(T_p).
The Q inverse is the formal triangular inverse; N is defined only
on the resonant range shifted upward by three degrees.
The fixed joint change of11da is T h=h composed with phi, where
 C0=kappa^3(b-1)/8-20eta zeta a,
 u=-C0/6-2epsilon(6b-r^2)cos(r theta)/[kappa eta zeta(9b-r^2)],
 v=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
 phi(theta,z)=(theta+v z^3,z+u z^4).
The denominator is positive by the slope hypothesis. With T_P its
restriction to P, define
 E'=TET^-1, U'=TUT^-1, H'=THT_P^-1,
 Gamma'=T_P Gamma T^-1, Sigma'=T_P Sigma T_P^-1,
 Dcal-Braw'=N Sigma'.
The unique all-gap right factorization of accepted d4 defines a strictly
lower differential Z' and strictly lower R' of angular order at most one:
  Dcal-Braw'=(I-Z')(Dcal-R'),
and Q contains both nonresonant degree characters. Set
  r_f=Bcal[f], h'=T h, a'=P h',
  rho_f'=T Jxi[q Y_f Junit(q r_f) r_f].                 (3)
Here T acts on the ENTIRE reparametrized residual product; angular
derivatives in Gamma', Z' and the other operators remain ordered.

The complete off-solution equalities are
  E' h'=rho_f',
  h'=H'a'+U'rho_f',
  Gamma'rho_f'=Sigma'a',                              (4)
and hence, writing Pi_shift for resonant degrees at least n+3,
  (Dcal-R')a'=(I-Z')^-1 N Pi_shift Gamma' rho_f'.        (5)
Every coefficient of Gamma'rho_f' below n+3 vanishes. For externally
prescribed forcing these are separate bottom compatibility conditions;
for rho_f' constructed from (3) they are identities. Sources below n
must separately vanish. A final normalized row M requires unnormalized
residual through M+3. No source or final delayed row has been removed.

Equations(3)--(5) are valid off the zero and at every finite cutoff.
They carry the actual nonlinear residual through every operation,
rather than replacing it by the on-zero differential in (2).
The factor multiplying r_f depends on the unknown f.

## 3. The complete inherited state and seed source

Let h0' be ANY already fixed inherited axis state, including all its
chosen lower coefficients, and put a0'=P h0', delta h'=h'-h0',
and delta a'=a'-a0'. Define the linear complete reduction
  Lred=(I-Z')^-1 N Pi_shift Gamma'.
Subtracting the exact E'h0' equation from (4)--(5) gives
  E' delta h'=rho_f'-E'h0',
  (Dcal-R')delta a'=Lred rho_f'-(Dcal-R')a0',            (6)
  delta h'=H'delta a'+U'(rho_f'-E'h0').                  (7)
No assumption that h0' solves the earlier or later equations is used.
In particular this retains its ENTIRE old-state residual.

Take e to have only degree-q coefficient F in the PRIMED resonant
coordinates and write a'=e+w, where w has zero degree-q coefficient.
Since T_q F=0, (Dcal-R')e=-R'e. Thus
  (Dcal-R')w=R'e+Lred rho_f'.                          (8)
At the actual canonical zero rho_f'=0, the full seed source is R'e,
with degree-d coefficient R'_(d,q)F for EVERY d>q. It does not disappear:
  (Dcal-R')w=R'e,    h'=H'(e+w).                       (9)
For every degree d>q on the fixed origin cone, T_d is invertible;
no later independent origin kernel is inverted. Therefore (9) gives
  w=(I-Kred')^-1 Kred'e,
  h'=H'(I-Kred')^-1 e.                                (10)
This is precisely the accepted complete signed column, not a new
analytic bound. In a sum of columns all independent later origins
remain separate e inputs. One does not take a logarithm of that sum.


## 4. Exact all-gap reduced logarithmic current-row equation

The following reformulation retains the WHOLE angular model. Write
a'=F z^q Eell, Eell=exp(q ell), where
 ell=q^-1 Log(a'/(F z^q)).
Because a'=P h' and q is divisible by 3, ell has only positive
excess degrees in 3N. No analyticity of Eell or ell is assumed.

For an excess series c define the strictly lower operator
 Rhat c=(F z^q)^-1 R'[F z^q c].
At row s, column t, this means
 Rhat_(s,t)=F^-1 R'_(q+s,q+t) F,   0<=t<s, s,t in 3N.       (11)
Every angular derivative in R' is conjugated by F, hence
partial_theta becomes partial_theta+i sigma m in these entries.
The degree parameters q+s,q+t are NOT replaced by q.

Let Dz=z partial_z and define the complete differential diagonal
 A_q=kappa^2[partial_theta^2+2i sigma m partial_theta
                         +b Dz(Dz+2q+3)].                       (12)
It follows exactly from
 (F z^q)^-1 Dcal[F z^q c]=A_q c
and m^2=1/4+b(q+1)(q+2). Put
 J_f=(F z^q)^-1 Lred rho_f'.
The whole off-solution equation(5) is
 (A_q-Rhat)Eell=J_f.                                             (13)
Thus
 kappa^2[ell_thetatheta+2i sigma m ell_theta
       +b Dz(Dz+2q+3)ell
       +q(ell_theta^2+b(Dz ell)^2)]
   =q^-1 Eell^-1 Rhat Eell +q^-1 Eell^-1 J_f.                         (14)
Here Rhat Eell denotes operator action on the FULL series Eell, not
multiplication by a scalar potential. Every finite-q angular term is
present. The complete mixed and geometric terms of the original
Goursat equations remain in Rhat, H', and J_f, which are defined by
the exact full S, not by a principal-symbol truncation.

For the actual zero, J_f=0, and the exact current-row recurrence is
 A_(q,s) ell_s=Load_s(ell_<s),                                (15)
 A_(q,s)=kappa^2[partial_theta^2+2i sigma m partial_theta
                                      +b s(2q+s+3)],
 Load_s=[q^-1 exp(-q ell) Rhat exp(q ell)
                 -q kappa^2(ell_theta^2+b(Dz ell)^2)]_s.
It is a polynomial in finitely many earlier coefficients: Rhat is
strictly lower, ell has no constant, and exp and inverse exp use
only finitely many factors at each degree. The exact seed portion is
 q^-1[exp(-q ell) Rhat 1]_s.                                (16)
The remainder includes
 q^-1[exp(-q ell) Rhat(exp(q ell)-1)]_s
and the two printed angular/radial quadratic terms. In particular
(16) is not deleted when the residual Bcal[f] is zero.

For s=3j>0 and offset frequency nu with |nu|<=rj, accepted cone
separation gives
 |A_(q,s)(nu)|=kappa^2[mu(q+s)^2-(sigma m+nu)^2]
             >=kappa^2 delta sqrt(b) s(q+s+1).                (17)
All operators in(11)--(17) retain the original center sigma m.
The inverse is used only in this cone. An independent origin at q+s
is outside this earlier origin's cone and is never divided.

Equation(15), with(11),(16) and H', is the remaining correlated
current-source problem. A termwise norm estimate of its separate
summands need not exploit their signed cancellations.

## 5. Relation to the original log state and to its BOTH-character Schur map

The fixed joint coordinate map gives the exact primed full-axis log
 f_phi=Log(1+u z^3)+i sigma(m/q)v z^3
                  +f(theta+v z^3,z+u z^4),                    (18)
where u,v are the fixed trigonometric coefficients of accepted11da.
Let P0 keep excess degrees divisible by 3. Then
 Eell=P0 exp(q f_phi),   ell=q^-1 Log(P0 exp(q f_phi)).             (19)
This is a formal triangular change with coefficient diagonal 1.
It is NOT claimed to be a bounded analytic change on the unknown
canonical series. In particular P0 exp(q f_phi) need not inherit
a uniform analytic nonvanishing estimate from its leading 1.

Even away from a zero, reconstruction is
 h'=H'[F z^q exp(q ell)]+U' rho_f'.                            (20)
The last term is essential. After setting the residual to zero,
 h'=H'[F z^q exp(q ell)],                                    (21)
and its formal full-axis log is q^-1 Log(h'/(F z^q)).
A bound on the resonant ell alone is not promoted here to a bound
on H' acting on arbitrary supplied resonant data.

For precision, one may first solve BOTH nonresonant equations
Q0 Bcal[f]=0 for Q0 f as formal functions of P0 f. Their constant
diagonals are 2i sin(s alpha), nonzero on both characters. On this
manifold r_f=P0 r_f, but rho_f' in(3) need not be resonant:
the unit Y_f Junit(qr_f), wall reparametrization and joint change
must all act on it BEFORE the Schur reduction.
Equations(13)--(14) still hold, with
 J_f=(F z^q)^-1 Lred T Jxi[qY_f Junit(qr_f)r_f].               (22)
This is the exact all-gap relation between the original nonlinear
logarithmic Schur residual and the reduced resonant-log residual.
Deleting Qrho_f', or identifying h' with H'Ph' off the zero,
would lose the term U'rho_f' in(20).

There is also an exact on-zero derivative version. At the canonical f,
for every positive-degree variation varphi let rdot=D Bcal[f]varphi.
Differentiating the full identities, using r_f=0 only AFTER doing so,
gives
 (Dcal-R')P T(h varphi)=Lred T Jxi[Y_f rdot],                 (23)
 T(h varphi)=H'P T(h varphi)+U'T Jxi[Y_f rdot].               (24)
The derivative of the f-dependent residual unit multiplies r_f=0;
the surviving Y_f factor still contains the full canonical state.
This explains why the accepted on-zero derivative may be used at
this stage but is insufficient as an off-solution identity.

## 6. Re-derivation of the raw current-index diagnostic

This paragraph reproves the needed part of the earlier UNVERIFIED
probe internally; it does not use that probe as a premise. Fix ONE
actual q,sigma and increase s through positive multiples of 3.
At the actual zero the accepted derivative is
 L_f varphi=S(h varphi)|wall/Y_f. With Q0=I-P0, its full Schur
operator is Lscr=P0 L_f[P0-(Q0 L_f Q0)^-1 Q0 L_f P0].
Remainders below are in the Fourier l1 norm on any fixed angular strip;
constants may depend on the fixed model, q, sigma, gap and strip, but
not on s. They are ordinary absolute-value remainders in the scalar case.
Write h=F z^q(1+positive-degree terms) and
Y_f=F exp(-i q alpha)t^q(1+positive-degree terms). For any fixed gap,
these background coefficients are finite and independent of s.

The exact wall coordinates have
 xi=exp(i alpha)t(1+iD t^3+i g t^4+O(t^6)),
 ups=exp(-i alpha)t(1-iD t^3-i g t^4+O(t^6)).                  (25)
At gap 3j, the only coefficient of order s^j from the zeroth
S term is
 exp(i s alpha)[(iD)^j-(-iD)^j]s^j/j!.
A positive-degree background unit reduces the number of possible
degree-three wall displacements by at least one.

For completeness, each full S integration acts on a monomial by
 R0(x^A y^B)=[x^(A+1)y^(B+1)-y^(A+B+2)]
                                      /[4(A+1)(B+1)].
Every relevant monomial has A+B>=q+s, so its denominator has size
at least 4(q+s+1). Each integration also costs at least two excess
degrees. At a fixed gap d the number of terms and angular frequencies
is bounded independently of s. The l-fold integrated contribution
is therefore O(s^(floor((d-2l)/3)-l)), l>=1. All potential,
nonsymmetric first-wall, and angular terms are inside this estimate.

Eliminating both nonresonant characters adds finite ordered paths
with positive gaps d_i summing to 3j and at least one gap not
divisible by 3. The sum of their remainders modulo 3 is a positive
multiple of 3, so sum floor(d_i/3)<=j-1. Their entire contribution
is O(s^(j-1)), including every shifted angular differentiation.
Thus the full raw logarithmic Schur derivative obeys, for each
fixed j>=1,
 Lscr_(s+3j,s)1
   =exp(i s alpha)[(iD)^j-(-iD)^j]s^j/j!+O_(q,sigma,j)(s^(j-1)).
                                                                  (26)
No uniformity in j or q is inferred. At j=1 it matches the verified
delayed diagonal. At j=3 it equals
 -i exp(i s alpha)D^3 s^3/3+O(s^2).                         (27)

The correct current unknown for raw row s+9 is f_(s+6). Its
diagonal is the accepted delayed diagonal at input s+6, asymptotic
to 2i exp(i s alpha)D s. Moving(27) to the right yields the raw
affine update coefficient
 c_raw(s)=D^2 s^2/6+O(s).                                  (28)
For s>9 the row is affine in the selected coefficient f_s, because
two occurrences have total input weight 2s>s+9. Its coefficient
depends only on finitely many low canonical coefficients. Those
values are inherited actual values, not adjustable physical inputs.
This observation is about a particular row representation, not
divergence of a canonical zero.

## 7. A signed compensation and the first surviving load after the COMPLETE operation

The following diagnostic has the precise ALREADY ACCEPTED scalar
scope of d4f96bc7e23da36d: a=0, alpha=2pi/3, epsilon=0, with arbitrary
fixed k,kappa>0 and any existing origin q of either sign. No parameter,
root or origin is introduced for this test. The general-a/general-g
identities(1)--(24) remain the full statement; the next asymptotics
are not claimed for an unspecified nonzero cosine perturbation.

In this scalar case ell and R' have no angular dependence after
removing F. Put
 P3(b)=108b^3+11b^2-382b+5,
 c2=-kappa^8 b P3(b)/768,
 c3=-9kappa^11 b^3(b-1)/64.
The accepted rows and their complete scalar coefficient calculation
give
 R'_(p+3,p)=O(p),
 R'_(p+6,p)=c2 p^2+O(p),
 R'_(p+9,p)=c3 p^3+O(p^2).                                (29)

Here is a way to check the second formula for every fixed k/kappa,
without assuming that a scalar current coefficient satisfies T_p=0.
In the dimensionless symbolic-origin calculation of d4 assertion3,
c3_axis(p)=b/4+O(1/p) and
c6_axis(p)=-P3(b)p/9216+O(1). The normalized clean-origin row is
 b(12p+54)c6_axis(p)
   =R1_dimensionless'(p+3)c3_axis(p)+R2_dimensionless'(p).
The first summand on the right is O(p), since R1'=O(p).
It follows that R2_dimensionless'(p)=-b P3(b)p^2/768+O(p).
A gap six entry gains kappa^8 under return to physical variables.
This uses the symbolic coefficient identity only to identify the
frequency-independent reduced row. The actual current diagonal below
keeps the original q and m throughout.

Let
 C(ell)=q^-1 exp(-q ell)(A_q-Rhat)exp(q ell).                   (30)
At its actual zero the exact derivative is
 DC[ell]varphi
   =A_q varphi+2q kappa^2[ell_theta varphi_theta
                              +b(Dz ell)(Dz varphi)]
    -exp(-q ell){Rhat(exp(q ell)varphi)-varphi Rhat exp(q ell)}.
                                                                  (31)
This holds with full angular dependence as well. It follows by
differentiating(30), and then using C(ell)=0. All operator products
are ordered, so derivatives of coefficients and every shift survive.

For fixed q and fixed gap, the background exp(+/-q ell) coefficients
are finite and independent of s. In the scalar subfamily, the local
cross term in(31) is O(s). At gap six the direct R2 term has leading
c2 s^2; every contribution involving R1 is O(s), and the last
multiplication term in(31) is independent of s. Consequently
 [z^(s+6)]DC[ell](z^s)=-c2 s^2+O_q(s).
At gap nine the only cubic contribution is the direct R3 term:
every background-shifted R2 term is O(s^2), every R1 term O(s),
and the local cross term O(s). Hence
 [z^(s+9)]DC[ell](z^s)=-c3 s^3+O_q(s^2).                       (32)

The current diagonal after this COMPLETE normalization is
 A_(q,s+d)(0)=kappa^2 b(s+d)(2q+s+d+3),                       (33)
not T_q, not zero, and not the raw delayed diagonal. It is asymptotic
to kappa^2 b s^2 for every fixed d and q. Thus the actual affine
coefficients in the reduced logarithmic current updates are
 c_red,6(s)=-kappa^6 P3(b)/768+O_q(1/s),
 c_red,9(s)=-9kappa^9 b^2(b-1)s/64+O_q(1).                    (34)
For sufficiently large s, affineness follows from the same transverse
weight argument as for(28): s>d implies two copies of ell_s cannot
occur in row s+d. Other lower resonant coefficients are retained in
the remainder; their actual canonical values are not independent
physical parameters.

Equations(22)--(24) identify the complete operation carrying the raw
logarithmic Schur equation to this equation, including its source.
It changes the gap-six affine coefficient from(28), of order s^2,
to the bounded coefficient in(34). This is a real signed compensation
in the specified transformed equation, not a statement that an
individual canonical coefficient became bounded. The degree-three
reindexing in N is already included: the new current row s+9 comes
from an amplitude wall residual through degree q+s+12. It must not
be confused with the old raw row s+9, whose current unknown was s+6.

The next displayed coefficient grows linearly with s, and is nonzero:
an existing integer origin rules out b=1 because then
mu(q)=q+3/2 would not be an integer. Thus the all-gap preprocessing
does not give degree-independent normalized row coefficients, even
at this fixed gap. A single derivative can be paid by one positive
radius loss; this observation is not an all-degree iteration with
fixed total loss. No new absolute-path argument is needed or being
substituted for a signed canonical bound. The actual signed remainder
in(15) could still compensate the term c_red,9(s)ell_s. No failure of
a possible signed estimate with fixed losses is asserted.

## 8. What the cancellation does and does not pay

There is a useful exact all-degree check. At the actual ell, conjugate
the complete reduced amplitude operator by its unknown unit:
 Atilde=exp(-q ell)(A_q-Rhat)exp(q ell).
It has the same degree diagonal A_q and angular off-diagonal order
at most one: conjugating A_q creates only angular first-order terms,
while Rhat already has that order. It annihilates the constant 1
EXACTLY, since the canonical equation is (A_q-Rhat)exp(q ell)=0.
All coefficients of its effective seed column therefore cancel.

This cancellation includes the complete source Rhat 1. It is not a
way to discard that source before finding ell. Computing the unit
exp(q ell) that produces the cancellation is exactly the unresolved
canonical solution problem. A formal unit may have no positive
convergence radius, and none of the accepted facts gives this unit a
uniform analytic bound. The same applies to Y_f in(1)--(3).

The available estimates pay the following distinct items:

* 3a277d1db76a1842 bounds Goursat logs and the paired boundary map
  for SUPPLIED analytic axes. It does not bound the unknown canonical
  axes, and for general a it does not replace M_a by a transpose.
* 11da2d95328e9c19 bounds the fixed joint coordinate change and inverse.
  These do not bound the f-dependent exponentials and residual units.
* d4f96bc7e23da36d gives every ordered quotient and its full forcing,
  but asserts no all-degree analytic bound for Z', R' or H' separately.
* c3b12ad171482057 gives formal cone existence and a Gevrey bound.
  That bound does not imply a common positive analytic radius.
* 652aba28e912217b already reconstructs the complete field once the
  full signed plus-axis column is bounded. There is no extra unpaid
  bulk-log estimate.

The first unpaid quantity is still the complete SIGNED load in(15)
together with its full nonresonant reconstruction(21), or equivalently
the complete signed-column product H'(I-Kred')^-1e in(10). Precisely,
the desired bound is
 sum_(d=q)^N s0^d ||[H'(I-Kred')^-1e]_d||_(tau')
                  <=C R0^q exp(tau mu(q)),
with fixed s0,R0>0, tau>=tau'>=0 and finite C, for EVERY existing
q, both signs and every finite cutoff N. Here the Fourier coefficient
norm is ||v||_tau=sum_nu |vhat(nu)|exp(tau|nu|).
The required radius/strip losses must be fixed once. The present
proof supplies exact all-gap correlated equations and the compensation
(34); it supplies no such norm bound.

All asymptotics in(26)--(34) fix an existing q and increase excess s.
They do not concern fixed s with q tending to infinity. Equation(17)
retains both parameters and shows why these are different regimes.
No finite table, output unit, or coefficientwise compactification is
used as an all-degree analytic estimate. General N/X/CB/SC remains OPEN.

## 9. Full audit of the exposed arcsinh advice

At 20:06UTC I located the actual underscored filename
math-main/MAIN_15_OFF_SOLUTION_LOG_RESIDUAL.md and read it completely,
then read MAIN_16_ARCSINH_ROW_NORMAL_FORM.md and the complete operator
OPS_HEARTBEAT_1951_SIGNED_PREPROCESSING.md including its 20:03 supplement.
These are UNVERIFIED advice, not premises. The following argument
checks the advice inside the present proof, using accepted d4 right
division and the internally derived leading count of section6.

The estimate(26) extends from offset 0 to every FIXED finite set of
offset frequencies. Indeed, in its proof the only frequency-dependent
bound was the cost of finitely many angular derivatives at fixed gap.
Replacing the fixed center sigma m by sigma m+nu, with nu in a fixed
finite set, changes only that finite bound. All intermediate shifts
belong to another finite set determined by the total gap. The leading
wall-displacement term is a scalar multiple of the identity on the
input offsets. Thus(26) holds as an operator estimate on such a set,
with its same leading scalar and remainder O(s^(j-1)) at gap 3j. This is not
an estimate on the full growing cone.

Let x=P0 f and solve Q0 Bcal[f]=0 as in section5. Let
 Glog(x)=Theta P0 Bcal[f(x)],
 (Theta w)_v=exp(-i(v-3)alpha)w_v,
and at the actual zero x_* put Rcal=D Glog(x_*).
The output is indexed by positive resonant excess degrees. Rcal raises
degree by at least three. Its gap-three diagonal is nonzero on the
accepted cone but it has no degree-zero matrix diagonal.

For ANY degree-raising differential matrix R define
 Psi(R)=2 arsinh(R/2)/R=I-R^2/24+3R^4/640-... .
Each coefficient is a finite sum at every output cutoff. In particular
the definition does not use an analytic operator norm or a convergent
functional calculus. It is unit lower triangular. For the full forced
equation Rcal varphi=y one has EXACTLY
 Acal varphi=y_new,
 Acal=Psi(Rcal)Rcal, y_new=Psi(Rcal)y.                     (35)
All products retain their actual noncommuting differential order.

For clarity about phases, at gap 3j the extra output phase is
exp(-3i(j-1)alpha)=eta^(j-1). It is 1 for odd j; for even j
the leading coefficient in(26) is already zero. Therefore
 Rcal_(s+3j,s)
  =[(iD)^j-(-iD)^j]s^j/j!*I+O(s^(j-1)).                    (36)
At gap nine the exact leading subtraction in(35) is
 (Rcal^3)_(s+9,s)
  =(2iD)^3 s(s+3)(s+6)I+O(s^2)=-8iD^3s^3I+O(s^2).
The term -Rcal^3/24 cancels -iD^3s^3/3. The SAME operation changes
the source by -Rcal^2 y/24 at its first affected gap.

This check extends to ALL fixed gaps. Assign an entry of gap 3j its
coefficient homogeneous of degree j in the large input s.
Under composition, each shifted power (s+c)^j has the same leading
coefficient as s^j. A lower-degree factor stays lower. The resulting
leading symbols are scalar and compose as an ordinary formal series.
For Rcal that series is r(t)=2sinh(iDt). Hence for Acal it is
2arsinh(r(t)/2)=2iDt, the formal inverse identity at t=0. It follows
for every fixed j>=2 and every fixed finite offset set that
 Acal_(s+3j,s)=O_(q,j,offsets)(s^(j-1)),                    (37)
while the gap-three leading term remains 2iDs. This eliminates only
one highest power at a fixed gap. Neither the constants nor the
remaining power are bounded uniformly in j by this calculation.

For an actual nonlinear preprocessing, put R(x)=D Glog(x) and define
 Glog_tilde(x)=Psi(R(x))Glog(x).
For all formal x, R(x) raises degree by at least three: changing a
resonant coefficient at degree s has zero unshifted wall character;
positive-degree background factors cannot lower it, and the two Q0
equations have already been solved. The next possible resonant output
is s+3. This justifies the same coefficientwise functional series
off the zero as well as at it.
Its zeros and those of Glog coincide formally. At a nonzero residual,
 D Glog_tilde(x)[varphi]
  =Psi(R(x))D Glog(x)[varphi]
       +D Psi[R(x)](D R(x)[varphi])Glog(x).                 (38)
If Psi(t)=sum a_j t^j, its ordered derivative is
 D Psi[R](H)=sum_(j>=1) a_j sum_(l=0)^(j-1)
                                    R^l H R^(j-1-l).
Every sum is coefficientwise finite. The second term in(38) vanishes
at the actual zero, but it must be retained OFF the zero, just as in
(2). This proves the precise formal nonlinear statement without
assuming a bound for Psi or for the actual x_*.

## 10. Why a same-state left cancellation reproduces the full right source

Keep the SAME positive resonant log state x. After removing the
three-degree output delay, its linearization is normalized to
 Elog=Diag(A_(q,s))-Blog=(I-Zlog)(Diag(A_(q,s))-Rlog),       (39)
where Rlog has angular order at most one in every strictly lower
entry. This is an application of the algebraic right-division
algorithm, not an identification of Rlog with the amplitude R'.

Here are the exact normalization factors. Let J drop the first
three output degrees on the compatible range, carrying the output
degree-three bottom equation separately. In the phase-normalized
Rcal the diagonal from input s to output s+3 is
 c_(q,s) A_(q,s),
 c_(q,s)=-i kappa zeta(q+s)/[4(q+s+1)(q+s+2)].
Let Nlog multiply row s by c_(q,s)^-1. Then Elog=Nlog J Rcal.
If the actual source is y, Flog=Nlog J y and its bottom condition
is y_3=0. For a final normalized cutoff M the old output must be
known through M+3. J^-1 inserts the prescribed zero bottom row;
it never inverts an unsatisfied bottom equation.

Under(35) the normalized left multiplier is
 Mlog=Nlog J Psi(Rcal) J^-1 Nlog^-1.                       (40)
It is a unit lower DIFFERENTIAL matrix at every finite cutoff.
The complete transformed equation is
 Enew=Mlog Elog,  Fnew=Mlog Flog.                         (41)
All low coefficients and every inherited or seed source transform
with this same matrix.

The uniqueness argument of accepted d4 now applies verbatim to the
offset-conjugated pencils A_(q,s): their highest angular derivative
has the nonzero coefficient kappa^2. At a first differing lower entry
of two right factorizations, a remainder difference of order at most
one would equal a differential quotient times A_(q,s). A nonzero
quotient would give angular order at least two. It must vanish, and
induction over the degree gaps identifies every entry. Thus EXACTLY
 Rnew=Rlog,
 I-Znew=Mlog(I-Zlog),
 (I-Znew)^-1 Fnew=(I-Zlog)^-1 Flog.                        (42)
This is quantified over every degree, not inferred from a finite row
calculation. It uses no angular inverse and deletes no actual kernel.

The lower-load source after splitting off ANY inherited state x0 is
Flog-Elog x0. Equation(41) changes it to
Mlog(Flog-Elog x0); equation(42) again leaves its completely reduced
version unchanged. Thus even the correlated old-state/seed source is
the SAME after complete same-state right reduction. The explicit
cubic raw cancellation in(35)--(37) cannot be described as improving
that canonical right remainder or its final forcing.

 

There is also an exact NONLINEAR version, so the preceding conclusion
need not be misread as a deletion of the source after linearization.
For any inherited resonant log x0 and correction v0, all coefficients
of Glog(x0+t v0) are polynomials in t at a fixed transverse cutoff.
Define the coefficientwise averaged derivative
 Eav(x0,v0)=Nlog J integral_0^1 D Glog(x0+t v0) dt,
 Fav(x0,y)=Nlog J[y-Glog(x0)].                            (42a)
The integral means division of each polynomial coefficient t^j by
j+1; it requires no analyticity of x0 or v0. The formal polynomial
fundamental theorem gives EXACTLY
 Glog(x0+v0)=y  iff  Eav(x0,v0)v0=Fav(x0,y),              (42b)
with the bottom equation [y-Glog(x0)]_3=0 retained separately.

The diagonal of Eav is still A_(q,s). Here is why this holds even
off the zero. Solving the two nonresonant log equations first forces
f1=f2=0; the degree-three origin compatibility is T_q F=0, so
Bcal[f(x)] begins at degree six for EVERY resonant x. Thus v_f in(2)
also begins at degree six. Its off-solution correction cannot enter
a gap-three derivative. Multiplication of the input by a degree-three
background unit creates an axis variation at the NEXT resonant input,
whose unshifted wall diagonal is zero. An output unit of positive
degree acts only on earlier output coefficients in this first delayed
calculation. Those earlier coefficients are zero once the two Q0 rows
are retained. The same finite delayed calculation used in accepted3a277
therefore gives c_(q,s)A_(q,s) at every point x0+t v0. Averaging preserves
that diagonal. Each off-diagonal entry is a finite angular differential
operator with its entire coefficient dependence retained.

At the point x=x0+v0, the nonlinear left preprocessing of section9
multiplies BOTH sides of(42b) by
 M(x)=Nlog J Psi(D Glog(x)) J^-1 Nlog^-1.
The inherited source is multiplied by this SAME current left factor.
Replacing it by the factor at x0 would omit the difference
[Psi(D Glog(x))-Psi(D Glog(x0))]Glog(x0) before normalization.
Factor the averaged matrix at this point by the exact ordered algorithm,
 Eav=(I-Zav)(Diag(A_(q,s))-Rav).
The same uniqueness proof yields
 Rav_new=Rav,
 (I-Zav_new)^-1 M(x)Fav=(I-Zav)^-1 Fav.                   (42c)
These are formal identities in x0 and v0, with no change of state.
In particular the ENTIRE old nonlinear residual Glog(x0), or the
complete seed residual Glog(0) when x0=0, is included and its fully
reduced version is unchanged. Equations(42a)--(42c) are not obtained
by replacing a nonlinear residual with its tangent at the actual zero.
Differentiating the preprocessed nonlinear map still requires the
additional term in(38). This is invariance of the specified exact
averaged presentation under the indicated left multiplication; it
is not a uniqueness assertion for every possible nonlinear grouping
into an affine matrix and source. No uniform bounds on Eav, Zav or
Rav follow.


This does not rule out a future estimate on unreduced signed
equations, and does not say an arbitrary-forcing inverse is required.
It says precisely what this specified LEFT preprocessing buys:
a formal raw leading-symbol cancellation whose complete same-state
right reduction, INCLUDING the source, reproduces the old one.
A genuinely changed state is different; sections4--7 explicitly
perform such a change and redo the complete current-row diagnostic.

## 11. Final outcome of this proof attempt

At author level this is outcome(b), with the exact limitation(c)
for the exposed same-state arcsinh preprocessing. The result is:

* full off-solution two-branch identity(1)--(2), valid for general a,g;
* exact all-gap forced transport(3)--(10),(20)--(24), with entire
  inherited-state source and seed R'e;
* full finite-q angular correlated current equation(14)--(17);
* in the accepted scalar diagnostic scope, a genuine change of state
  reduces the raw gap-six quadratic coefficient to the bounded one
  in(34), and leaves the explicit nonzero gap-nine linear load;
* a complete independent audit(35)--(42c) showing that a left arcsinh
  cancellation alone leaves the same-state right remainder and full
  reduced source unchanged, despite its all-fixed-gap symbol gain.

No common-radius bound for the actual canonical zero is established.
No result in this manuscript is submitted or accepted in this round.
The manuscript uses accepted facts as stated and derives all new
claims inside this single proof attempt; unverified advice or the
previous raw-load probe is not cited as a correctness premise.

END COMPLETE SOURCE MANUSCRIPT

## intuition
Carry the complete off-solution wall residual through the exact state and source reductions. A changed resonant logarithm exposes a signed scalar compensation, whereas the specified same-state arcsinh left preprocessing leaves both the final right remainder and the complete reduced inherited source unchanged. No canonical analytic bound is inferred.
