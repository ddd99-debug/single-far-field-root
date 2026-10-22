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
