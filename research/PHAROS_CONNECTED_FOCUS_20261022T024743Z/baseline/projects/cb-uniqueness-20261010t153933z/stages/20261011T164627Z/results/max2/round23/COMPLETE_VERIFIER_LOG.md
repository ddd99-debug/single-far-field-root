started_at_utc: 2026-10-11T20:30:24.167421+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12ca8-d78a-75c3-be66-e7dbeec07ea3
--------
user
Run_id: 20261011T203024Z_0c69f64259e9. Statement: # Exact off-solution logarithmic transport, changed-state compensation, and same-state source invariance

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json.
codex
I’ll use the three required verification skills in order, check the cited facts, and write the verdict to the requested JSON file. All mathematical checks will use text-only reasoning.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat ../fact_graph/facts/652aba28e912217b.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 652aba28e912217b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Analytic first-wall reduction and the complete second-wall operator

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Let a,a2,epsilon be real
and r a positive integer. Put

    g(theta)=epsilon cos(r theta), D=a2-eta a<0,
    b=-8D/(kappa^3 zeta)>0, L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Let z=X+iY,w=X-iY be independent complex variables, and let
H_p=(z^p-w^p)/(2i), C_p=(z^p+w^p)/2. Consider the coefficientwise
system for a formal series V with smooth complex periodic coefficients,

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5))=0.       (1)

Fix an EXISTING n in3N={3,6,9,...} with mu(n) a positive integer,
and suppose mu'(x)>=r/3+delta for all x>=n, for a fixed delta>0.
All full solutions discussed below vanish in degrees below n. Let
A_n={q>=n:q in3N,mu(q) is a positive integer}. The canonical columns
V^(q,sigma), q in A_n, sigma in {+1,-1}, are the formal columns of
fact c3b12ad171482057: leading term exp(i sigma mu(q)theta)H_q,
with degree-d support in |ell-sigma mu(q)|<=r floor((d-q)/3).
Every later kernel parameter of both signs is retained in their full
coefficientwise product. No infinitude of A_n is assumed.

For F=sum F_(u,v,ell)z^u w^v exp(i ell theta), define

    ||F||_(rho,tau)=sum |F_(u,v,ell)|rho^(u+v)exp(tau|ell|).

For a scalar theta function use ||F||_tau=sum|Fhat(ell)|exp(tau|ell|).
The same coefficient norms are used in every transverse coordinate.
The pure projection pi keeps z-only and w-only monomials; since all
series here vanish below n>=3, there is no constant to count twice.

The following is one reduction theorem for this exact local model.

**1. Both pure coordinates and the complete first-wall inverse.**
Define Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4 and their
inverse germs Psi_+,Psi_-. Then

    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups))

straightens the first wall exactly to xi=ups. The full transformed
PDE is

    4 W_(xi ups)+(Acal+Bcal L)W=0,
    JPhi=Phi_+'(xi)Phi_-'(ups), Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).     (2)

Its exact second wall is

    xi2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).        (3)

If pi V=sum_p(h_p^+ z^p+h_p^- w^p), the two pure outputs satisfy

    tilde h_d^+=sum_(p+3j=d)binom(p,j)(i a)^j h_p^+,
    tilde h_d^-=sum_(p+3j=d)binom(p,j)(-i a)^j h_p^-,
    h_d^+=sum_(p+3j=d)(p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^-=sum_(p+3j=d)(p/d)binom(d+j-1,j)( i a)^j tilde h_p^-.
                                                               (4)

At every finite cutoff the forward substitution is bounded by the
radius change s->s+|a|s^4. If |a|u^3<1/4 and 0<s<=u-|a|u^4,
the inverse substitution has norm at most1 from radius u to radius s.
These bounds hold for the full series and both pure outputs separately,
with constants independent of the cutoff or origin degree. The maps
preserve every origin cone and all its independent kernel coordinates.

For h(theta,xi) vanishing at xi=0 define, coefficientwise,

    R F=(1/4)int_ups^xi ds int_0^ups dt F(s,t),
    S h=sum_(j>=0)(-R(Acal+Bcal L))^j[h(xi)-h(ups)].     (5)

This is the unique full formal solution of (2) with W(xi,0)=h(xi)
and W(t,t)=0. It determines the other pure axis as well. For rho>0
so small that kappa(4rho+|a|(4rho)^4)<1 put

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)],
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

For each Fourier mode and for tau>Sigma_rho, respectively,

    ||S_ell h_ell||_rho <=sum_p |h_(p,ell)|(3rho)^p
       sum_(j>=0)(3M_ell rho^2/4)^j/[j!(p+1)_j],
    ||S h||_(rho,tau-Sigma_rho)<=C_rho||h||_(3rho,tau).  (6)

Here (p+1)_j=(p+1)...(p+j), with value1 at j=0. Both estimates are
uniform at finite cutoffs. On data with |ell|<=mu(p) in degree p>=n,
set beta0=sqrt(b), c_b=3beta0/2+1/2,

    chi=3rho^2 J_rho kappa^2 B_rho b/4,
    D_rho=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]+2chi.

Then for every tau>=0,

    ||S h||_(rho,tau)<=exp(D_rho+c_b tau)
                  ||h||_(3rho exp(chi+beta0 tau),0).    (7)

Thus the estimate starts with one full pure axis and controls the
entire field, including the other pure axis, after fixed losses.

**2. The actual residuals transform with the state.**
The finite residuals in this assertion are defined by the complete
recurrence of fact9186596065d1c965, with its canonical inverse
I(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)]. At nonresonant degrees
both wall values fix the two harmonic coefficients. At a degree p
in3N the first wall fixes the C_p coefficient, the A_p H_p coefficient
is retained as an amplitude, and the entire second-wall residual is
retained. In particular no PDE source is projected out.

Let U_(d,p) be the response to A_p=F and all other resonant amplitudes
zero under that recurrence, without imposing the retained resonant
residuals. It gives V_d=sum_(p<=d)U_(d,p)A_p. Normalize the residual
at degree p+3 by

    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)],

to write Eraw=(diag(T)-Braw)A. Right-divide each current older column
by T_p and replace its quotient times T_p A_p by the ENTIRE earlier
row, in decreasing order of p. This finite algorithm defines Bred
and a strictly lower triangular quotient matrix Qres, with

    Eraw=(I-Qres)Ered, Ered=(diag(T)-Bred)A.            (8)

No angular inverse or kernel deletion occurs in this operation. Every
forcing transforms by the same matrix I-Qres.

The pure-coordinate change(4) defines a finite lower triangular
matrix M by tilde A=M A, where tilde A_d=i(tilde h_d^+-tilde h_d^-)
at resonant degrees. It has diagonal I and

    M_(p+3,p)=0, M_(p+6,p)=a^2 p(p+7)I/2.

Transforming the ENTIRE residual gives

    tilde E=M Ered=(diag(T)-Bstar)tilde A,
    Bstar=([diag(T),M]+M Bred)M^(-1),
    Eraw=(I-Qres)M^(-1)tilde E.                         (9)

In the full cosine model, on inputs supported in |ell|<=mu(p),

    Bred_(p+6,p)=-6a^2 b kappa^2 p^3 I+O_op((p+1)^2),
    Bstar_(p+6,p)=Bred_(p+6,p)
                    +3a^2 kappa^2 b p(p+7)(2p+9)I.     (10)

The O_op notation means that for each fixed tau its Fourier l1
operator norm is bounded by C_tau(p+1)^2 after subtracting the
displayed cubic scalar, with C_tau independent of p. All five cosine
shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
Bstar. Also Bstar_(p+3,p)=Bred_(p+3,p) has the same quadratic bound.
These are statements about those two strips, not all later gaps.

For completeness, the exact older-source identity retained inside
(8)--(10) is as follows. For q in3N, put A=A_q, B=A_(q+3). Let R,C
be respectively the degree q+3 and q+6 residuals of the SAME inherited
state with these two amplitudes zero. Set

    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)],
    f_q=lambda_q s_q,
    Scal_q=-a_q L+s_q-gamma_q g,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    Delta_q=T_(q+3)-T_q=6kappa^2 b(q+3).

Then

    T_q A=-R/K_q,
    T_(q+3)B=Hcal_q A-Scal_q R/K_q-C/K_(q+3).         (11)

For Btilde=B-Scal_q A the correlated remaining old load is

    Chat=C+beta_q R,
    beta_q=eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)],
    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K_(q+3).     (12)

Equivalently, with alpha_q=a_q/K_q and Bhat=B-alpha_q R,

    T_(q+3)Bhat=Hcal_q A-Cbar/K_(q+3),
    Cbar=C+(K_(q+3)/K_q)(s_q-gamma_q g-a_q lambda_(q+3))R.
                                                               (13)

The maps (B,R)<->(Bhat,R) in the sum norm have norm at most
1+5/(2zeta). In contrast, Scal_q on |ell| of order q can be of
order q. No bound for Btilde is substituted for reconstruction of B,
R or the full coefficients V_d. On the accepted bandwidth, for s>rho,

    sum_q rho^(q+3)||R_q||_tau
      <=[kappa^3 zeta(b+1/80)/8]
         rho^3/[e log(s/rho)] sum_q s^q||A_q||_tau.      (14)

This last estimate is conditional on the actual amplitudes; it is
not an input-to-state estimate and is not iterated at every row.

**3. The exact unaveraged second-wall equation.**
Define beta_wall=ups2 o xi2^(-1) at fixed theta,
Cwall h=h(theta,beta_wall(theta,xi)), and
Jwall h=[R((Acal+Bcal L)S h)](theta,xi,beta_wall(theta,xi)). Then

    (I-Cwall)h=Jwall h                                  (15)

is equivalent to the entire formal two-wall problem(1) by(2)--(5).
It keeps every angular derivative before evaluation. The original
wall trace Bwall h=(S h)(theta,xi2,ups2) is a bounded analytic map:
if tau'=tau-Sigma_rho>0, |a|rho^3<1/4 and

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4,

then ||Bwall h||_(s,tau')<=C_rho||h||_(3rho,tau). Its kernel in
that input Banach space is closed. This forward bound is not a
bound for the canonical parametrization of that kernel.

Let omega=e^(-2i alpha) and Fwall=beta_wall o beta_wall o beta_wall.
The full return and its first nonzero term are

    (I-Cwall^3)h=(I+Cwall+Cwall^2)Jwall h,
    beta_wall=omega xi-2i eta D omega xi^4-2i g xi^5+O(xi^7),
    Fwall=xi-6i eta D xi^4+O(xi^7).                     (16)

The return equation is only a necessary consequence of(15); the two
other characters are not deleted. Since D<0, no invertible conformal
transverse germ preserving the real first wall can simultaneously
send this second wall to its straight tangent ray. General real
analytic changes of two transverse coordinates are not excluded.

**4. Exact character Schur reduction and its all-order obstruction.**
Let Eop=I-Cwall-Jwall, C0 h=h(theta,omega xi), A0=I-C0 and F=A0-Eop.
Let Pi_c keep degrees c modulo3, Pi_perp=Pi_1+Pi_2, and let Aperp^-1
divide a nonresonant degree d by 1-omega^d. Define formally

    N=Aperp^-1 Pi_perp F Pi_perp,
    Qchar=(I-N)^(-1)Aperp^-1 Pi_perp F Pi_0,
    Uchar=(I-N)^(-1)Aperp^-1 Pi_perp, Hchar=Pi_0+Qchar.

Each inverse is the coefficientwise finite Neumann sum because F
raises degree by at least2. No analytic boundedness of these inverses
is asserted. For EVERY complete formal forcing f,

    Eop h=f iff h=Hchar a0+Uchar f,
    ScrE a0=Pi_0 f+Pi_0 F Uchar f,
    a0=Pi_0 h, ScrE=Pi_0 Eop Hchar.                    (17)

Thus all three character equations and the transformed forcing are
preserved. On positive resonant powers put D_xi=xi partial_xi,
gind_p=i eta kappa zeta p/[4(p+1)(p+2)] and

    ScrT=-gind(D_xi)^(-1)xi^(-3)ScrE
        =L+kappa^2 b(D_xi+1)(D_xi+2)-Bscr.              (18)

Here Bscr is strictly lower triangular on degrees in3N and its entries
are defined to all orders by(2)--(5),(15),(17)--(18). The entry
Bscr_(p+3h,p) shifts angular frequency by at most hr.

For EVERY fixed integer h>=1 and fixed integer ell, its same-frequency
Fourier coefficient satisfies, as p tends to infinity through3N,

    [e^(i ell theta)]Bscr_(p+3h,p)e^(i ell theta)
       =-4(-2i eta D)^(h+1)p^(h+2)
                       /[i eta kappa zeta(h+1)!]
                           +O_(h,ell)(p^(h+1)).         (19)

The full potential, full g and all character-feedback terms remain in
the remainder. No uniformity in h is asserted or needed. Thus no
constants B,A give ||Bscr_(p+3h,p)F||_tau<=B A^h(p+1)^2||F||_tau
for every h,p on the degree bandwidth |ell|<=mu(p). In fact the
fixed test frequency can be either frequency of any existing origin,
so it belongs to that origin's reachable cone at all subsequent p.
This is an operator-norm obstruction, not a lower bound on a compatible
column. Right reduction can pass these terms to older actual equations
and must pass their forcing too.

Moreover ScrT itself cannot equal any fixed finite-order differential
operator sum_(u+v<=M)a_(u,v)(theta,xi)D_xi^u partial_theta^v with
coefficients analytic in xi at zero. Its fixed-frequency degree-gap
coefficients would be polynomials in p of degree at most M, contradicting
(19) for h+2>M. This does not exclude a further transformation.

**5. The remaining canonical criterion, including all kernels.**
For q in A_n and sigma in {+1,-1}, put d_j=q+3j,
Omega_j={sigma mu(q)+tr: t integer, |t|<=j}. On Omega_j for j>=1,

    kappa^2(mu(d_j)^2-ell^2)
       >=3kappa^2 delta sqrt(b)j(d_j+1).                (20)

Define K_(j,i)=T_(d_j)^(-1)Bscr_(d_j,d_i) only on those cones, for
0<=i<j. At the origin retain e_(q,sigma), whose only coefficient is
exp(i sigma mu(q)theta)/(2i). Then at every finite cutoff the exact
plus-axis column is Hchar(I-K)^(-1)e_(q,sigma). Neither the origin
nor any later true zero mode is divided. All later independent kernels
remain the other origin inputs in the full product.

The following uniform estimate is equivalent, up to fixed positive
radius/strip losses, to a uniform analytic estimate for BOTH original
pure columns, and hence for their full PDE reconstruction:

    sum_(d=q)^N s0^d
       ||[Hchar(I-K)^(-1)e_(q,sigma)]_d||_(tau')
                 <=C R^q exp(tau mu(q))                (21)

for fixed s0,R>0,tau>=tau'>=0,C<infinity, independently of q,sigma,N.
For all finite arrays of kernel inputs the corresponding weighted l1
operator norm equals the supremum of these weighted complete column
norms. The signed sums and all intermediate Fourier indices in(21)
are taken before the norm. Assertions(1)--(20) do NOT establish(21),
its failure, or convergence/divergence of a canonical column. They
establish the exact reduction, the forward estimates, and the specified
all-order obstruction to a raw-row proof of(21).

These are local statements under the precise analytic wall and strict
slope assumptions printed above. They produce no physical scattering
field, new seed, root, incident wave, obstacle pair, open-fluid relation,
or general N/X/CB/SC uniqueness result.

## proof
# Proof of the integrated first-wall and second-wall theorem

This is one self-contained author proof. Its only mathematical
predecessors are facts 9186596065d1c965 (complete coefficient recurrence)
and c3b12ad171482057 (the complete formal cone product and its gap).
No finding, operator note, historical audit, or author manuscript is
an accepted premise. All further algebra and estimates are proved
within the parts below. No external theorem is used.

The finite coefficient expansions are included in full because the
residual covariance and cubic cancellation depend on their complete
older sources. Equation numbers restart in each part. Internal names
Hcal, Scal, H_q for an operator, and H_q for a harmonic polynomial
are distinguished by their definitions in the relevant part; they
are respectively Hcal_q, Scal_q, and the polynomial H_q in the statement.

Proof organization:
- Parts A--C derive the complete residual blocks and ninth residual,
  including the explicit coefficient table and right reduction.
- Part D0 bounds the first row; Part D bounds all five shifts of the
  next row. Part E derives Chat=C+beta R and both reconstruction identities.
- Part F proves the coordinate maps, finite covariance, cubic cancellation,
  full first-wall integral estimate, exact scalar wall equation and return.
- Part G proves the unaveraged character Schur equivalence, joint indicial
  operator, all-order raw-row obstruction and complete signed criterion.
- Part H supplies a second handwritten derivation of the cubic coefficient.

All computations displayed here are finite algebra or written all-order
arguments. Historical finite software checks are not invoked as proof.
No estimate for the canonical columns is inferred from an upper bound
for a forward trace map. The statement's final limitation is part of
the theorem's scope.


# Part A. Exact finite residual extraction

## 1. Definitions and the complete finite state

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, theta in R/(2pi Z), and

    L=kappa^2(partial_theta^2+1/4), J=k^2+L,
    v1=(1,0), v2=(cos alpha,sin alpha), wi=rotation_pi/2(vi),
    f1=a1 t^4, f2=a2 t^4+g(theta)t^5,
    D=a2-eta a1=-kappa^3 zeta b/8, b>0.

The numbers a1,a2 are real constants; g is real smooth periodic. The prescribed
cosine model is obtained by g=epsilon cos(r theta). For the finite
algebra no strict slope, infinite resonance family, or existence of a
new seed is needed. Exact fourth/fifth walls are MODEL assumptions.
Put z=X+iY,w=X-iY,T=X^2+Y^2 and
C_d=(z^d+w^d)/2,H_d=(z^d-w^d)/(2i). All amplitudes below are the
coefficients of the SAME actual compatible formal jet V, not independent
loads. This includes the Taylor jet of any actual field satisfying this
local model; no germ or physical field is constructed here.

The PDE is Delta_perp V+k^2 V+(1-kappa X)^(-2)LV=0. For a finite list Z
put negative-degree terms equal to zero, and define

    b_(i,d)[Z]=-
      sum_{h>=1,0<=u<=h, j=d-3h-u>=0}
      binom(h,u)/h! a_i^(h-u) g_i^u (partial_wi^h Z_j)(vi),       (1)
    g1=0, g2=g,
    F_d[Z]=-J Z_(d-2)
      -sum_{h=1}^{d-2}(h+1)kappa^h X^h L Z_(d-2-h),              (2)
    I_d(z^a w^c)=z^(a+1)w^(c+1)/[4(a+1)(c+1)],
    P_d=I_d F_d, c_d=b_(1,d)-P_d(v1).

Every sum is finite and transverse derivatives of excessive order are
zero. In (1) the theta multiplication by g_i^u occurs AFTER transverse
differentiation. Both monomial exponents are kept by I_d. Formula (1)
follows by expanding (a_i t^4+g_i t^5)^h and the degree-j Taylor
polynomial at t vi: the resulting exponent is j-h+4h+u=j+3h+u.
Thus repeated quartic and fifth displacements and all mixtures occur.

For sin(d alpha)!=0 use

    Z_d=P_d+c_d C_d+
       [b_(2,d)-P_d(v2)-c_d cos(d alpha)]H_d/sin(d alpha).        (3)

For d in3N use Z_d=P_d+c_d C_d+A_d H_d and retain

    E_d[Z]=b_(2,d)-cos(d alpha)b_(1,d)
                      -P_d(v2)+cos(d alpha)P_d(v1).             (4)

The sign in (4) is required value MINUS particular value. A compatible
jet has E_d=0. This continuation solves the full PDE and the first wall
even if an intermediate E_d is not zero; it does not project the PDE
source. Consequently it is not the arbitrary-input projected inverse
refuted by fact f86e3c9327b099ee.

For q in3N write

    sigma_q=cos(q alpha), U_q=(q+1)(q+2), Q_q=(q+4)(q+5),
    lambda_q=-kappa^2 b U_q, T_q=L-lambda_q,
    K_q=sigma_q kappa zeta q/(8U_q).                            (5)

In particular |K_q|~kappa zeta/(8q); normalizing a residual costs
8U_q/(kappa zeta q), not a constant.

## 2. Direct off-compatibility check of the clean column

Switch on A_q=F, keeping all earlier coefficients and all other resonant
amplitudes fixed. By linearity its increment has zero coefficients below
q. No equation T_qF=0 is used in this section. Denote its coefficients
by B_j, where the actual degree is q+j and B_0=F H_q. Equations (1)--(4)
give

    B_1=0,
    B_2=-JF T H_q/[4(q+1)],
    B_3=-kappa LF[T H_(q+1)/4(q+2)+T^2 H_(q-1)/8(q+1)]
                                          -q a1 F C_(q+3),     (6)
    B_4=J^2F T^2 H_q/[32(q+1)(q+2)]
      -3kappa^2 LF[T H_(q+2)/16(q+3)+T^2 H_q/16(q+2)
                                      +T^3 H_(q-2)/48(q+1)]
      -kappa^2 q LF H_(q+4)/[8(q+1)(q+3)]
      -q gF H_(q+4)/(eta zeta).                               (7)

Each displayed nonharmonic term is the canonical I inverse: its two
complex exponents are positive. The formulas follow from

    2XH_j=H_(j+1)+T H_(j-1),
    Delta_perp(T^a H_j)=4a(j+a)T^(a-1)H_j.                     (8)

At q+3 the particular second-ray value is
-sigma_q kappa zeta q LF/(8U_q), the required difference is
-sigma_q q D F, and therefore E_(q+3)=K_q T_qF. This residual is retained.
At q+4 the first three terms of (7), including its harmonic correction,
have zero values at both rays. To check the second ray use
sin(2alpha)=-eta zeta and sin((q+4)alpha)=sigma_q eta zeta.
The g term has exactly the remaining value -q sigma_q gF. No value
at q+3 was set to zero in obtaining (7).

Degree q+5 cannot enter E_(q+6): (2) uses degree at most q+4, and (1)
costs at least three degrees. The q+6 source is exactly

    -J B_4-2kappa XL B_3-3kappa^2 X^2L B_2-5kappa^4 X^4L B_0.  (9)

The required boundary values are

    b1=-a1 t1(L)F,
    b2=-a2 sigma_q cos(alpha)t1(L)F
                                  +q sigma_q gJF/[4(q+1)],
    t1(L)=-kappa q(3q+5)L/(8U_q).                             (10)

Two quartic displacements of H_q give zero here because its second
normal derivative on either ray is zero. The C_(q+3) term also has
zero first normal derivative on both rays.

For the background of (9), the coefficients of
T H_(q+2),T^3 H_(q-2),H_(q+4),T^4 H_(q-4) are, respectively,

    u2=3kappa^2 LJ/[16(q+3)]+kappa^2 L^2/[4(q+2)]
                              +3kappa^2 LJ/[16(q+1)]-5kappa^4 L/4,
    u_2=kappa^2 LJ/[4(q+1)]+kappa^2 L^2/[8(q+1)]-5kappa^4 L/4,
    u4=kappa^2 q LJ/[8(q+1)(q+3)]-5kappa^4 L/16,
    u_4=-5kappa^4 L/16.

Here subscripts _2,_4 denote the negative offsets. Apply (8) to each.
The H_q part, including J^3F, has zero ray difference. The remaining
difference divided by sigma_q eta zeta is

    Z_q(L)=-u2/[8(q+4)]+u_2/[16(q+2)]
                          +u4/[4(q+5)]-u_4/[20(q+1)]
      =kappa^2 q L[-6k^2+2kappa^2(q^2+6q-7)-3L(q+7)]
                                                       /(128U_q Q_q). (11)

For example, before J=k^2+L is substituted, the coefficients after
division by kappa^2 L and multiplication by 128U_q Q_q are
-6q for J, -3q(q+5) for the additional L, and
2q(q^2+6q-7) for kappa^2. These three scalar equalities verify (11)
without substituting lambda_q for L. At q=3 the entire polynomial
T^4 H_-1 means -T^3 H_1; its canonical inverse is -T^4 H_1/80.
It is kept in the last term of (11). Negative-index harmonics are not
being introduced as standalone polynomials.

The C source in (9) has particular ray difference
-3sigma_q kappa q a1(3q+13)LF/(16Q_q). Combining with (10) gives
sigma_q R_q(L)F, where

    R_q(xi)=-kappa q(3q+5)(a1+eta a2/2)xi/(8U_q)
      -eta zeta kappa^2 q xi[-6k^2+2kappa^2(q^2+6q-7)-3xi(q+7)]
                                                       /(128U_q Q_q)
      +3kappa q a1(3q+13)xi/(16Q_q).                         (12)

If optional seventh wall constants were present one would add
-q(d2-d1). They are zero in the EXACT model under examination.

The complete fifth-wall residual is

    sigma_q q/4 [gJF/(q+1)-J(gF)/(q+5)].                     (13)

Indeed the changed harmonic term in (7) contributes the particular
value sigma_q q J(gF)/[4(q+5)] and (10) contributes the first term.
This checks operator ordering rather than promoting an on-eigenvalue
formula to a polynomial by guesswork.

Write R_q(xi)=r2_q xi^2+r1_q xi+r0_q and set

    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    f_q=-8Q_q R_q(lambda_q)/[eta kappa zeta(q+3)],
    Hcal_q=f_q I+c_q([L,g]-4(k^2+lambda_q)g/(q+1)),
    Scal_q=-8Q_q[r2_q(L+lambda_q)+r1_q]/[eta kappa zeta(q+3)]
                                                  -4c_q g/(q+1). (14)

Here [L,g]=kappa^2(g''+2g' partial_theta), with theta derivatives.
Polynomial division of R_q(L) by L-lambda_q, and
J(gF)-gJF=[L,g]F, now give

    E_(q+6)[clean F]=-K_(q+3)(Hcal_q+Scal_q T_q)F.             (15)

The separate clean increment with leading B H_(q+3) contributes
K_(q+3)T_(q+3)B. Thus both clean responses, their signs, the q=3
endpoint, and the complement normalization in the exposed note are
confirmed. No correction to its formulas (1)--(20) was found at this
scope. They do not yet describe cancellation on all older columns.

## 3. The two actual rows and exactly what their transform cancels

Fix the actual coefficients below q. Continue them by (1)--(4), with
A_q=A_(q+3)=0, through degree q+4; call this list barV. In particular
barV_q=W_q need not vanish. Define

    R_q^0=E_(q+3)[barV], C_q^old=E_(q+6)[barV].               (16)

An entirely explicit full-list form of the second quantity is

    C_q^old=b_(2,q+6)[barV]-sigma_q b_(1,q+6)[barV]
      +D_(q+6)[J barV_(q+4)
       +sum_{h=1}^{q+4}(h+1)kappa^h X^hL barV_(q+4-h)],
    D_dF=(I_dF)(v2)-cos(d alpha)(I_dF)(v1).                  (17)

All terms of barV are computed by (1)--(3); this is a finite expression
in actual lower coefficients, not independently prescribed forcing.
Adding (15) and the independent next-amplitude response gives

    K_q T_q A_q+R_q^0=0,
    K_(q+3)[T_(q+3)A_(q+3)
                    -(Hcal_q+Scal_q T_q)A_q]+C_q^old=0.     (18)

In particular the normalized equations, with the 1/q factor retained,
are

    T_q A_q=-R_q^0/K_q,
    T_(q+3)A_(q+3)=Hcal_q A_q
                       -Scal_q R_q^0/K_q-C_q^old/K_(q+3).   (19)

Let Delta_q=6kappa^2b(q+3)=T_(q+3)-T_q and
Atilde_(q+3)=A_(q+3)-Scal_q A_q. Since

    T_(q+3)Scal_q=Scal_q T_q+[L,Scal_q]+Delta_q Scal_q,

the WHOLE term -Scal_q R_q^0/K_q, with every older source inside it,
cancels. The exact remaining equation is

    T_(q+3)Atilde_(q+3)=Pcal_q A_q-C_q^old/K_(q+3),
    Pcal_q=Hcal_q-[L,Scal_q]-Delta_q Scal_q.                 (20)

For explicit coefficients write

    Scal_q=-a_q L+s_q I-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    gamma_q=4c_q/(q+1),
    s_q=3a1 q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
     -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)]. (21)

Then

    Pcal_q=a_q Delta_q L+(f_q-Delta_q s_q)I
       +(c_q+gamma_q)[L,g]
       +gamma_q[Delta_q-(k^2+lambda_q)]g.                    (22)

Its coefficient of partial_theta^2 is exactly

    9kappa^5 b q(q+7)/[8(q+1)(q+2)] ->9kappa^5 b/8.          (23)

Equation (23) is correct as an operator on the displayed new amplitude.
It is not yet the principal operator of a fully reduced older state.
The next sections expand that state rather than setting (17) to zero.

## 4. Every older harmonic column, with its actual coefficient

For each p in3N define U_(d,p) as follows: it is zero for d<p,
U_(p,p)F=F H_p, and for d>p it is continued by (1)--(4), setting all
later resonant harmonic amplitudes to zero while RETAINING their
residuals. This is a definition by a finite matrix of differential
operators at each cutoff. It uses no division by a Fourier multiplier.
Since I has no pure monomials, the resonant convention is exactly the
same as that of the actual A_d. Induction on degree gives the identity

    V_d=sum_{p in3N,p<=d} U_(d,p)A_p.                        (24)

For r,p in3N with p<=r put M_(r,p)=E_(r+3)[U_(.,p)]. Then

    M_(r,r)=K_r T_r,
    M_(r,r-3)=-K_r(Hcal_(r-3)+Scal_(r-3)T_(r-3)),
    R_q^0=sum_{p<q}M_(q,p)A_p,
    C_q^old=sum_{p<q}M_(q+3,p)A_p.                          (25)

These are identities in the ACTUAL amplitudes. In particular the
nearest inherited column p=q-3 is not an arbitrary H_(q-3) load.
It obeys K_pT_pA_p=-R_p^0 with every still earlier column present.
Equations (24)--(25) also retain every later periodic kernel parameter.
Linearity is used to compute coefficients of a state, not to declare
those coefficients independently compatible fields.

When q=3 the older sums are empty, since all degrees below3 vanish.
For q>=6, put p=q-3; the previously unexpanded coefficient in (25) is

    M_(p+6,p)=sigma_p Ncal_p.                               (26)

The following complete finite formulas specify Ncal_p and exhibit its
first surviving parts. They apply for every p in3N, including p=3.

Let B_0,...,B_4 be (6)--(7) with q=p. Define, for any polynomial P,

    e_i(P)=P(vi), d_i^j(P)=(partial_wi^j P)(vi).

The next needed particular polynomials and boundary values are

    P5=I[-J B3-2kappa XL B2-4kappa^3 X^3 L B0],
    b_i5=-a_i d_i^1(B2),
    B5=P5+(b_15-e1(P5))C_(p+5)
           +[b_25-e2(P5)-cos((p+5)alpha)(b_15-e1(P5))]
                                                   H_(p+5)/sin((p+5)alpha),

    P6=I[-J B4-2kappa XL B3-3kappa^2 X^2 L B2
                                             -5kappa^4 X^4 L B0],
    b_i6=-a_i d_i^1(B3)-g_i d_i^1(B2),
    B6=P6+(b_16-e1(P6))C_(p+6),

    P7=I[-J B5-2kappa XL B4-3kappa^2 X^2 L B3
                         -4kappa^3 X^3 L B2-6kappa^5 X^5 L B0],
    b_i7=-a_i d_i^1(B4)-g_i d_i^1(B3),
    B7=P7+(b_17-e1(P7))C_(p+7)
           +[b_27-e2(P7)-cos((p+7)alpha)(b_17-e1(P7))]
                                                   H_(p+7)/sin((p+7)alpha). (27)

The subscripts on I are the output degrees p+5,p+6,p+7. The omitted
repeated-displacement terms in b_i6,b_i7 are exactly zero:
d_i^2(H_p)=0 and B1=0. No resonant residual was imposed when defining B6.
Now set

    F9=-J B7-2kappa XL B6-3kappa^2 X^2 L B5
       -4kappa^3 X^3 L B4-5kappa^4 X^4 L B3
       -6kappa^5 X^5 L B2-8kappa^7 X^7 L B0,
    b_i9=-a_i d_i^1(B6)-g_i d_i^1(B5)
          -a_i^2 d_i^2(B3)/2-a_i g_i d_i^2(B2)
          -a_i^3 d_i^3(B0)/6,
    sigma_p Ncal_p F=b_29-eta sigma_p b_19
                       -(I_(p+9)F9)(v2)+eta sigma_p(I_(p+9)F9)(v1). (28)

The factor is cos((p+9)alpha)=eta sigma_p, not sigma_p. In contrast,
cos((q+6)alpha)=sigma_q=eta sigma_p when q=p+3; the conventions agree.
The source (28) keeps curvature indices 0,1,2,3,4,5,7; index6 multiplies
B1=0. The boundary terms exhaust one displacement, two displacements
and three displacements. Two fifth displacements multiply B1=0. Thus
(27)--(28), combined with (6)--(7), are a complete explicit expansion
of the nearest actual inherited column, including all older radial and
harmonic contributions of that column. There is no unspecified source.

Further scalar expansion, direct principal-term proofs, the complete
compatible-state elimination, and finite reconstruction estimates are
continued in Parts B and C of this same proof.

# Part B. Complete scalar coefficient table

Here p is a positive multiple of three, t=k^2, P_j=p+j, and

    W=P1 P2 P3 P4 P5 P7 P8,
    R=P1 P2 P4 P5 P7 P8=W/P3,
    Z=P1 P2 P3 P7 P8,
    D=a2-eta a1, zeta=sqrt(3)/2, eta^2=1.

Multiplication by g is denoted by the letter g inside an operator word;
the rightmost letter acts first. Thus LgL means F -> L(g LF), and
L^2g means F -> L^2(gF). The NORMALIZED ninth residual is

    Ncal_p=B_p(L)+m20 L^2g+m11 LgL+m02 gL^2
                         +m10 Lg+m01 gL+m00 g,
    B_p(xi)=beta4 xi^4+beta3 xi^3+beta2 xi^2+beta1 xi+beta0.   (C1)

Its actual contribution is sigma_p Ncal_p A_p, with
sigma_p=cos(p alpha). The absence of g^2 follows from degree counting:
two fifth displacements cost eight degrees and can only act on B1=0
at relative degree9; no PDE step costs one degree. No term is deleted
using compatibility.

The six variable-wall coefficients are

    m20=-3eta kappa p/[32 P5 P7 P8],
    m11=-eta kappa p(3p+5)/[64 P1 P2 P8],
    m02=eta kappa p/[16 P1 P2],

    m10=eta kappa p[kappa^2 P4 P11-3t]/[32 P5 P7 P8]
                        +zeta p P4(2a1+eta a2)/[2P5 P8],

    m01=-eta kappa^3 p(p-2)P5/[32 P1 P2 P4]
          +eta kappa t p(p+27)/[64 P1 P2 P8]
          +zeta a1 p(p-5)P5/[6P1 P4]-eta zeta a2 pP5/[6P1],

    m00=zeta p t a1(p^4+19p^3+69p^2-181p-904)/[6P1 P4 P5 P8]
             -eta zeta p t a2(p^3+15p^2+90p+188)/[6P1 P5 P8]. (C2)

The background coefficients are the following. The long numerators
listed below are only scalar polynomials, not additional operators.

    beta4=-zeta kappa p(p^2+6p+11)/(3072 W),

    beta3=zeta kappa^3 p(3p^3+68p^2+540p+1045)/(1536 W)
                            +3t beta4+pD(p^2+11)/(384 Z),

    beta2=-zeta kappa^5 p(p^4+39p^3+337p^2+465p-626)/(512 W)
       +zeta kappa^3 t p(5p^2+93p+226)/(512 W)
       +kappa^2 p(eta a1 F21-a2 F22)/(768 W)
                            +3t^2 beta4+pDt(p^2+11)/(128 Z),

    beta1=zeta kappa^7 p(p^4+18p^3+67p^2-126p+328)/(512 R)
       -3zeta kappa^5 t p(p^2+9p-1)/(256 R)
       +eta kappa^4 a1 p F11/(128 W)
       -kappa^4 a2 pP7(p^3+18p^2+79p+82)/(128 P1 P2 P3 P4 P5)
       +9zeta kappa^3 t^2 p/(512 R)
       +kappa^2 t p(eta a1 F12-a2 F13)/(128 W)+t^3 beta4
       +eta zeta kappa a1 a2 p(p^2+9p+22)/(8P4 P5)
       -zeta kappa a2^2 pP3/(16P1)+pDt^2(p^2+11)/(128 Z),

    beta0=pDt^3(p^2+11)/(384 Z)
       +eta pP1 P8 a1^3/3-eta pP2 P3 a1 a2^2/2
                                          +p(p-2)(p-1)a2^3/6, (C3)

where

    F21=9p^5+11p^4+615p^3+13409p^2+61944p+79532,
    F22=9p^5+227p^4+2253p^3+9953p^2+16134p-64,
    F11=p^6-227p^5-4971p^4-38969p^3-139710p^2-227492p-132088,
    F12=p^4+249p^3+2821p^2+10299p+11830,
    F13=p^4+42p^3+337p^2+732p-104.                          (C4)

The same finite calculation can be verified without Cartesian expansion
or software. In (27)--(28) use, for h=p+e and r>=0,

    I(T^r H_h)=T^(r+1)H_h/[4(r+1)(h+r+1)],
    I(T^r C_h)=T^(r+1)C_h/[4(r+1)(h+r+1)],

    d_i^m(T^r H_h)
       =m! sum_{j=0}^{floor(m/2)} binom(r,j) binom(h,m-2j)
                           sin(h phi_i+(m-2j)pi/2),
    d_i^m(T^r C_h)
       =m! sum_{j=0}^{floor(m/2)} binom(r,j) binom(h,m-2j)
                           cos(h phi_i+(m-2j)pi/2),             (C5)

where phi1=0,phi2=alpha. The binomial in h is the finite falling
factorial polynomial. Formula (C5) follows by differentiating
(1+u^2)^r(1+iu)^h at u=0. The identities for 2XH_h and 2XC_h
then specify every operation in (27)--(28), and collecting the eleven
operator words gives (C2)--(C4). In particular, t appears only from
the scalar part of J; each L stays in its original position relative
to g throughout this collection.

For the lowest p endpoints, any negative h occurs only in an entire
polynomial T^rH_h or T^rC_h with r+h>=0. If h=-m<0 these mean

    T^r H_-m=-T^(r-m)H_m,
    T^r C_-m= T^(r-m)C_m.

Both inversion and (C5) agree with these polynomial identities. This
retains the p=3 endpoint and all its denominators; no negative-index
standalone harmonic is assumed.

Two short checks of the full collection are useful. Its full indicated
J^3 contribution is beta4 L J^3+pD(p^2+11)J^3/(384Z). At
kappa=t=0 the only degree-nine terms are three quartic displacements
of H_p and two quartic displacements of -p a1 C_(p+3), giving precisely
the three cubic wall terms in beta0. The principal terms and their
compatible-state reductions are proved in detail in the companion
Part C of this proof.

# Part C. Whole-state right reduction and reconstruction

## 1. Direct proof of the eighth-derivative inherited term

Set p=q-3. In the complete normalized ninth residual Ncal_p, the
coefficient of L^4 is

    beta4=-kappa zeta p(p^2+6p+11)
        /[3072(p+1)(p+2)(p+3)(p+4)(p+5)(p+7)(p+8)].          (29)

Here is a short derivation independent of any eigenvalue substitution.
To have four L factors at relative degree9, there must be four PDE
inversions, of total minimum cost8, and one additional curvature power.
No wall displacement can occur: even a quartic displacement costs three.
Thus only the first-order kappa perturbation of the straight-wall radial
chain can contribute. The zero-curvature chain is

    (-L)^a T^a H_p/[4^a a!(p+1)_a].                         (30)

In this angular principal calculation the scalar k^2 does not affect
L^4. At relative degree2a+1 the kappa part before the later H_(p+5)
and H_(p+7) wall corrections and their radial descendants are added is

    kappa(-L)^a[u_a T^a H_(p+1)+v_a T^(a+1)H_(p-1)].

Put u0=v0=0 and r_j=1/[4^j j!(p+1)_j]. Its exact recurrence is

    u_a=(u_(a-1)+r_(a-1))/[4a(p+a+1)],
    v_a=(v_(a-1)+r_(a-1))/[4(a+1)(p+a)].                   (31)

The values needed in the ray differences are

    u2=(2p+3)/[32(p+1)(p+2)(p+3)],
    v2=1/[32(p+1)(p+2)],
    u3=1/[128(p+1)(p+3)(p+4)],
    v3=1/[256(p+1)(p+2)(p+3)],
    u4-v4=p/[3072(p+1)(p+2)(p+3)(p+4)(p+5)].              (32)

The canonical resonant continuation at degree p+3 adds no H amplitude.
The nonresonant second-wall corrections at p+5 and p+7 are, respectively,
kappa(-L)^2 h5 H_(p+5) and kappa(-L)^3 h7 H_(p+7), with

    h5=p/[32(p+1)(p+2)(p+3)],
    h7=p/[256(p+1)(p+3)(p+4)(p+6)].                       (33)

For h7, the term h5 propagated once has ray sine -zeta, whereas
H_(p+1) and H_(p-1) have sines zeta and -zeta after division by sigma_p.
Hence h7=h5/[4(p+6)]-(u3-v3), which verifies (33).
At p+9 the required wall value has no L^4 part. Its particular ray
difference therefore contributes the negative of

    kappa zeta L^4[
       p/(3072(p+1)(p+2)(p+3)(p+4)(p+5))
       -h5/(32(p+6)(p+7))+h7/(4(p+8))].                    (34)

After multiplication by 3072 product_{j=1}^8(p+j), the numerator
inside the brackets is

    p[(p+6)(p+7)(p+8)-3(p+4)(p+5)(p+8)
                                      +3(p+2)(p+5)(p+7)]
      =p(p+6)(p^2+6p+11).

This proves (29), including every nonresonant harmonic correction.
It is nonzero for p>=3. Thus the transform in equation (20) of the first
file does NOT by itself remove the eighth angular derivative of the
nearest older amplitude. No independent-input instability is inferred.

## 2. Direct proof of all three highest fifth-wall words

The fifth-wall part starts with

    B4^g=-p gF H_(p+4)/(eta zeta).

The portions of B6 and B7 containing L(gF), before any compatibility
is used, are

    B6^(Lg)=p L(gF)T H_(p+4)/[4eta zeta(p+5)],
    B7^(Lg)=p kappa L(gF)/(eta zeta)*[
       T H_(p+5)/4(p+6)+T^2 H_(p+3)/8(p+5)
                                             +H_(p+7)/4(p+6)]. (35)

The last harmonic term is forced by the nonresonant second wall.
Insert (35) into -J B7-2kappa XL B6, apply I and take the ray difference.
The H_(p+3) term has zero sine, and the two remaining terms give

    m20=-3kappa p/[32eta(p+5)(p+7)(p+8)]                   (36)

as the coefficient of L^2g. Explicitly the scalar bracket before the
last sign is

    -(2p+11)/[32(p+5)(p+6)(p+7)]
                         +1/[16(p+6)(p+8)]
      =-3/[32(p+5)(p+7)(p+8)].

For LgL, only the p+7 required value -g d_2(B3) contributes at the
highest order under discussion. Its extra H_(p+7) coefficient is
-eta kappa p(3p+5)gLF/[16zeta(p+1)(p+2)]. Propagating it once by
-L and I, then taking minus the particular ray value, gives

    m11=-eta kappa p(3p+5)/[64(p+1)(p+2)(p+8)].             (37)

For gL^2, the relevant term is the required value -g d_2(B5).
Its scalar normal derivative is determined by (32)--(33):

    (p+1)u2+(p-1)v2+(p+5)h5=p/[8(p+1)(p+2)].

Since cos(alpha)=cos(5alpha)=-eta/2, the extra minus sign in the
required value yields

    m02=eta kappa p/[16(p+1)(p+2)].                        (38)

This verifies all angular-order-four fifth-wall words individually.
Their lower words, the background polynomial and all wall cubic
terms are explicitly retained in coefficients (C1)--(C4). There are
no higher words involving g at this degree because a fifth displacement
already consumes four of the nine available degrees.

## 3. Elimination on the WHOLE inherited compatible state

This step distinguishes a raw column from a state satisfying earlier
rows. All finite eliminations below use the actual full residuals.
There is no replacement T_pA_p=0 for a nonleading amplitude.

For each r in3N write its exact normalized row from (25) as

    T_r A_r=sum_{p<r} Braw_(r,p) A_p,
    Braw_(r,p)=-M_(r,p)/K_r.                               (39)

Every Braw is an explicitly specified finite differential operator,
using (1)--(4),(24). Its angular order is finite. Since
T_p=kappa^2 partial_theta^2+kappa^2/4-lambda_p has a nonzero constant
leading coefficient, any such operator P has a unique RIGHT division

    P=Q T_p+Rem_p(P), ord Rem_p(P)<=1.                     (40)

To construct the completely reduced row (39), process its amplitude
indices in decreasing order. At index p, divide its current operator
by T_p as in (40), retain the remainder on A_p, and replace Q T_pA_p
by Q times the ENTIRE already reduced row for A_p. Add these terms
to the strictly smaller indices. Each replacement lowers the index,
so this procedure terminates at every finite cutoff. It yields exact
operators Bred_(r,p), each of angular order at most one, such that

    T_r A_r=sum_{p<r} Bred_(r,p) A_p.                       (41)

This is a full elimination prescription, not an existence statement
about unspecified coefficients: start with (1)--(4),(24),(39), perform
polynomial right division by the printed constant operator T_p, and
add its quotient times all smaller-index entries of the previously
constructed rows. Equivalence follows by induction using the earlier
equations. Conversely, reversing these substitutions recovers (39).
No T_p inverse, spectral gap, kernel quotient or compatibility deletion
occurs. In particular every actual periodic zero mode is retained.

The high angular derivatives have therefore been eliminated from ALL
amplitudes on the right side of any fixed finite subsystem. This fact
alone gives no estimate for the coefficients of that subsystem as its
cutoff tends to infinity. Differentiation of variable coefficients in
Q times an earlier row creates higher derivatives of g.

The first nontrivial entries of this complete reduction are explicit:

    Bred_(p+3,p)=Hcal_p,
    Bred_(p+6,p+3)=Hcal_(p+3),
    Bred_(p+6,p)=Rem_p[-sigma_p Ncal_p/K_(p+6)
                                             +Scal_(p+3)Hcal_p]. (42)

These formulas hold for a general older compatible state. The quotient
in (42) is applied to the full row for A_p and contributes to every
still earlier amplitude, according to (40)--(41). Thus nothing has
been discarded when A_p is nonleading. If p is the actual least degree,
that earlier row is zero; only in this special case T_pA_p=0.

In particular, for the first three amplitudes of a GIVEN actual jet
whose least degree is p, the complete equations are

    T_p A_p=0,
    T_(p+3)A_(p+3)=Hcal_p A_p,
    T_(p+6)A_(p+6)=Hcal_(p+3)A_(p+3)+Bred_(p+6,p)A_p.

All periodic kernels of the second and third equations are retained.
The second amplitude is inhomogeneous even in this simplest actual
state. For a general q, (41) adds every still earlier actual amplitude;
the displayed three-row specialization is not substituted for that
general state and is not an assertion that a new seed exists.

For an explicit evaluation of (42), put nu_p=lambda_p/kappa^2-1/4 and
write Dtheta=partial_theta. The remainders needed for (C1) are

    Rem_p(L^j)=lambda_p^j,
    Rem_p(Lg)=lambda_p g+kappa^2 g''+2kappa^2 g' Dtheta,
    Rem_p(gL)=lambda_p g,
    Rem_p(gL^2)=lambda_p^2 g,
    Rem_p(LgL)=lambda_p^2 g+lambda_p kappa^2 g''
                                        +2lambda_p kappa^2 g' Dtheta,
    Rem_p(L^2g)=lambda_p^2 g+(6lambda_p kappa^2-kappa^4)g''
            +kappa^4 g''''+(4lambda_p kappa^2 g'+4kappa^4 g''')Dtheta.
                                                                    (43)

For the last identity expand L^2(gF) and use F''=nu_p F ONLY to compute
the algebraic remainder in (40). The missing quotient is then restored
through the full earlier row; this is not a homogeneous assumption.

Let h0=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g and
h1=2c_p kappa^2 g', so Hcal_p=h0+h1 Dtheta. With q=p+3, the other
remainder in (42) is

    Rem_p(Scal_q Hcal_p)=
      [(s_q-a_q lambda_p-gamma_q g)h0
                            -a_q kappa^2(h0''+2nu_p h1')]
     +[(s_q-a_q lambda_p-gamma_q g)h1
                            -a_q kappa^2(2h0'+h1'')]Dtheta.          (44)

Equations (C1)--(C4),(43)--(44) give the entire nearest inherited reduced
operator, including g^2 and gg' terms introduced by elimination, not
merely its principal coefficient. Equations (39)--(41) prescribe all
earlier entries and keep their actual sources.

## 4. The first surviving geometry-jet coefficient and reconstruction

In the transformed row (20), the contribution -C_q^old/K_(q+3) from
p=q-3 has, after its right division by T_p, the coefficient

    beta_tilde=3kappa^4 p/[4eta zeta(p+5)(p+6)]              (45)

on (g''''+4g'''Dtheta)A_p. It is obtained from (36) using

    K_(p+6)=sigma_p kappa zeta(p+6)/[8(p+7)(p+8)].

Other words in (C1) have at most two derivatives of g. If desired,
the remaining second derivative of A_q in Pcal_qA_q can also be
eliminated using its ENTIRE earlier row (41). This adds Hcal_pA_p
multiplied by a_q Delta_q to the nearest column, hence at most g'';
it does not change (45).

But the physical amplitude is A_(q+3)=Atilde_(q+3)+Scal_q A_q. In the
fully reduced physical row (42), the extra term Scal_q Hcal_p restores
the contribution -a_q c_p kappa^4(g''''+4g'''Dtheta)A_p. As

    a_(p+3)c_p=3p(p+10)/[8eta zeta(p+5)(p+6)],

the net coefficient for the ACTUAL amplitude A_(p+6) is

    beta_phys=-3kappa^4 p(p+8)/[8eta zeta(p+5)(p+6)]
                    ->-3kappa^4/(8eta zeta).               (46)

This nonzero coefficient is a concrete remaining part of the actual
earlier compatible state. It does not vanish under the previous
compatibility equation. For a nonleading p, all quotient contributions
go to smaller-index actual amplitudes; they cannot change the displayed
coefficient of A_p in the reduced triangular matrix. They may of course
cancel its VALUE for a particular field. No universal nonvanishing of
the total residual is asserted.

For g=epsilon cos(r theta), g''''=r^4g and g'''=-r^2g'. One must combine
(46) with all the other g and g' terms in (43)--(44). A nonzero
coefficient of a formal g jet does not by itself prove a nonzero Fourier
response at any special r or field. No arithmetic or root instance is
needed here.

## 5. Actual compatible background: two further high-degree cancellations

The scalar background also changes substantially when actual earlier
compatibility is kept. Define the exact rational functions

    Cnorm_p=-8(p+7)(p+8) B_p(lambda_p)
                                     /[kappa zeta(p+6)],
    Gphys_p=Cnorm_p+(s_(p+3)-a_(p+3)lambda_p)f_p.             (47)

The second is the g-independent coefficient of A_p in (42). Formulas
(C3)--(C4) are a complete closed expression for both functions.
They use D=-kappa^3 zeta b/8 and lambda_p=-kappa^2b(p+1)(p+2).

There is a particularly transparent cancellation in the highest
background words. Put cD=pD(p^2+11)/(384Z), with W,Z as in the coefficient
file. The part beta4 L J^3+cD J^3, evaluated on the right remainder, is

    (beta4 lambda_p+cD)(k^2+lambda_p)^3,
    beta4 lambda_p+cD=-3zeta kappa^3 b p(3p+11)/(512W).      (48)

To verify (48), multiply by 3072W/(zeta kappa^3 bp). The numerator is

    (p^2+6p+11)(p+1)(p+2)-(p^2+11)(p+4)(p+5)
        =-18(3p+11).

Thus a raw normalized O(p^5) term from L^4 does not survive on the
earlier compatible amplitude. This entire pair is only O(p^2) after
normalization. The remaining raw O(p^3) terms in B_p(lambda_p), which
would produce normalized p^4 growth, have the following coefficients:

    kappa^3 L^3 background:                 4D^3/3,
    kappa^2 (linear wall) L^2 background: -D^3,
    (quadratic wall) L plus cubic wall:   -D^3/3.

Their sum is zero. These coefficients follow from the leading
numerators of (C3); for the last entry the respective contributions
are D(a1^2-D^2)/2 and (D^3-3a1^2D)/6. This checks the second
cancellation on the WHOLE background at this inherited column.

The first remaining normalized coefficient, obtained from the next
terms of those same explicit rational expressions, is

    [p^2]B_p(lambda_p)=-6Da1^2-30eta a1D^2-2D^3
                                             -3kappa^3D^2/(16zeta).

Here [p^2] denotes the coefficient in the polynomial part at infinity;
the p^4 and p^3 coefficients have just canceled. Multiplying by
-8(p+7)(p+8)/[kappa zeta(p+6)] and using D=-kappa^3 zeta b/8 gives

    Cnorm_p=-3b kappa^2/128 *
       [256a1^2-160eta zeta a1 b kappa^3+b(b-1)kappa^6]p^3
                                                          +O(p^2),
    f_p=b kappa^2[kappa^3(b-1)/8-20eta zeta a1]p^2+O(p),
    s_(p+3)-a_(p+3)lambda_p=3kappa^3 b p/16+O(1).          (49)

The last two terms in the square bracket cancel against the leading
product in (47). The complete physical row therefore has

    Gphys_p=-6a1^2 b kappa^2 p^3+O(p^2).                   (50)

This is a nonzero cubic growth coefficient whenever a1!=0. It is an
exact coefficient statement about the reduced triangular system,
not a divergence estimate. Further correlations with A_(p+3), and
all older amplitudes, still enter the actual row.

For completeness, the next coefficient, including the case a1=0, is

    [p^2]Gphys_p=-b kappa^2/128 *[
       45824a1^2+2eta zeta a1 kappa^3(1600b+1744)
                                 +kappa^6 b(18b^2+b-62)]. (51)

In particular when a1=0 it is -b^2 kappa^8(18b^2+b-62)/128. If this
also vanishes, the exact expression (47), not an assumed generic
coefficient, must be used. No special parameter search is made.
All asymptotic constants here hold with k,kappa,a1,b fixed; they do
not claim uniformity in geometry.

## 6. Finite reconstruction estimates in the actual coefficient norm

Use the Fourier l1 norm for the scalar amplitudes, and the sum of its
values over z,w monomial coefficients for a homogeneous polynomial.
In this norm H_d,C_d,T^aH_d,T^aC_d have norm one whenever the displayed
entire polynomial is nonzero, and multiplication by X has norm at most
one. For an amplitude F supported in |ell|<=M put

    Lambda_M=kappa^2(M^2+1/4), J_M=k^2+Lambda_M.

Equations (6)--(7) give the explicit finite bounds

    ||B0||<=||F||,
    ||B2||<=J_M||F||/[4(q+1)],
    ||B3||<=[kappa Lambda_M(1/4(q+2)+1/8(q+1))+q|a1|]||F||,
    ||B4||<=[J_M^2/[32(q+1)(q+2)]
       +3kappa^2 Lambda_M(1/16(q+3)+1/16(q+2)+1/48(q+1))
       +kappa^2 q Lambda_M/[8(q+1)(q+3)]
                                      +q||g||/zeta]||F||. (52)

The fractions 1/4(q+2) etc in this display mean 1/[4(q+2)].
Every barV term, the actual A_(q+3)H_(q+3), and the later independent
harmonic coefficients must be added back. In particular

    V_q=barV_q+A_q H_q,
    V_(q+1)=barV_(q+1),
    V_(q+2)=barV_(q+2)+B2[A_q],
    V_(q+3)=barV_(q+3)+B3[A_q]+A_(q+3)H_(q+3),
    V_(q+4)=barV_(q+4)+B4[A_q].                             (53)

The subsequent two coefficients are reconstructed by the SAME full
recurrence, with the clean p+3 response and the new A_(q+6)H_(q+6)
retained; equivalently use the exact finite sum (24). There is no
projection of actual polynomials or slices in this reconstruction.
If the original physical chart coefficient is U rather than its
conjugate V, its finite jet reconstruction is also explicit:

    U_d=sum_{j=0}^d binom(2j,j)(kappa X)^j V_(d-j)/4^j,
    ||U_d||<=sum_{j=0}^d kappa^j ||V_(d-j)||.

This follows by the Taylor coefficients of (1-kappa X)^(-1/2). It is
a finite identity and does not assert convergence of the whole V jet.

The transformed amplitude obeys only

    ||A_(q+3)||<=||Atilde_(q+3)||
          +[a_q Lambda_M+|s_q|+|gamma_q| ||g||]||A_q||.     (54)

For M<=Cq and fixed geometry the bracket is O(q), with
a_q~3kappa/(16q). Hence (54) is not a uniform-in-q equivalence of
states. On an angular Fourier strip of width tau, a loss h>0 gives
instead

    ||Scal_q A||_(tau-h)
      <=[a_q kappa^2(1/4+4h^(-2))+|s_q|
                              +|gamma_q| ||g||_tau]||A||_tau. (55)

This follows from |ell|^2 exp(-h|ell|)<=4h^(-2). Iterating fixed strip
losses indefinitely is not authorized by this finite estimate.

The complete nearest older column also has a directly usable finite
bound. If g is supported in |ell|<=r, then

    ||Ncal_p A|| <= [sum_{j=0}^4 |beta_j| Lambda_M^j
       +||g|| sum_{i+j<=2}|m_ij| Lambda_(M+r)^i Lambda_M^j]||A||, (56)

where only the six pairs in (C2) occur. Division by |K_(p+6)| costs
8(p+7)(p+8)/[kappa zeta(p+6)]. For general smooth g, the same finite
statement uses the corresponding finitely many Fourier derivative
norms. Older columns are summed with their actual amplitudes as in
(25); no bound on their total size has been supplied here.

For the cosine model, bandwidth O(d) for the finite actual coefficient
state does not itself require the strict-slope condition. To see this,
retain all possible seed indices s in3N with mu(s)^2=1/4+b(s+1)(s+2)
an integer square. At degree d the support is contained in the union
of intervals

    |ell|<=mu(s)+r floor((d-s)/3), s<=d.                    (57)

This follows by the same degree bookkeeping as the accepted recurrence:
a wall term with h displacements, u fifth factors, comes from degree
j=d-3h-u and shifts frequency by at most ur. Its total excess is
bounded by floor((d-s)/3), since u-h-ceil(u/3)<=0. In the delayed
compatibility row d=l+3, every displacement has h>=1, and when u>=1
the same difference is at most -1; the quartic u=0 case also saves
one block. PDE terms have degree at most l+1 and no shift. The new
kernel of T_l has only the frequencies +/-mu(l), which are added as
new indices s=l, not deleted. Fourier coefficients outside the finite
forcing and this kernel are zero by the actual equation T_lA_l=forcing.
Thus induction proves (57), whenever that finite compatible jet exists.
For a truncated jet this assertion requires its relevant delayed
compatibility rows through degree d+3, not merely its wall equations
through d; a free A_d before that delayed row can be any smooth function.
Since mu(s)<=sqrt(b)(s+3/2)+sqrt(max(1-b,0))/2, the right side is
at most max(sqrt(b),r/3)d+O(1). This provides the frequency scale used
in (54), not a bound on the amplitudes and not a convergence theorem.

The exact radial chain with J restored is

    sum_{a>=0}(-1)^a J^a F T^aH_p/[4^a a!(p+1)_a].         (58)

The denominators in (30),(52),(58) retain both radial exponents. Equation
(58) solves only the Delta_perp+J part. Full curvature, every wall
composition and all free kernels remain in (1)--(4); no Goursat or
arbitrary-input G estimate has been substituted for them.

# Part D0. The complete first-row coefficient norm

Fix an existing origin(q,sigma). Write d_i=q+3i and use the centered
Fourier norm ||F||_(tau,center)=sum_ell|Fhat(ell)|
exp(tau|ell-sigma mu(q)|). In this part K_(i+1,i) denotes the
cone-restricted operator T_(d_(i+1))^(-1) Hcal_(d_i).
The accepted c3b12ad171482057 cone gap is at least
3kappa^2 delta sqrt(b)(i+1)(d_(i+1)+1), as in statement(20).

## 4. A coefficient estimate that closes on the first-neighbor strip

Write Hcal_p=f_p+c_p[L,g]-gamma_p(k^2+lambda_p)g,
lambda_p=-kappa^2b(p+1)(p+2),
c_p=2p(p+4)/[kappa eta zeta(p+3)], gamma_p=4c_p/(p+1).
In this exact model the constant term of R_p(xi) is zero, so the full
background satisfies f_p=lambda_p s_p, where

    s_p=3a1 p(5p^2+30p+37)/[eta zeta(p+3)(p+1)(p+2)]
       -kappa p{3k^2+kappa^2[(b-1)p^2+(18b-6)p+29b+7]}
                                 /[8(p+3)(p+1)(p+2)].

This identity follows by R_p(lambda)=lambda(r2_p lambda+r1_p);
it is not a homogeneous equation for a later amplitude. For p>=3 set

    S_*=27|a1|/zeta+(kappa/8)[k^2/3+kappa^2(
                  |b-1|+|18b-6|/3+(29b+7)/9)],
    M_b=sqrt(5b/4+1/64), E=|epsilon|exp(tau' r),
    H_*=(5/4)kappa^2 b S_*
       +(2kappa E/zeta)(r^2/4+2r M_b)
       +(8E/(kappa zeta))(k^2/16+5kappa^2 b/4),
    C1=H_*/[3kappa^2 delta sqrt(b)].

The elementary inequalities used here are

    |s_p|<=S_*, |c_p|<=2(p+1)/(kappa zeta),
    |gamma_p|<=8/(kappa zeta), mu(p)<=M_b(p+1).

For the first bound, (5p^2+30p+37)/[(p+1)(p+2)]<=9 for p>=3;
the remaining terms follow from p/(p+3)<=1 and p>=3.
In the Fourier norm centered at the seed frequency, multiplication by
g costs E. The full commutator costs
kappa^2 E[r^2+2r M_b(p+1)]. Consequently

    ||Hcal_p F||_(tau',center)<=H_*(p+1)^2||F||_(tau',center). (12)

This includes f_p and ALL fifth-wall terms. By that cone gap, the first-neighbor
edge p=d_i to d_(i+1) obeys

    ||K_(i+1,i)||<=C1(q+3i+1)/(i+1).                    (13)

Retaining this strip alone in the positive path sum gives coefficients
bounded by

    (3C1)^j ((q+1)/3)_j/j!.

Its radius-weighted sum is therefore at most

    (1-3C1 rho^3)^(-(q+1)/3), 3C1 rho^3<1.            (14)

This is exponential in q, so a fixed input-radius/strip margin can
absorb it. It proves that the familiar O(q) first transfer is NOT by
itself an obstruction: the origin-dependent j denominator is essential.
Equation (14) estimates a component of the full path sum. It is not
asserted for the complete system after omitting the other strips.

# Part D. The complete next cosine row

Use the notation of Parts A--C, p in3N, g=epsilon cos(r theta), and write
lambda=lambda_p, J=k^2+lambda, nu=lambda/kappa^2-1/4.
The input to the reduced operator is exp(iell theta); ell is NOT
replaced by +/-mu(p). Right division, not a homogeneous assumption,
has already reduced the amplitude derivative order to one.

Let zeta=sin(alpha), eta=cos(3alpha), P_j=p+j and

    c_p=2pP4/(kappa eta zeta P3), gamma_p=4c_p/P1,
    a_u=3kappa u(u+7)/[16(u+1)(u+2)(u+3)],
    f_p=lambda_p s_p.

The complete s_p is printed in the first-row estimate in Part D0 of this proof. Define the six
coefficients, with a2=eta a1-kappa^3 zeta b/8,

    m20=-3eta kappa p/(32P5 P7 P8),
    m11=-eta kappa p(3p+5)/(64P1 P2 P8),
    m02= eta kappa p/(16P1 P2),

    m10=eta kappa p[kappa^2 P4 P11-3k^2]/(32P5 P7 P8)
                       +zeta pP4(2a1+eta a2)/(2P5 P8),

    m01=-eta kappa^3 p(p-2)P5/(32P1 P2 P4)
       +eta kappa k^2p(p+27)/(64P1 P2 P8)
       +zeta a1p(p-5)P5/(6P1 P4)-eta zeta a2pP5/(6P1),

    m00=zeta p k^2a1(p^4+19p^3+69p^2-181p-904)/(6P1 P4 P5 P8)
       -eta zeta p k^2a2(p^3+15p^2+90p+188)/(6P1 P5 P8).       (C1)

They multiply L^2g,LgL,gL^2,Lg,gL,g respectively in the full Ncal_p.
The background B_p(lambda) is the polynomial in Part B(C3)--(C4),
and its exact finite extractor is Part A(27)--(28).

## Five exact Fourier shifts

Write Bred_(p+6,p) exp(iell theta)
=sum_(h=-2)^2 Z_(p,h)(ell) exp(i(ell+hr)theta).

The zero shift is

    Z_(p,0)(ell)=Gphys_p+
       8epsilon^2 pP7/(zeta^2 P6)
          [r^2+4k^2/(kappa^2P1)-4bP2],                         (C2)

where Gphys_p is the full rational expression in Part C(47).
There is no ell term in (C2). The two quadratic shifts are

    Z_(p,+/-2)(ell)=4epsilon^2 pP7/(zeta^2 P6)
         [r^2+4k^2/(kappa^2P1)-4bP2+/-2r ell].                 (C3)

For h=+/-1 put s=hr and define

    U_s=lambda-kappa^2s^2-2kappa^2s ell,
    W_s=lambda^2-(6lambda kappa^2-kappa^4)s^2+kappa^4s^4
                                +(-4lambda kappa^2s+4kappa^4s^3)ell,
    N_s=m20 W_s+(m11 lambda+m10)U_s
                                   +m02 lambda^2+m01 lambda+m00,
    u_s=-c_p kappa^2s^2-gamma_p J,
    v_s=2i c_p kappa^2s,
    S_s=(s_(p+3)-a_(p+3)lambda)(u_s+iell v_s)
      -a_(p+3)kappa^2[-s^2u_s+2i nu s v_s
                                  +iell(2i s u_s-s^2v_s)]
      -gamma_(p+3)f_p.

Then the complete linear shifts are

    Z_(p,h)(ell)=(epsilon/2)
          [-8P7 P8 N_s/(kappa zeta P6)+S_s], h=+/-1.           (C4)

These formulas preserve all six noncommuting words. To derive them,
apply the explicit right remainders

    Rem_p(Lg) -> U_s,
    Rem_p(LgL) -> lambda U_s,
    Rem_p(L^2g) -> W_s,
    Rem_p(gL) -> lambda, Rem_p(gL^2) -> lambda^2

to exp(iell theta), after stripping off the factor epsilon/2 and the
frequency shift. For Scal_(p+3) Hcal_p use h0+h1 d_theta and its
complete right-remainder formula(44). On the linear shift its two
coefficient functions become u_s exp(is theta), v_s exp(is theta),
which gives S_s. The term -gamma_(p+3) f_p is retained. The only
quadratic part is -gamma_(p+3)g Hcal_p^g; expanding g^2 and gg' gives
(C2)--(C3). Thus no g'', g''', g'''' or g^2 term has been omitted.

## A full-row norm with a singled-out cubic scalar term

Write Z_(p,h)(ell)=u_h(p)+ell v_h(p). Let D6(p)=P1 P2 P3 P4 P5 P6.
The exact expressions above have the following degree properties:

    D6[p] [u_0(p)+6a1^2 b kappa^2p^3] has degree <=8,
    v_0=0,
    D6[p] u_h(p) has degree <=8 and D6[p] v_h(p) degree <=7
                                               for h=+/-1,+/-2. (C5)

Here D6[p] means multiplication by D6(p). This is a statement about
explicit scalar polynomials, after a2 has its actual value. A compact
check of the highest surviving powers is the following table. For
h=+/-1 or +/-2 the two columns are [p^2]u_h and [p]v_h, respectively:

    h=+/-1:
      b epsilon kappa[2544a1-eta sqrt(3)kappa^3(39b+12r^2-14)]/24,
      -h epsilon kappa r[336a1-25eta sqrt(3)b kappa^3]/12;

    h=+/-2:
      -16b epsilon^2/zeta^2,
       4h epsilon^2r/zeta^2.                                (C6)

For h=0, the cubic coefficient is -6a1^2 b kappa^2, and its quadratic
coefficient is

    -b kappa^2[45824a1^2+2eta zeta a1 kappa^3(1600b+1744)
                         +kappa^6 b(18b^2+b-62)]/128
                         -32epsilon^2b/zeta^2.               (C7)

For checking (C5) without an asymptotic convention: multiply (C4) by
D6, insert (C1), lambda=-kappa^2bP1P2, and the printed s_p. Every
denominator in p cancels. The coefficients above degree8 in its
ell-constant part and degree7 in its ell-linear part are zero; the
top remaining coefficients are (C6). For h=0 this cancellation is
the background computation(48)--(51) plus the exact polynomial(C2).
For h=+/-2 it follows directly by multiplying(C3). These finite
polynomial identities, together with the full formulas(C1)--(C4),
specify the coefficient identities in written form for both eta signs.

Let U_h and V_h be the sums of absolute coefficients of the polynomials
in (C5), with the cubic scalar subtracted for h=0. These are explicit
finite constants in the fixed geometry, r,epsilon,k,kappa. Put

    M_b=sqrt(5b/4+1/64),
    B2=sum_(h=-2)^2 exp(tau'|h|r)[U_h+M_b V_h].              (C8)

Because D6(p)>=p^6 for p>=1, the constant and ell-linear remainders
are bounded by U_h p^2 and V_h p. For |ell|<=mu(p)<=M_b(p+1), this
gives the full operator estimate

    ||[Bred_(p+6,p)+6a1^2 b kappa^2p^3 I]F||_(tau',center)
           <=B2(p+1)^2||F||_(tau',center).                 (C9)

All FIVE shifts are included. This singles out the exact cubic scalar
family responsible for the absolute-path obstruction; it does not
claim that family is a lower bound on actual solutions.

When a1=0, define C2=B2/[3kappa^2 delta sqrt(b)] and use C1 from
Part D0. The positive path sum retaining the h=1 and h=2
INHERITED-DEGREE strips then has generating majorant

    exp{(q+1) integral_0^z
             (C1+C2t)/(1-3C1t-3C2t^2) dt},
                 3(C1 z+C2 z^2)<1.                       (C10)

The integral identity follows by multiplying the exact positive
recurrence by z^j: zU'=(C1z+C2z^2)[(q+1)U+3zU']. This yields an
exponential-in-q estimate for those two strips with the full cosine
model. It says nothing yet about degree gaps >=9 or reconstruction
of nonresonant pure coefficients. The uniform full canonical column
bound remains unproved even in this subcase.

# Part E. Correlated older loads and retained residual coordinates

For q a positive multiple of three, use L=kappa^2(d_theta^2+1/4),
lambda_q=-kappa^2 b(q+1)(q+2), T_q=L-lambda_q,
sigma_q=cos(q alpha), eta=cos(3alpha), zeta=sin(alpha), and

    K_q=sigma_q kappa zeta q/[8(q+1)(q+2)],
    Delta_q=lambda_q-lambda_(q+3)=6kappa^2 b(q+3),
    S_q=-a_q L+s_q-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    H_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g.

Here a_q is an operator coefficient and is unrelated to the constant
first-wall coefficient a1. The scalar s_q and f_q are the complete
finite-algebra expressions. R=R_q^0 and C=C_q^old are the exact residuals of
the same inherited state, not separately chosen loads. Write A=A_q,
B=A_(q+3), K=K_q, K+=K_(q+3). The two complete rows are

    T_q A=-R/K,
    T_(q+3)B=H_q A-S_q R/K-C/K+.

These include the entire earlier radial, harmonic, curvature and wall
composition state through the finite source extractor. For q=3 that
earlier sum is empty; for later q it is not replaced by zero.

## Reusing the actual first row

The prior transform Btilde=B-S_q A gives

    T_(q+3)Btilde=
      [a_q Delta_q L+(f_q-Delta_q s_q)
       +(c_q+gamma_q)[L,g]
       +gamma_q(Delta_q-k^2-lambda_q)g]A-C/K+.

Substitute the ACTUAL equation LA=lambda_q A-R/K. The result is

    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K+,

    Chat=C+beta_q R,
    beta_q=(K+/K)a_q Delta_q
      =eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)].

The ratio uses sigma_(q+3)=eta sigma_q, so both signs are retained.
The factor beta_q has limit eta 9kappa^3 b/8. The operation moves a
derivative into a correlated old residual; it does not annihilate it.
This proves the displayed source identity directly.

## Keeping the residual as a coordinate

Set alpha_q=a_q/K=3(q+7)/[2sigma_q zeta(q+3)] and Bhat=B-alpha_q R.
Since alpha_q is independent of theta,

    T_(q+3)Bhat=H_q A-Cbar/K+,
    Cbar=C+(K+/K)(s_q-gamma_q g-a_q lambda_(q+3))R.

Indeed S_q+a_q T_(q+3)=s_q-gamma_q g-a_q lambda_(q+3), so the
derivatives of R cancel exactly. The commutator remains inside H_q A.
For m_q=-a_q lambda_q+s_q-gamma_q g,

    Bhat=Btilde+m_q A,
    Cbar=Chat+(K+/K)m_q R.

The equality |alpha_q|<=5/(2zeta) follows from q>=3. For any scalar
norm, the sum-norm maps (B,R)<->(Bhat,R) therefore have norms at most
1+5/(2zeta), uniformly in q. This proves the displayed enlarged-pair reconstruction. It controls neither R nor Cbar nor
the other coefficients of V. In particular replacing R by zero would
invalidate the calculation for a general later amplitude.

At a weighted sequence level the same map remains bounded if B and
its paired R both carry the weight rho^(q+3). It still provides no
estimate from kernel inputs to that enlarged state. The full-cutoff
investigation below retains this unpaid map explicitly.

There is a useful conditional sequence bound once the actual amplitudes
are controlled. On the accepted strict-slope family the full degree-q
support has |ell|<=mu(q). Since R_q^0=-K_q T_q A_q, its multiplier obeys

    ||R_q^0||_tau<=C_R q ||A_q||_tau,
    C_R=kappa^3 zeta(b+1/80)/8, q>=3.                       (6)

Indeed |K_q| kappa^2 mu(q)^2
=kappa^3 zeta q[b+1/(4(q+1)(q+2))]/8, and
(q+1)(q+2)>=20. Thus for any s>rho>0,

    sum_q rho^(q+3)||R_q^0||_tau
      <=C_R rho^3/[exp(1)log(s/rho)]
                                *sum_q s^q||A_q||_tau.     (7)

For every q, q exp(-q log(s/rho))<=1/[exp(1)log(s/rho)]; summing
proves (7) with a constant independent of the cutoff. This pays one
fixed radius loss for the residual coordinate, conditional on an
analytic amplitude bound. It is not iterated at every row. The latter
amplitude bound from all kernel inputs, and all remaining pure
coefficients of V, are still unpaid. This neither treats R as free nor
declares it small; it quantifies its relation to the actual A state.

# Part F. Signed analytic coordinate and first-wall reduction

## 1. Fixed objects and the complete two-residual block

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in R/(2pi Z), and g(theta)=epsilon cos(r theta),
where epsilon is real and r is a positive integer. Let a=a1 and a2 be
real, D=a2-eta a<0, b=-8D/(kappa^3 zeta),
mu(x)=sqrt(1/4+b(x+1)(x+2)), and

    L=kappa^2(partial_theta^2+1/4),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p,
    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)].

All indices p,q in amplitude matrices are positive multiples of three.
The exact original transverse PDE and walls are

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    z_i=e^(i phi_i)(t+i f_i), w_i=e^(-i phi_i)(t-i f_i),
    phi_1=0, phi_2=alpha, f_1=a t^4, f_2=a2 t^4+g t^5.

The variables z,w are independent complex variables; on the real plane
they are X+iY,X-iY. Fix an EXISTING admissible origin
n in {3,6,9,...} with mu(n) a positive integer and the strict slope
mu'(x)>=r/3+delta, delta>0,
for all x>=n. Every later admissible kernel input of both signs stays
in the full product of fact c3b12ad171482057.

Write the pure part of a complete formal solution as

    H=pi V=sum_(d>=n)(h_d^+ z^d+h_d^- w^d),
    C_d=h_d^++h_d^-, A_d=i(h_d^+-h_d^-).

At resonant d, A_d is the canonical harmonic amplitude because the
mixed-monomial inverse has no pure terms. At nonresonant d these are
just defined pure coefficient functions. No constant is present since
n>=3. The notation C_d here denotes a coefficient, not the polynomial
(z^d+w^d)/2; write mathsf C_d=(z^d+w^d)/2 and
H_d=(z^d-w^d)/(2i) for the harmonic polynomials. For any series
F=sum f_(u,v,ell)z^u w^v exp(iell theta), the coefficient norm used
below is ||F||_(rho,tau)=sum |f_(u,v,ell)|rho^(u+v)exp(tau|ell|).
For a scalar theta function, ||.||_tau is its weighted Fourier l1 norm.
The same definitions apply in other displayed transverse variables.

For one actual residual block put A=A_q, B=A_(q+3),
R=R_q^0, C=C_q^old, with R and C extracted from the SAME complete
older polynomial list using both walls and the full PDE. The clean
column coefficients give

    T_q A=-R/K_q,
    T_(q+3) B=Hcal_q A-S_q R/K_q-C/K_(q+3),                (1)

where

    S_q=-a_q L+s_q-gamma_q g,
    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    f_q=lambda_q s_q,
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
      -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                          /[8(q+3)(q+1)(q+2)].

These formulas, including their finite off-compatibility extraction,
are proved in Part A of this proof (1)--(19). They are proved in Parts A--E of this same proof.

On an origin cone at a later degree, write G_q for division by T_q
ONLY at its strictly positive cone multipliers. Substitution in (1),
BEFORE taking absolute values, gives the complete transfer

    B=-G_(q+3){(Hcal_q G_q+S_q)R/K_q+C/K_(q+3)}.          (2)

If a free homogeneous amplitude is present, its contribution to A and
G_(q+3)Hcal_q A is added explicitly; G_q is never applied at that zero
mode. Formula (2) displays the complete correlated pair (R,C), rather
than making them independent inputs. For a single origin column the
origin equation has R=0, T_q A=0 and A=e^(i sigma mu(q)theta),
sigma in {+1,-1}; no inverse at that origin is required.

Let Dcal=diag(T_p), and define the complete raw matrix Braw by the
finite clean response U_(d,p) from the accepted recurrence, with every
resonant harmonic amplitude except its initial A_p set to zero and
with resonant residuals RETAINED. Thus

    V_d=sum_(p<=d)U_(d,p)A_p,
    Eraw=(Dcal-Braw)A.

Descending right division and replacement of each quotient times
T_p A_p by its ENTIRE earlier residual gives Bred. If Q is the actual
strictly lower quotient matrix from those row operations, then

    Eraw=(I-Q)Ered, Ered=(Dcal-Bred)A.                   (3)

This follows by induction over each finite row operation and preserves
operator order. Hence raw forcing Fraw and reduced forcing Fred obey
Fraw=(I-Q)Fred. On future rows after a fixed origin is split off,

    (Dcal-Braw_+)^(-1)fraw
       =(Dcal-Bred_+)^(-1)fred,
    fraw=(I-Q_+)fred.                                  (4)

All inverses in (4) are finite triangular cone inverses. The origin
column is included in fraw and fred; any term proportional to its
residual is zero because T_q A_q=0. A norm bound for I-Q is not being
asserted. The identity does not allow one to keep fraw unchanged while
replacing Braw by Bred.

For two successive steps from an origin p, the complete signed
amplitude at p+6 is

    G_(p+6){Bred_(p+6,p)+Hcal_(p+3)G_(p+3)Hcal_p}A_p.    (5)

Indeed Braw_(p+3,p)=Hcal_p+S_p T_p. Substitution of the ENTIRE
p+3 equation in Braw_(p+6,p+3) supplies S_(p+3)Hcal_p and its
older-load companions. Right division modulo T_p supplies precisely
Bred_(p+6,p). This is the direct gap-six path plus the two gap-three
paths, with intermediate Fourier sums performed before the norm.
For a later actual A_p the terms containing T_p A_p become its full
older forcing; they are not set to zero.

## 2. An exact analytic change of the EXISTING walls

Define two one-variable polynomial maps and their inverse germs by

    Phi_+(xi)=xi+i a xi^4, Phi_-(upsilon)=upsilon-i a upsilon^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1).

Set W(theta,xi,upsilon)=V(theta,Phi_+(xi),Phi_-(upsilon)).
The first original wall becomes xi=upsilon=t EXACTLY. This is a change
of coordinates on the same wall, not a new seed or a=0 model.
The second original wall is retained in the exact parametrization

    xi_2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    upsilon_2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).     (6)

It has leading terms

    xi_2=e^(i alpha)[t+iD t^4+i g t^5]+O(t^7),
    upsilon_2=e^(-i alpha)[t-iD t^4-i g t^5]+O(t^7),

because e^(3i alpha)=eta. The O(t^7) terms are NOT dropped: (6)
defines them all, with every power of g and its Fourier shifts.

The chain rule gives the complete transformed PDE

    4 W_(xi upsilon)+[A(xi,upsilon)+B(xi,upsilon)L]W=0,   (7)
    J_Phi=Phi_+'(xi)Phi_-'(upsilon),
    A=k^2 J_Phi,
    B=J_Phi[1-kappa(Phi_+(xi)+Phi_-(upsilon))/2]^(-2).

There are no omitted theta derivatives of Phi: a is constant. In
particular neither B nor the complete second wall in (6) is the old
a=0 operator. Their higher coefficients keep all dependence on a.

Separate-variable substitution preserves the mixed ideal (zw): a
monomial with both exponents positive still has both positive. Thus

    pi W=h^+(theta,Phi_+(xi))+h^-(theta,Phi_-(upsilon)),  (8)

where h^+(theta,z)=sum h_d^+ z^d and similarly for h^-.
Both pure outputs are controlled; no bound on just their difference
is substituted for (8). At the full formal level the inverse is the
same separate-variable substitution by Psi_+,Psi_-.

For the coefficient l1 norm at transverse radius s and angular strip
tau, (8) and the full substitution satisfy, at every finite cutoff N,

    ||W_<=N||_(s,tau)<=||V_<=N||_(s+|a|s^4,tau),
    ||pi W_<=N||_(s,tau)<=||pi V_<=N||_(s+|a|s^4,tau).  (9)

This follows by binomial expansion and the Banach-algebra convolution
inequality; degree never decreases, so discarded higher coefficients
cannot contribute to the cutoff. The same proof handles each canonical
column separately, with no constant depending on its origin q.

For an explicit inverse bound, choose u>0 with |a|u^3<1/4 and
0<s<=u-|a|u^4. The inverse series have nonnegative absolute majorant
P(s) solving P=s+|a|P^4, with P(s)<=u. One can establish convergence
without assuming an inverse-series formula: start P_0=s and iterate
P_(j+1)=s+|a|P_j^4. These have nonnegative coefficients, increase
coefficientwise, and remain <=u at s by induction. Each coefficient
stabilizes to the unique formal fixed-point coefficient. Monotone
summation therefore yields the convergent fixed-point series with
norm <=u. The signed inverse equation Psi=z-(+/-i a)Psi^4 has
absolute coefficients bounded by this series. Consequently

    ||V_<=N||_(s,tau)<=||W_<=N||_(u,tau),
    ||pi V_<=N||_(s,tau)<=||pi W_<=N||_(u,tau).          (10)

The analytic inverse exists on these discs: its formal identity with
Phi becomes an identity of absolutely convergent series. Moreover
|Phi_+'-1|<=4|a|u^3<1 and likewise for Phi_- on the u-disc;
integrating the derivative along a segment proves injectivity there.
The real slice is preserved since Phi_- is the conjugate of Phi_+.

Equations (9)--(10) are fixed-radius, cutoff-independent estimates.
Thus the target bound for BOTH pure canonical columns holds after
some fixed positive radius loss in the original coordinates if and
only if it does in these transformed coordinates. The input kernel
weights R^q exp(tau mu(q)) are unchanged. This is an equivalence of
the estimates, not a proof that either holds.

The formal input array itself is unchanged: substitution has identity
linear part, changes transverse degree only by multiples of three,
and changes no theta frequency. Each accepted origin cone is preserved
both forwards and backwards. The Fourier modes +/-mu(q) at degree q
still receive no contribution from lower origins by strict separation.
Thus all independent kernel coordinates of both signs survive exactly.

## 3. Exact all-order signed binomial coefficients

Let tilde h_d^+,tilde h_d^- be the pure coefficients of W. Equation
(8) gives the finite formula

    tilde h_d^+ = sum_(p+3j=d) binom(p,j)(i a)^j h_p^+,
    tilde h_d^- = sum_(p+3j=d) binom(p,j)(-i a)^j h_p^- . (11)

Here p>=1,j>=0 and binom(p,j)=0 for j>p. The inverse formula is

    h_d^+ = sum_(p+3j=d) (p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^- = sum_(p+3j=d) (p/d)binom(d+j-1,j)( i a)^j tilde h_p^- . (12)

For completeness, for Phi(t)=t(1+c t^3) and Psi=Phi^(-1), the
coefficient identity follows by a formal residue substitution:

    [z^d]Psi(z)^p
      =Res_t t^p Phi'(t)Phi(t)^(-d-1)dt
      =(p/d)Res_t t^(p-1)Phi(t)^(-d)dt
      =(p/d)[t^(d-p)](1+c t^3)^(-d).

The middle equality is the fact that the residue of the derivative
of t^p Phi(t)^(-d) is zero. Expanding the negative integer power
gives (12). Formal residue substitution for a tangent-to-identity
series can be checked first on Laurent monomials: only exponent -1
has nonzero residue, and for other exponents the substituted form is
an exact derivative. Every required coefficient is a finite sum.

Hence (11) and (12) are mutual finite triangular inverses. Products
of individual quartic edges are not the coefficients of this inverse;
the binomial sums and their signs are essential. The radius bounds
(9)--(10) control these complete sums even though their individual
coefficients contain arbitrarily high powers of the starting degree.

## 4. The exact cancellation of the cubic gap-six term

Use the complete clean responses U_(d,p), including all mixed PDE
terms, to express the resonant amplitudes of W as

    tilde A=M A, M_(p,p)=I.

This is a finite lower triangular differential-operator matrix at each
cutoff. It is defined on the FULL coefficient state by (11); it is
not an arbitrary-load analytic inverse. The original clean p column
has pure coefficients C_p=0, A_p=F and

    C_(p+3)=-a p F, A_(p+3)=0.

The first equality at p+3 follows directly from the first wall:
the only shifted trace is a partial_Y(F H_p)=a p F. The PDE source
there is -2kappa X(LF)H_p, which is odd under Y->-Y. The canonical
mixed inverse I commutes with interchange z<->w, so its particular
solution is also odd in Y and has value zero at v1=(1,0). The first
wall therefore fixes its pure cosine coefficient at -a p F; the
particular solution itself has no pure terms. Formula (11) then gives

    M_(p+3,p)=0,
    M_(p+6,p)=m_p I, m_p=a^2 p(p+7)/2.                  (13)

Indeed the j=1 contribution to tilde A_(p+6) is
-a(p+3)C_(p+3)=a^2 p(p+3)F, and the j=2 contribution is
-a^2 binom(p,2)A_p. Their sum is exactly m_p F. No equation
T_p F=0 was used in deriving (13).

Transform both the amplitude state and its entire reduced residual:

    tilde A=M A, tilde E=M Ered, tilde F=M Fred,
    tilde E=(Dcal-Bstar)tilde A,
    Bstar=([Dcal,M]+M Bred)M^(-1).                     (14)

All matrices in (14) are finite at cutoff; products keep their order.
It follows simply by inserting A=M^(-1)tilde A. It is an ALL-ORDER
identity, including all older columns and all forcing transformations.
Together with (3), the original residual is

    Eraw=(I-Q)M^(-1)tilde E.                            (15)

Because the first off-diagonal of M is zero, (13)--(14) imply

    Bstar_(p+3,p)=Hcal_p,
    Bstar_(p+6,p)=Bred_(p+6,p)+m_p(T_(p+6)-T_p)
       =Bred_(p+6,p)+3a^2 kappa^2 b p(p+7)(2p+9)I.      (16)

The extra term containing T_p A_p is NOT discarded: it is already
in M Ered on the left of (14) and in M Fred for nonzero forcing.
This is why (16) is valid on every actual later state, not only at a
homogeneous origin. Treating it as a change of A alone would miss the
covariant old-source term m_p Ered_p.

The complete gap-six cosine row has five shifts -2r,-r,0,r,2r.
Its zero-shift scalar is

    Z_p=Gphys_p+8epsilon^2 p(p+7)/[zeta^2(p+6)]
         [r^2+4k^2/(kappa^2(p+1))-4b(p+2)],
    Gphys_p=-6a^2 b kappa^2 p^3+O(p^2).                (17)

Its complete nonzero shifts, not only their principal terms, are the
finite rational formulas in the this proof's
Part D of this proof (C1)--(C4); those derive from the full ninth
residual (27)--(28) and eleven words of finite-algebra. Equation (16) adds
only the displayed scalar zero shift. It retains all four other
shifts and all g terms. Since

    3a^2 kappa^2 b p(p+7)(2p+9)
      =a^2 kappa^2 b(6p^3+69p^2+189p),                 (18)

the ENTIRE cubic scalar in (17) cancels exactly. This identifies a
specific signed coordinate cancellation of the term underlying the
full-row factorial absolute-path subfamily. It does not supply an
actual-field lower bound or a full analytic estimate.

The all-order formula (14), rather than removing a1 from the model,
is essential: higher rows retain the transformed PDE and every term
of the second wall (6). Uniform bounds for those rows and for the
complete two-component pure transfer remain to be proved.

## 5. A full first-wall solution operator with a signed integral estimate

The straight first wall permits an all-order grouping of the two
diagonal integrals. This section proves the grouping and estimate
internally for the complete PDE and first wall.

For one theta frequency ell, let

    c_ell(xi,upsilon)=A(xi,upsilon)
                 +kappa^2(1/4-ell^2)B(xi,upsilon),
    (R F)(xi,upsilon)=1/4 int_(upsilon)^xi ds int_0^upsilon dt F(s,t).

Integrals are coefficientwise polynomial antiderivatives initially.
Given a pure function h(theta,xi) vanishing at xi=0, there is exactly
one formal solution of (7) with W(theta,xi,0)=h(theta,xi) and
W(theta,t,t)=0. It is

    S_ell h_ell=sum_(j>=0)(-R c_ell)^j
                                      [h_ell(xi)-h_ell(upsilon)]. (19)

Indeed integrating (7) gives W=h(xi)+k(upsilon)-I(c W).
The first wall implies k(upsilon)=-h(upsilon)+I(c W)(upsilon,upsilon).
Subtracting these integrals BEFORE absolute values gives exactly
W=h(xi)-h(upsilon)-R(c W). The operator R increases total degree
by two and multiplication by c does not decrease it, so the formal
solution is unique by induction. Conversely (19) has the specified
pure plus trace and diagonal trace; differentiating twice gives (7).
This explicitly determines the OTHER pure coefficient as well.

The following positivity argument controls the complete signed
integral, despite its moving lower limit. Put x=xi-upsilon,y=upsilon,
and F#(x,y)=F(x+y,y). For nonnegative integers A0,B0,

    (R[(xi-upsilon)^A0 upsilon^B0])#
      =sum_(v=0)^A0 binom(A0,v)(A0-v)!B0!
          *x^(v+1)y^(A0-v+B0+1)
                         /[4(v+1)(A0-v+B0+1)!].        (20)

To verify it, substitute s=y+u,t=v0 and expand
(u+y-v0)^A0. The integral in v0 is
int_0^y (y-v0)^(A0-v)v0^B0 dv0
 =(A0-v)!B0! y^(A0-v+B0+1)/(A0-v+B0+1)!.
This last equality follows by repeated integration by parts; it is
valid also when either exponent is zero. Integration of u^v gives
x^(v+1)/(v+1). All coefficients in (20) are nonnegative.

Consequently, in x,y coefficients, R is a positive operator, and
coefficientwise absolute values of each term of (19) are dominated
by iterating R against |c_ell#| and

    sum_(p>=1)|h_(p,ell)|[(x+y)^p-y^p].

Fix rho>0 so small that, with t0=4rho,

    kappa(t0+|a|t0^4)<1.

Set

    J_rho=(1+4|a|t0^3)^2,
    B_rho=[1-kappa(t0+|a|t0^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)].          (21)

At x-radius3rho,y-radius rho, xi=x+y has coefficient norm4rho
and upsilon=y has norm rho. The Banach-algebra bounds in (7) therefore
give ||c_ell#||_(3rho,rho)<=M_ell. In particular |c_ell#|(x,y)<=M_ell
whenever x,y>=0, x<=3rho,y<=rho.

Consider the real triangle 0<=upsilon<=xi<=3rho with upsilon<=rho.
Every point (s,t) in the integration rectangle defining R at a point
of this triangle remains in the same triangle. Since the coefficient
majorants in x,y and their integrals are nonnegative there, replacing
|c_ell#| by M_ell at EACH point bounds the j-fold iterate by
M_ell^j times the j-fold constant-coefficient operator. This is a
pointwise domination on that entire triangle, proved by induction
on j. It does not assert coefficientwise domination by a constant.

For the constant-coefficient operator, xi^p-upsilon^p is antisymmetric
under interchange of xi and upsilon. Its double integral over a square
is zero; its ordinary mixed double integral is still antisymmetric.
It follows at every iterate that R^j=I^j on this input. Thus

    R^j(xi^p-upsilon^p)
      =[xi^(p+j)upsilon^j-xi^j upsilon^(p+j)]
                                      /[4^j j!(p+1)_j]. (22)

Equation (22) also follows directly from the mixed-monomial inverse.
It is nonnegative on the triangle. Evaluate the preceding majorant
at xi=3rho,upsilon=rho, that is x=2rho,y=rho. Finally, substitution
x=xi-upsilon,y=upsilon bounds the coefficient norm at equal original
radii rho by the x,y coefficient norm at 2rho,rho. This proves

    ||S_ell h_ell||_rho
      <=sum_(p>=1)|h_(p,ell)|(3rho)^p
          sum_(j>=0)(3 M_ell rho^2/4)^j/[j!(p+1)_j].     (23)

Every step also applies to finite truncations. In that case extend
the finite input polynomial in (19), bound its full output, and keep
only output degrees <=N. Those degrees agree with the original formal
solution because R increases degree. No constant depends on N or p.

The two-factorial bound (p+1)_j>=j!, together with
binom(2j,j)<=4^j, implies

    sum_j X^j/[j!(p+1)_j]<=exp(2sqrt(X)).

Define

    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

The square-root triangle inequality in (21) gives, for tau>Sigma_rho,

    ||S h||_(rho,tau-Sigma_rho)
                        <=C_rho ||h||_(3rho,tau).       (24)

This is an all-frequency analytic first-wall solution estimate for
the FULL transformed coefficient. It bounds W, both pure outputs and
all mixed coefficients at once. Termwise derivatives are legitimate
on smaller polydiscs/strips by their geometric/exponential margins.
Its inverse on this solution space is restriction W->W(xi,0), whose
coefficient norm is at most one at a fixed radius and strip.

There is a sharper version on the actual degree-frequency bandwidth.
Suppose h vanishes below n and |ell|<=mu(p) in its coefficient of xi^p.
Put beta=sqrt(b), c_b=3beta/2+1/2 and

    chi1_rho=3rho^2 J_rho kappa^2 B_rho b/4,
    D1_(rho,n)=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]
                                                        +2chi1_rho.

Using (p+1)_j>=(p+1)^j in (23) gives an exponential of
3 M_ell rho^2/[4(p+1)]. On the printed bandwidth this is at most
D1_(rho,n)+chi1_rho p. Also mu(p)<=beta p+c_b. Hence for tau>=0,

    ||S h||_(rho,tau)
      <=exp(D1_(rho,n)+c_b tau)
                  ||h||_(3rho exp(chi1_rho+beta tau),0). (25)

Thus a single pure axis function controls the entire first-wall/PDE
solution after one fixed radius loss. This does not say that the
canonical axis functions selected by the SECOND wall obey such a bound.

## 6. One exact scalar second-wall equation and the remaining columns

Keep the full parametrization (6) and define

    Bwall h=(S h)(theta,xi_2(theta,t),upsilon_2(theta,t)). (26)

Equations (19),(6),(26) define this operator to ALL orders. In expanded
form its first term is h(theta,xi_2)-h(theta,upsilon_2), and its remaining
terms are the entire signed sum

    sum_(j>=1)(-R c)^j[h(xi)-h(upsilon)]
                               evaluated at (xi_2,upsilon_2). (27)

In (27) each theta derivative acts before evaluation on the wall;
evaluation then contributes the exact g-dependent Fourier convolution.
No g coefficient, quotient, older column or residual has been removed.
The equation Bwall h=0 is equivalent to the original full two-wall
formal system via W=S h and V=W(Psi_+(z),Psi_-(w)). In particular
its complete formal kernel, with origin cones, is still parametrized
by every accepted kernel coordinate of both signs. This is a scalar
trace equation, not replacement of the two physical walls by one wall.

It is also a bounded analytic trace map with explicit losses. With
tau'=tau-Sigma_rho>0, require |a|rho^3<1/4 and choose s>0 such that

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4.     (28)

The inverse-composition majorant from section2 gives
||xi_2||_(s,tau'),||upsilon_2||_(s,tau')<=rho. Substituting in (24)
therefore yields

    ||Bwall h||_(s,tau')<=C_rho ||h||_(3rho,tau).         (29)

The kernel of this bounded map in that input Banach space is closed.
This is a statement about a space of analytic axis data, not a fixed
L2 angular restriction bound and not surjectivity of its canonical
kernel-coordinate map.

Here is the precise unbounded/unknown family left by this reduction.
For each EXISTING admissible q and sigma in {+1,-1}, let

    h^(q,sigma)(theta,xi)
      =sum_(d>=q) tilde h_(d;q,sigma)^+(theta) xi^d

be the plus pure trace of the transformed ACCEPTED formal canonical
column. Equivalently it is the unique origin-cone solution of
Bwall h=0 with leading coefficient e^(i sigma mu(q)theta)/(2i), using
the normalized convention e^(i sigma mu(q)theta)H_q for each sign.
If the negative column is defined literally as the complex conjugate
of the positive column, the same real-polynomial H_q convention gives
the same displayed plus coefficient. Both sign channels are retained.
Its explicit original-coordinate coefficients are

    tilde h_(d;q,sigma)^+
       =sum_(p+3j=d)binom(p,j)(i a)^j h_(p;q,sigma)^+ .  (30)

The remaining target is fixed s0,R>0, tau>=tau'>=0 and C<infinity
such that, independently of q,sigma,N,

    sum_(d=q)^N s0^d ||tilde h_(d;q,sigma)^+||_(tau')
                            <=C R^q exp(tau mu(q)).      (31)

The exact one-wall estimate (24), or (25) on the bandwidth, and the
two-sided composition bounds (9)--(10) turn (31), with a sufficiently
small final output radius, into the requested bound for BOTH original
pure coefficients and the complete PDE/chart reconstruction. Conversely
the requested two-pure bound implies (31) after the forward loss in (9).
Therefore (31) is an equivalent, completely specified remaining column
problem up to fixed radius/strip losses. Boundedness of Bwall itself
does not prove (31); a bound on its kernel parametrization is needed.

At the finite reduced-state level, the gap-three and gap-six rows of
Bstar can both be bounded by constants times (p+1)^2 with all cosine
shifts, using (16)--(18) and Part D's full-row coefficient
bound. For example, if B2 is its explicit coefficient-sum constant,
the second-row constant may be increased to

    B2star=B2+258 a^2 kappa^2 b,

since 69p^2+189p<=258(p+1)^2. Its complete origin-cone two-strip
positive majorant consequently has generating function

    exp{(q+1) int_0^z
               (C1+C2star t)/(1-3C1 t-3C2star t^2) dt},
    C2star=B2star/[3kappa^2 delta sqrt(b)],
    3(C1 z+C2star z^2)<1.                              (32)

Here C1 is the first-row constant defined in Part D0.
Multiplying the comparison recurrence by z^j gives
zU'=(C1z+C2star z^2)[(q+1)U+3zU'], which verifies (32).
This two-strip estimate now permits GENERAL a1, not only a1=0.
It is still not the full operator: the rows Bstar_(p+3h,p), h>=3,
and their signed interaction in (26)--(31) have no uniform bound here.
No conclusion about actual seed convergence or divergence follows.

## 8. The exact threefold wall return and a limit of conformal straightening

There is a second useful all-order form of the remaining signed
operator. For fixed theta let t=t(theta,xi) be the formal/analytic
inverse of xi_2(theta,t) in (6), and put

    beta_wall(theta,xi)=upsilon_2(theta,t(theta,xi)),
    lambda_rot=e^(-2i alpha),
    (Cwall h)(theta,xi)=h(theta,beta_wall(theta,xi)).

The inverse t exists because partial_t xi_2(theta,0)=e^(i alpha)
is nonzero. It can also be obtained by contraction of its analytic
remainder, uniformly on any fixed smaller theta strip; this is a
reparametrization of the same second wall. Let

    Jwall h=[R(c S h)](theta,xi,beta_wall(theta,xi)),

where c=A+B L acts before evaluation, with exactly the ordering in
(19). The boundary equation is

    (I-Cwall)h=Jwall h.                                  (33)

Multiplying this entire operator equation by I+Cwall+Cwall^2 gives

    h(theta,xi)-h(theta,F_wall(theta,xi))
             =(I+Cwall+Cwall^2)Jwall h,
    F_wall=beta_wall o beta_wall o beta_wall.             (34)

Every composition is at the SAME theta, and the order of Jwall versus
Cwall is as printed. They are not commuted through theta derivatives
or through g. Thus (34) retains the full forcing transform. It is a
necessary consequence of (33); (33), not (34) alone, is the exact
scalar equation used in section6. Averaging can lose the two other
rotation characters, so no converse of this implication is asserted.

The leading geometry can be computed without truncating the definition
of either operator. Inverting the leading expansion in (6) gives

    beta_wall(theta,xi)
       =lambda_rot xi-2i eta D lambda_rot xi^4
                                      -2i g(theta)xi^5+O(xi^7),
    F_wall(theta,xi)=xi-6i eta D xi^4+O(xi^7).             (35)

For the cubic-root multiplier, the degree-four coefficient in the
third iterate is three times the degree-four coefficient times
lambda_rot^2. The degree-five contribution is multiplied by the sum
of the three cubic roots of unity and is zero. There is no degree-six
coefficient in beta_wall, and nonlinear interaction of two degree-four
terms first occurs at degree seven. These facts prove both formulas
in (35). In particular D<0 makes this return map nonidentity for
EVERY theta, with the full cosine wall still present in higher terms.

As a direct check against the accepted first-resonance equation, take
h=h_q(theta)xi^q+O(xi^(q+1)), q a positive multiple of three, and
assume it is the first nonzero coefficient of a compatible formal
solution. In (34) its first possible return term is

    6i eta D q h_q xi^(q+3).

Through degree q+3, the coefficient c is k^2+L+kappa(xi+upsilon)L
and the seed is h_q(xi^q-upsilon^q). The constant-potential integral
has zero trace on upsilon=lambda_rot xi because lambda_rot^q=1.
The curvature part of its trace is

    kappa(lambda_rot-lambda_rot^2)q Lh_q
                                     /[8(q+1)(q+2)] xi^(q+3).

This follows by integrating the four monomials of
(xi+upsilon)(xi^q-upsilon^q): their denominators are
4(q+2),8(q+1),8(q+1),4(q+2). The diagonal integral is zero
by antisymmetry. Since lambda_rot-lambda_rot^2=2i eta zeta, applying
I+Cwall+Cwall^2 at this degree multiplies the coefficient by three.
The resulting equality is

    L h_q=8D(q+1)(q+2)/(kappa zeta) h_q=lambda_q h_q.     (36)

Terms h_(q+1),h_(q+2) of a first compatible column are zero or the
already determined lower-order PDE correction as specified by the
accepted recurrence; more directly the pure coefficients at q+1 and
q+2 are zero by that recurrence. They cannot supply a missing term
to the displayed first return calculation. Thus (36) is consistent
with, and does not replace, all the other character equations in (33).

Formula (35) also refutes a tempting further coordinate shortcut.
There is NO invertible holomorphic transverse change preserving the
straight real first wall that sends this exact second wall to its
straight ray. To prove this, any such plus-coordinate germ chi can
be taken with real coefficients because it maps the first real wall
to itself; its minus-coordinate germ is then the same chi. The second
wall condition would imply

    chi(beta_wall(xi))=lambda_rot chi(xi).

Iterating three times gives chi(F_wall(xi))=chi(xi), so invertibility
would force F_wall=identity, contradicting its nonzero fourth-order
coefficient in (35). A simultaneous straightening by a general real
analytic map is not excluded; it would introduce mixed coordinate
derivatives and would need new control of both pure outputs.

The exact surviving question can therefore also be phrased as control
of the canonical solutions of the analytic composition/integral
equation (33) with the nontrivial return (34)--(35). Analyticity of its
coefficients and the bounded forward trace (29) alone do not bound
that formal kernel. Neither the parabolic return nor the prior
unsigned factorial path is used to claim actual divergence.

# Part G. Complete character Schur operator and all-order obstruction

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

Part F of this proof establishes formal uniqueness,
the analytic estimate and both pure-coordinate bounds for (1). In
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

Thus E is EXACTLY the operator I-Cwall-Jwall in first-wall, with the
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

    [z^(p+3)]E(vz^p)=-gind_p T_p v,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    T_p=L+kappa^2 b(p+1)(p+2).                          (7)

At degrees p+1 and p+2 the nonresonant forcing is zero; at p+3 the
output is resonant. Consequently Q(z^p v) begins at degree p+4.
Since F raises degree by at least2, Pi_0 F Q cannot alter (7).

Let D_z=z partial_z. On positive resonant powers define the exact
normalized operator

    ScrT=-gind(D_z)^(-1) z^(-3) ScrE,
    gind(D_z)z^p=gind_p z^p.                          (8)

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
nonzero angular shift. Multiplying by -gind_(p+3(s-1))^(-1) as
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
finite cutoffs. Equation(16) is exactly first-wall equation(31), now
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

# Part H. Independent algebraic check inside this author proof

## Independent handwritten check of the a1-squared cubic coefficient

This checks the relevant part of this proof's finite background
formula without new computation. Put a=a1, a2=eta a+D,
D=-kappa^3 zeta b/8, P_j=p+j, U=P1 P2. In the complete ninth residual
B_p(lambda_p), the a^2 contribution in beta1 lambda_p is

    zeta kappa p lambda_p a^2
       [(p^2+9p+22)/(8P4 P5)-P3/(16P1)].

The a^2 contribution in beta0 is

    -D a^2 p(p^2+13p+10)/2.

The apparent a^3 coefficient vanishes exactly:
2P1 P8-3P2 P3+(p-2)(p-1)=0. No other beta coefficient has an a^2 term.
Substitute lambda_p=-kappa^2 b U, combine the two displayed a^2 terms,
and use p^2+9p+22=P4 P5+2. The exact result is

    [a^2]B_p(lambda_p)
      =zeta kappa^3 b p(p+1)/4 [3-P2/(P4 P5)].

Multiplication by -8P7 P8/(kappa zeta P6) gives

    -2kappa^2 b p(p+1)P7 P8/P6 [3-P2/(P4 P5)].

Its leading coefficient is -6kappa^2 b p^3, and its quadratic
coefficient is -58kappa^2 b p^2. The a^2 coefficient from the actual
reconstruction (s_(p+3)-a_(p+3)lambda_p) f_p is exactly

    -12kappa^2 b p(5p^2+30p+37)(5p^2+60p+172)/(P6 P4 P5).

It is O(p^2), with quadratic coefficient -300kappa^2 b. Thus the
whole a^2 scalar has cubic -6 and quadratic -358, agreeing with the
continuing complete-row formula(C7). The coordinate correction adds
6p^3+69p^2+189p and leaves quadratic -289, rather than setting the
whole background to zero. Constants/linear-a terms and all cosine
terms remain in the original full extractor and coefficient table;
no new finite computation was run or required for this check.

# Completion of the norm equivalence in the statement

The positive-degree full formal kernel is unchanged by the inverse
coordinate substitutions of Part F and by the exact character identities
of Part G. At an origin (q,sigma), the coefficient of the pure plus
axis is exp(i sigma mu(q)theta)/(2i). Lower origins cannot contribute
to either new periodic kernel frequency by fact c3b12ad171482057.
Thus Part G's formula (15) is the exact canonical column with this
normalization, including both later nonresonant pure components and
every signed inherited path.

If the bound in the statement's (21) holds, choose the output rho
small enough that Part F's (25) uses at most the available input
radius s0, with any smaller desired nonnegative output strip. It
bounds the entire W column. Apply the inverse composition bound
of Part F (10) to obtain the entire V column at a further fixed
positive radius. This also bounds both original pure axes.
Conversely a bound for both original pure columns gives the plus
trace of W by Part F (9). All radius and strip losses are chosen
once, independently of q,sigma and the finite cutoff. The same
argument applies when the starting output strip is zero, by using
the bandwidth version (25), not an invalid negative strip width.

For any finite array c_(q,sigma), the triangle inequality bounds
the output norm of the sum by the sum of the input weights times
the supremum of its normalized column norms. Testing one nonzero
input coordinate gives equality for the operator norm. Every
fixed output cutoff depends on only finitely many origins, so the
argument applies to the full coefficientwise product without
assuming A_n infinite or discarding either sign.

No uniform bound for that supremum has been established in this
proof. Part G disproves only its stated raw quadratic-row
sufficient estimate, and the first two transformed strips of
Part F do not bound the omitted higher gaps. All original
walls, PDE sources, angular equations and homogeneous kernels
remain present throughout.

## intuition
Straightening the existing first wall preserves both pure axes and reveals signed source covariance. A positive triangular integral controls the full first-wall solution. Exact three-character elimination identifies the remaining joint indicial operator and an all-order obstruction to quadratic raw-row majorants, while retaining the unresolved complete signed canonical-column norm.

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat ../fact_graph/facts/3a277d1db76a1842.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 3a277d1db76a1842
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [acf7acdfa8c9fb8b, 652aba28e912217b, c3b12ad171482057, 11da2d95328e9c19, d4f96bc7e23da36d]
glossary_introduces: {}
external_refs: []
---

## statement
# Full angular Goursat logarithms and a uniform analytic boundary map for supplied cone data

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, and omega=exp(-2i alpha). Let a,a2,epsilon
be real, r>=1 an integer, and theta in T=R/(2pi Z). Set

    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    g(theta)=epsilon cos(r theta),
    mu(t)=sqrt(1/4+b(t+1)(t+2)),
    L=kappa^2(partial_theta^2+1/4),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Fix an existing n in {3,6,9,...} with mu(n) a positive integer, and
delta>0 such that mu'(t)>=r/3+delta for every real t>=n. Write
A_n={q>=n:q in 3N and mu(q) is a positive integer}. An origin below
means q in A_n, sigma in {+1,-1}, m=mu(q), and
F(theta)=exp(i sigma m theta)/(2i). No infinitude of A_n is assumed.

All formal coefficients are complex trigonometric polynomials. In
independent transverse variables z,w the complete model is

    4V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
            e^(-i alpha)(t-i a2 t^4-i g t^5))=0.

The canonical column at an origin is the formal solution with leading
F(z^q-w^q), zero lower coefficients, and degree-d Fourier support
|ell-sigma m|<=r floor((d-q)/3). Its existence and uniqueness, and
the independent two kernel coordinates at every later origin in the
full solution space, are those of fact c3b12ad171482057. These kernel
coordinates are not divided. Every canonical column is treated
separately when taking logarithms.

Define the exact first-wall coordinates and full coefficients

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    JPhi=Phi_+'(x)Phi_-'(y), A=k^2 JPhi,
    B=JPhi[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    W(theta,x,y)=V(theta,Phi_+(x),Phi_-(y)),
    xi(theta,t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups(theta,t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)),
    a_+=xi/(e^(i alpha)t), a_-=ups/(e^(-i alpha)t).

The inverse germs have their tangent-to-identity branches. Thus a_+,
a_- have constant term 1. Let

    I0 C=(1/4) integral_0^x ds integral_0^y dt C(theta,s,t),
    R0 C=(1/4) integral_y^x ds integral_0^y dt C(theta,s,t),
    G H=sum_(j>=0)[-I0(A+B L)]^j H,
    S h=sum_(j>=0)[-R0(A+B L)]^j[h(theta,x)-h(theta,y)],
    M_a h(theta,y)=-[S h](theta,0,y).

All products involving L are ordered differential composition before
wall substitution. These sums are coefficientwise finite.

For a series C=sum C_(u,v,ell)x^u y^v exp(i ell theta) define

    ||C||_(rho,tau)=sum |C_(u,v,ell)|rho^(u+v)exp(tau|ell|)

for rho>0,tau>=0. Use the same definition with the unused exponent
omitted for axis and wall series; ||C||_tau is the Fourier coefficient
l1 norm. A formal unit logarithm always means
Log(1+C)=sum_(j>=1)(-1)^(j+1)C^j/j for C of positive transverse
degree. No analytic nonvanishing premise is needed for a formal log.

The following conclusions constitute one result about this full model.

1. Complete two-branch equations and the one-axis reduction.

For a canonical column put h_+=W(theta,x,0), h_-=-W(theta,0,y),
Y_+=G h_+, Y_-=G h_-, and

    chi_+=q^(-1)Log(Y_+/(F x^q)),
    chi_-=q^(-1)Log(Y_-/(F y^q)).

Then W=Y_+-Y_-=F[x^q exp(q chi_+)-y^q exp(q chi_-)],
chi_+(theta,0,y)=chi_-(theta,x,0)=0, and, with

    Q_q(chi)=chi_theta^2+2i sigma(m/q)chi_theta
               +chi_thetatheta/q-b(1+3/q+2/q^2),

the full finite-q equations are

    4(1+x(chi_+)_x)(chi_+)_y+(4x/q)(chi_+)_(xy)
       +kappa^2 x B Q_q(chi_+)+x A/q^2=0,
    4(1+y(chi_-)_y)(chi_-)_x+(4y/q)(chi_-)_(xy)
       +kappa^2 y B Q_q(chi_-)+y A/q^2=0.

A and B have the same ordered arguments (x,y) in both equations.
The two complete wall equations are

    chi_+(theta,t,t)=chi_-(theta,t,t),
    Log a_+-Log a_-+chi_+(theta,xi,ups)-chi_-(theta,xi,ups)=0.

Together with the origin cone and leading normalization these equations
are equivalent to the canonical column. In particular both nonresonant
degree characters remain. In either branch

    [xy]chi_+=[xy]chi_-
      =[kappa^2 b(q+1)(q+2)-k^2]/[4q(q+1)].

Here the canonical pure coefficients at q+1,q+2 are zero; arbitrary
supplied axis data in assertion 4 need not have this vanishing.
In general
A(x,y)-A(y,x)=8i a k^2(x^3-y^3) and
B(x,y)-B(y,x)=8i a(x^3-y^3)+O(total degree 4).
For a=0, and only as the stated symmetric-case reduction, M_a=I and
chi_-(theta,x,y)=chi_+(theta,y,x) when the two axes are related by
the first wall. Epsilon need not vanish for this reduction.

For any H(theta,x,y), differentiation of its second-wall restriction
obeys the full rules

    (H|wall)_theta=H_theta+xi_theta H_x+ups_theta H_y,
    (H|wall)_thetatheta=H_thetatheta+2xi_theta H_thetax
       +2ups_theta H_thetay+xi_theta^2 H_xx
       +2xi_theta ups_theta H_xy+ups_theta^2 H_yy
       +xi_thetatheta H_x+ups_thetatheta H_y,

with all derivatives on the right evaluated at (theta,xi,ups).
For Z2=e^(i alpha)(t+i a2t^4+i g t^5),
xi_theta=Psi_+'(Z2)i e^(i alpha)g't^5 and
xi_thetatheta=Psi_+''(Z2)(i e^(i alpha)g't^5)^2
                  +Psi_+'(Z2)i e^(i alpha)g''t^5.
For ups the respective expressions use
W2=e^(-i alpha)(t-i a2t^4-i g t^5), Psi_-, and -i e^(-i alpha).
On the first wall the wall coordinates are theta independent.

For any positive-degree axis log f define h=F x^q exp(q f),
h_-=M_a h, and construct the two branches just specified. The expression

    B_(q,sigma)(f)=Log a_+-Log a_-
         +chi_+[f](theta,xi,ups)-chi_-[f](theta,xi,ups)

is a closed formal equation B_(q,sigma)(f)=0 for the single complete
canonical axis f. It does not assert an analytic inverse for this map.

2. Exact coordinate, derivative, and source identities.

Define the fixed joint change from fact 11da2d95328e9c19 by

    C0=kappa^3(b-1)/8-20eta zeta a,
    u=-C0/6-2epsilon(6b-r^2)cos(r theta)/[kappa eta zeta(9b-r^2)],
    v=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4), T h=h composed with phi.

The denominator is positive by the slope hypothesis. The exact log of
T(F z^q exp(q f)), after removing F z^q and dividing by q, is

    f_phi=Log(1+u z^3)+i sigma(m/q)v z^3
                      +f(theta+v z^3,z+u z^4).

Uniform bounds for f and f_phi on positive radii and strips imply one
another after fixed positive losses, uniformly in q,sigma; zero-strip
cone data first acquire a positive strip by a fixed radial loss.
The coefficient [z^3]f_phi is O(1/q) on every fixed angular strip for
canonical inputs. This is a first-coefficient statement only.

At a formal canonical solution f, for every positive-degree variation
varphi,

    D B_(q,sigma)[f](varphi)
       =[S(h varphi)](theta,xi,ups)/Y_-(theta,xi,ups).

The quotient is well-defined formally after extracting its common
leading factor F e^(-i q alpha)t^q. Away from a zero, the derivative
is the difference of the two separate branch ratios instead.
For an excess degree s>=1, the unshifted coefficient diagonal on a
variation varphi_s(theta)z^s is 2i sin(s alpha)varphi_s. For s=3j>0,
after eliminating both intervening nonresonant equations with all
lower coefficient equations retained, its delayed diagonal at degree
s+3 is, with p=q+s,

    -i e^(i s alpha) kappa zeta p/[4(p+1)(p+2)]
       *kappa^2[partial_theta^2+2i sigma m partial_theta
                          +b s(2q+s+3)].

On offsets |ell|<=rj the inverse of this diagonal has Fourier l1 norm
at most 20/[9kappa^3 zeta delta sqrt(b)j]. This includes s=3. The
diagonal controls no unspecified lower-degree load by itself.

For clarity the source operators in this assertion are defined as
follows. Put beta_wall=ups(theta,xi(theta,.)^(-1)(z)),
Cwall h=h(theta,beta_wall),
Jwall h=[R0(A+B L)S h](theta,z,beta_wall), E=I-Cwall-Jwall.
Let P keep degrees divisible by 3, Q=I-P keep both other characters,
and work on axes vanishing below n. Set

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(z partial_z)^(-1)z^(-3), Dcal=diag(T_p),
    E'=TET^(-1), U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),
    Dcal-Braw'=N Sigma'.

T_P is T restricted to P; (QEQ)^(-1) is its formal triangular inverse.
N acts only on the three-degree shifted resonant range. The exact
unit lower right-division factorization
Dcal-Braw'=(I-Z')(Dcal-R') is the one of fact d4f96bc7e23da36d:
each angular differential entry is divided on the right by T_p in
decreasing earlier p, passing its quotient through the entire earlier
equation; R' has order at most one in theta in each entry.
Thus for arbitrary complete forcing w' vanishing below n, E'h'=w'
is equivalent to all bottom conditions [Gamma'w']_d=0 for d<n+3 and

    (Dcal-R')a'=(I-Z')^(-1)N Pi_shift Gamma'w',
    h'=H'a'+U'w', a'=Ph'.

Pi_shift keeps resonant degrees at least n+3. A final normalized row
of degree M_cut needs the actual residual through M_cut+3. Before the
joint change w'=T w. Before reparametrizing the wall, w(theta,z) is
the actual second-wall forcing expressed using z=xi(theta,t). In
particular when factorization is available its full equation is
F[xi^q exp(q chi_+)-ups^q exp(q chi_-)]=w(theta,xi); it is zero only
for homogeneous canonical columns. No logarithm of an arbitrary
nonunit forcing or an arbitrary superposition of origins is asserted.

3. Two method tests, at precisely their stated scope.

Let c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1), and for
s in {r,-r} put

    Delta_(q,s)=kappa^2[6b(q+3)-2sigma m s-s^2]>0,
    N_(q,s)=c_q kappa^2(-s^2-2sigma m s)
                  -gamma_q[k^2-kappa^2b(q+1)(q+2)].

The exp(i s theta) coefficient of the complete unprimed [z^3]f is
epsilon N_(q,s)/(2q Delta_(q,s)). Since
N_(q,r)-N_(q,-r)=-4c_q kappa^2 sigma m r is nonzero, epsilon!=0
makes this coefficient function nonconstant for every existing q and
both signs. Scalar angular separation after removing F therefore fails.

On the axis cone |ell|<=r floor(s/3), the operator
q^(-1)partial_theta^2 is unbounded in the same fixed ||.||_(rho,tau)
norm, even for a fixed existing q: the unit-norm monomials
rho^(-3j)e^(-tau rj)z^(3j)e^(i rj theta) have output norm r^2 j^2/q.
For 0<loss<tau, its norm from strip tau to tau-loss is at most
4/(e^2 q loss^2). For 0<rho'<rho and tau>=0 its cone norm with
that radial loss is at most 4r^2/[9e^2 q log(rho/rho')^2]. These are
operator tests; no divergence of a canonical column follows from them.

4. Uniform analytic Goursat logs and the full paired boundary map for
supplied data.

Let c=r/3. For R>0 and tau>=0 let X_(R,tau) be the closed complex
Banach space of axis series f=sum_(u>=1,ell) f_(u,ell)z^u exp(iell theta)
with |ell|<=c u on the support and finite norm ||f||_(R,tau).
In particular every f has zero transverse constant term. For every
M>=0 there are rho>0 and C<infinity, depending only on the fixed
model data n,delta,k,kappa,a,a2,epsilon,r, R,tau,M, such that for any
origin and any f_+ in this space of norm at most M the formal branch
G(F x^q exp(q f_+)) has normalized log chi_+ with

    supp chi_(+,u,v) subset {|ell|<=c u},
    ||chi_+||_(rho,tau)<=C.

For independently supplied f_- of norm at most M the branch
G(F y^q exp(q f_-)) has |ell|<=c v and the same bound. These are
common positive radii, uniform in the actual origins, signs, data and
all Taylor cutoffs. The actual analytic branches are zero-free after
division by F x^q or F y^q, and equal exp(q chi_+) or exp(q chi_-).

Here is an explicit q-independent majorant furnishing the constants.
For nonnegative variables x,y set

    J#=(1+4|a|x^3)(1+4|a|y^3), A#=k^2 J#,
    B#=J#[1-(kappa/2)(x+y+|a|(x^4+y^4))]^(-2),
    beta=sqrt(b), c_b=3beta/2+1/2, M_m=beta+c_b/n,
    b_*=b(1+3/n+2/n^2),
    Fmaj(x,y,p)=x[A#/n^2+kappa^2 B#
                  (b_*+(2c M_m+c^2)p+c^2p^2)]/[4(1-p)].

The unique formal solution with nonnegative coefficients of

    H_y=Fmaj(x,y,xH_x), H(x,0)=M x/(R-x)

is analytic on a positive polydisc depending only on these fixed
quantities. It coefficientwise majorizes the Fourier l1 coefficients
of chi_+; H(y,x) does so for chi_-. One may choose any sufficiently
small rho in this polydisc and C=H(rho,rho). The mixed derivative
in the exact equation is essential: with D_x=x partial_x and
L_q=1+D_x/q, on the directional cone the coefficientwise estimate is

    [L_q^(-1)(x B chi_thetatheta/q)]#
                         <=c^2 x B# D_x H.

The inverse acts on the entire product: its coefficient from an input
x^u0 with angular index ell and output exponent u>=u0+1 is
ell^2/(q+u)<=c^2 u0. The minus-branch assertion exchanges the
distinguished exponent only, not the ordered coefficients A,B.

For a supplied pair of sum norm at most M, form both independent
branches and define

    C1(f_+,f_-)=chi_+(theta,t,t)-chi_-(theta,t,t),
    C2(f_+,f_-)=Log a_+-Log a_-
                    +chi_+(theta,xi,ups)-chi_-(theta,xi,ups).

There are a common wall radius s0>0, a finite bound C_out, and a
finite Lipschitz constant L_out depending only on the displayed fixed
data and R,tau,M, for which this pair-valued map is complex Banach
analytic on an open neighborhood of that closed input ball and

    ||C1||_(s0,tau)+||C2||_(s0,tau)<=C_out,
    ||C(f)-C(g)||_(s0,tau;sum)<=L_out||f-g||_(R,tau;sum)

for all supplied pairs f,g in the ball, uniformly in q,sigma and
the coefficient cutoffs. One obtains such constants by applying the
majorant with M+2, taking strict positive output radius margins,
and choosing s0 so that the coefficient norms of xi,ups are strictly
smaller than the resulting rho and ||a_+-1||,||a_--1||<1/2.
No infinite sequence of losses is used. The finite transverse cutoffs
are continuous polynomials in finitely many input coefficients, their
tails converge uniformly on the enlarged ball on this same smaller
output domain, and their Cauchy integrals give the convergent Banach
Taylor expansion and the uniform derivative estimate.

When tau=0, for any fixed t0>0 the directional support gives positive
angular strip t0 after the further fixed distinguished radial loss
rho -> rho exp(-c t0). For the paired wall map shrink both transverse
radii this way before selecting s0, and use ||g||_(t0)=|epsilon|e^(r t0)
in the wall bound. Thus the analytic interpretation never uses a
negative strip. For a=0 the same supplied f on both axes gives the
closed one-axis map B_(q,sigma) with these analytic estimates. For
general a, the analytic assertion here concerns the supplied pair;
it does not infer a bound for Log(M_a h/(F y^q))/q from a field bound.

5. Conditional relation to the canonical target.

If the particular canonical plus-axis logs satisfy
||f||_(R,tau)<=M at common R>0,tau>=0 uniformly in q,sigma, then
||h||_(R,tau)<=R^q exp(qM+tau m)/2. The cone buys a positive strip
when necessary. The fixed-loss S, coordinate inverses, joint change
and physical multiplier (1-kappa X)^(-1/2), where X=(z+w)/2 in the
original coordinates, then give uniform bounds for both complete pure
columns and their full PDE reconstruction. Equivalently they give
the sufficient complete signed-column estimate of fact 652aba28e912217b
with all signs and later independent origins retained; finite input
arrays are handled by linearity after the complete signed columns are
summed. The log bound is sufficient, not claimed necessary.

Assertion 4 does not put the canonical formal zero of (C1,C2) into
any common analytic input ball and supplies no analytic inverse for
its delayed boundary equation. The full lower-degree nonlinear load
remains to be bounded. These statements are local to the exact model,
and assert no general N/X/CB/SC uniqueness theorem, scattering field,
new origin, or physical counterexample.

## proof
# Proof of the full angular supplied-data theorem

This is one whole candidate, with no claim of acceptance before the native
verifier returns. Its dependencies are the actual accepted facts
acf7acdfa8c9fb8b, 652aba28e912217b, c3b12ad171482057,
11da2d95328e9c19, and d4f96bc7e23da36d. No unverified advice is a premise.
No external theorem is imported.

The complete preceding author manuscript is embedded below, byte for byte.
Its opening status and round20 submission-limit sentences describe its
historical creation; they do not assert the current review's outcome.
Its mathematical arguments are part of this proof. The supplements after
the source make the norm, coefficient-cutoff, analytic dependence, and
delayed-current-row details explicit. All its mathematical conclusions are
retained at their stated scope. No source bytes have been edited.

Interpretation conventions, fixed before reading the source:
* The F in its sections1--8 is exp(i sigma mu(q)theta)/(2i), whereas
  Fmaj in section9 is the nonnegative scalar majorant.
* The source's f' in equation(20) means the normalized axis log f_phi.
  Its f'wall means w', the complete primed forcing in the statement.
* Its single inverse N is applied only after Pi_shift and after every
  bottom compatibility condition. Dcal and R' have the definitions in
  the statement and accepted d4f96bc7e23da36d.
* Its phrase comparing the theta-independent scalar system with fact
  d4f96bc7e23da36d means their common subfamily a=0,epsilon=0,
  alpha=2pi/3, with the rescaling printed in that fact. It imports no
  unproved scalar identification outside that subfamily.
* MAIN06 is only the name of a motivating bound. The displayed
  inequality C0+C1q and its equivalence to a normalized bound are proved
  by division by q>=n; no advice file is a mathematical premise.
* In analytic conclusions all evaluated radii lie strictly inside a
  larger convergence domain. Replacing a displayed non-strict radius
  bound by a smaller positive radius is allowed, uses fixed losses
  independent of q, and is made quantitative below.
* A canonical branch has its canonical zero lower pure coefficients.
  The separate supplied-data theorem permits any zero-constant cone
  axis datum and makes no such additional vanishing assumption.

===== BEGIN BYTE-EXACT SOURCE MANUSCRIPT =====
# Full angular branch/log system for the complete circular model

Author max2, round20 continuation AFTER the terminal whole review.
AUTHOR DERIVATION, UNVERIFIED, NOT IN THE ACCEPTED PAYLOAD.
The only round20 native fact is d4f96bc7e23da36d. Its allocated turn
has been released. There is no authorization for another submission.

This is one self-contained continuation toward the COMPLETE signed
canonical-column estimate, not a proof of that estimate. Accepted inputs:
acf7acdfa8c9fb8b (full two-axis Goursat reconstruction),
652aba28e912217b (first-wall S and full E, with fixed-loss estimates),
c3b12ad171482057 (existing origins and full formal cone classification),
11da2d95328e9c19 (joint analytic map, full forced conjugacy).
The already accepted scalar organization in d4f96bc7e23da36d is a
consistency check; the angular equations below are derived directly.

## 1. Entire model and two different branch axes

Fix precisely the original model parameters:
k,kappa>0, alpha in{pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), real a,a2,epsilon, integer r>=1,
D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
g(theta)=epsilon cos(r theta), theta in R/(2pi Z).
Let n in3N be an EXISTING origin with mu(n) a positive integer,
mu(x)=sqrt(1/4+b(x+1)(x+2)), and assume
mu'(x)>=r/3+delta for all x>=n, delta>0.
For q in A_n={q>=n:q in3N,mu(q) a positive integer}, put
m=mu(q), sigma in{+1,-1}, F(theta)=exp(i sigma m theta)/(2i).

No new q or frequency is chosen. q labels an existing canonical column,
whose later independent kernels are zero; in the full solution space
those later kernels remain the other independent input columns.
The arguments below apply to EVERY such q and BOTH sigma.

Use the accepted exact first-wall coordinates

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    JPhi=Phi_+'(x)Phi_-'(y),
    A(x,y)=k^2 JPhi,
    B(x,y)=JPhi[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2).

The full first-wall field W obeys

    4 W_xy+(A+B L)W=0, L=kappa^2(partial_theta^2+1/4),
    W(theta,t,t)=0.                                      (1)

This includes the entire metric/conjugated curvature potential; it is
not the principal symbol. The physical field is recovered by the exact
inverse Phi coordinates and multiplier (1-kappa X)^(-1/2), as in the
accepted facts. No transverse coefficient of A or B is discarded.

Its second wall is the ENTIRE graph

    xi(theta,t)=Psi_+(exp(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups(theta,t)=Psi_-(exp(-i alpha)(t-i a2 t^4-i g(theta)t^5)), (2)

where Psi_+,Psi_- are the inverse Phi germs.

Let h_+(theta,x)=W(theta,x,0) and h_-(theta,y)=-W(theta,0,y).
Both have leading F times their qth power. The sign in h_- is part
of this definition. These two full pure axes are NOT assumed equal.
For a!=0 the functions A and B are generally not symmetric under
x<->y. For example,

    A(x,y)-A(y,x)=8i a k^2(x^3-y^3),
    B(x,y)-B(y,x)=8i a(x^3-y^3)+O(total degree4).           (3)

Thus transposing a solution need not preserve (1). A single scalar
branch and its transpose cannot simply be assumed in the general case.

Let I0 C=(1/4) integral_0^x ds integral_0^y dt C(theta,s,t).
Define the FULL Goursat operator

    Gcal H=sum_(j>=0)[-I0(A+B L)]^j H,
    Y_+=Gcal h_+(theta,x), Y_-=Gcal h_-(theta,y).           (4)

Every angular derivative acts on all coefficients to its right before
any wall evaluation. I0 raises each transverse exponent by at least1;
the sums are finite in every coefficient. The same integration proof
as in fact acf7acdfa8c9fb8b gives

    W=Y_+-Y_-,                                         (5)

because both sides have the same two axes and solve the full PDE (1).
No separation in theta is asserted: g couples Fourier modes through
the complete wall equations, and those modes occur in h_+,h_- and Y_±.

I0 and multiplication by A,B never reduce a transverse exponent, and
theta derivatives do not change either exponent. Hence
Y_+ is divisible by x^q and Y_- by y^q. Their quotients by F x^q,
F y^q have constant term1, respectively. Define the FORMAL scalar logs

    chi_+=(1/q)Log(Y_+/(F x^q)),
    chi_-=(1/q)Log(Y_-/(F y^q)).                          (6)

The coefficients belong to the commutative algebra of periodic
trigonometric polynomials; Log(1+C)=sum_(j>=1)(-1)^(j+1)C^j/j.
Each coefficient is a finite sum. Since all integrated corrections
have one additional x in the plus branch or y in the minus branch,

    chi_+(theta,0,y)=0, chi_-(theta,x,0)=0.               (7)

No zero-free analytic neighborhood is presumed in this formal argument.
The complete field is now an IDENTITY, not a WKB ansatz:

    W=F[x^q exp(q chi_+)-y^q exp(q chi_-)].              (8)

## 2. Exact angular equations, including the finite-q terms

Define, for any scalar formal chi,

    Q_(q,sigma)(chi)=
       chi_theta^2+2i sigma(m/q)chi_theta
       +(1/q)chi_thetatheta-b(1+3/q+2/q^2).              (9)

Then the two full PDEs equivalent to the Goursat branches are

    4(1+x(chi_+)_x)(chi_+)_y
       +(4x/q)(chi_+)_(xy)
       +kappa^2 x B Q_(q,sigma)(chi_+)+x A/q^2=0,       (10+)

    4(1+y(chi_-)_y)(chi_-)_x
       +(4y/q)(chi_-)_(xy)
       +kappa^2 y B Q_(q,sigma)(chi_-)+y A/q^2=0.       (10-)

The functions A,B in BOTH equations have the SAME ordered arguments
(x,y). They are not silently transposed.

Here is a direct derivation fixing every coefficient and sign.
For Y_+=F x^q exp(q chi), one has

    Y_xy/Y=q^2(1/x+chi_x)chi_y+q chi_xy,
    (partial_theta^2+1/4)Y/Y
       =q^2 chi_theta^2+2i sigma m q chi_theta
          +q chi_thetatheta-m^2+1/4.

Use m^2-1/4=b(q+1)(q+2) and multiply the PDE by x/q^2.
The possible 1/x has canceled in (10+). The minus equation follows by
differentiating y^q explicitly; this interchanges only the displayed
transverse derivative factors, not A or B. Every term at finite q
remains, including A/q^2, -3b/q, -2b/q^2 and chi_thetatheta/q.

An equivalent equation BEFORE taking logarithms, useful for auditing
angular order, is obtained by U_+=Y_+/(F x^q):

    4(q+x partial_x)partial_y U_+
      +x[A+B kappa^2((partial_theta+i sigma m)^2+1/4)]U_+=0. (11)

The products in (4) and (11) are differential composition, not evaluation
of L at the initial frequency. Replacing L by its initial eigenvalue
would lose the chi_theta terms in (9), even though the PDE coefficients
themselves are independent of theta.

As an initial coefficient check, use the accepted vanishing of the
canonical pure coefficients at q+1 and q+2. Together with (7), this
removes linear terms in chi_+; (10+) alone would NOT exclude an
arbitrarily prescribed linear pure-axis datum. The mixed coefficient is

    [xy]chi_+=[kappa^2 b(q+1)(q+2)-k^2]/[4q(q+1)].      (12)

The same value holds for chi_-. This follows by inserting chi=c xy
and A(0,0)=k^2,B(0,0)=1 into (10+); the terms linear in x have
4c x+(4c/q)x+[k^2-kappa^2b(q+1)(q+2)]x/q^2=0.
It reduces to the accepted dimensionless scalar coefficient after
Z=kappa x,W=kappa y. Angular contributions first involve the actual
higher coefficients; they are not put to zero by (12).

## 3. Both complete wall equations

At the straight first wall, (8) gives the exact log identity

    chi_+(theta,t,t)=chi_-(theta,t,t).                  (13)

For the second wall define its two units

    a_+(theta,t)=xi(theta,t)/(exp(i alpha)t),
    a_-(theta,t)=ups(theta,t)/(exp(-i alpha)t).

They both have constant term1. Because q in3N and
alpha in{pi/3,2pi/3}, exp(2i q alpha)=1. Dividing the second-wall
equality in (8) by its nonzero leading formal factor and applying
the formal logarithm gives EXACTLY

    Log a_+-Log a_-
       +chi_+(theta,xi,ups)-chi_-(theta,xi,ups)=0.       (14)

All g(theta) terms and all inverse-Phi coefficients are in (2),(14).
The two nonresonant degree characters are in the full axes inside
(6); neither character has been projected away in taking this log.

Conversely, suppose chi_± are formal positive-degree series satisfying
(7),(10±),(13),(14) with the canonical leading term and origin cone.
The two fields in (8) solve (1), and the exponential versions of
(13),(14) impose both full zero wall traces. The origin-cone uniqueness
of fact c3b12ad171482057 then identifies their difference with the
given canonical field, with no later true kernel divided.
Uniqueness of the individual Goursat problems identifies the branches
once their axes are specified. This is an exact formal presentation
of the canonical column; it asserts no analytic solution of this
new nonlinear boundary system.

For theta-dependent wall evaluation, the angular derivatives in (10±)
MUST be applied before evaluation. If H(theta,x,y) is any branch
coefficient function, the chain rule is

    partial_theta H(theta,xi,ups)
      =H_theta+xi_theta H_x+ups_theta H_y,
    partial_theta^2 H(theta,xi,ups)
      =H_thetatheta+2xi_theta H_thetax+2ups_theta H_thetay
       +xi_theta^2 H_xx+2xi_theta ups_theta H_xy
       +ups_theta^2 H_yy+xi_thetatheta H_x
       +ups_thetatheta H_y,                            (15)

where every H derivative on the right is evaluated at(theta,xi,ups).
For Z2=exp(i alpha)(t+i a2t^4+i g t^5),

    xi_theta=Psi_+'(Z2) i exp(i alpha)g' t^5,
    xi_thetatheta=Psi_+''(Z2)[i exp(i alpha)g't^5]^2
                   +Psi_+'(Z2)i exp(i alpha)g''t^5.    (16)

For ups replace Psi_+,Z2,i exp(i alpha) by
Psi_-,W2,-i exp(-i alpha), respectively. Thus retaining theta
derivatives of the wall produces the full g',g'' and mixed derivatives,
with no commuting of a wall substitution past L.

## 4. A closed equation on ONE complete axis, without an extra bulk obligation

The accepted S solves the entire first-wall problem for any plus
axis h. Define the linear pure-axis map

    M_a h(theta,y)=-[S h](theta,0,y).                   (17)

It has identity leading diagonal and retains all theta derivatives
from the full S. It is determined by the stated coefficients A,B;
it is not a freely chosen minus input. Given a single formal axis
log f(theta,x) with positive degree, put

    h_+=F x^q exp(q f), h_-=M_a h_+,
    Y_+=Gcal h_+, Y_-=Gcal h_-,
    chi_± as in(6).                                   (18)

The exact first-wall identities and Goursat uniqueness imply
Y_+-Y_-=S h_+, so (13) holds identically. Equations(4),(17),(18)
are a coefficientwise finite prescription in f; no unknown bulk
function remains outside this prescription. Therefore

    B_(q,sigma)(f)=Log a_+-Log a_-
         +chi_+[f](theta,xi,ups)-chi_-[f](theta,xi,ups)=0 (19)

is an exact CLOSED nonlinear equation for the ONE complete pure axis
log f. The operator Gcal and M_a are full operators, not a finite
Taylor approximation. The coefficientwise definition of B does not
give a uniform bound for an analytic inverse.

The target is: fixed rho,tau>0 and M<infinity independent of q,sigma
such that the particular complete canonical f satisfies
||f||_(rho,tau)<=M. This implies
||h_+||_(rho,tau)<=rho^q exp(qM+tau m)/2.
Then the accepted first-wall S, joint map/inverse and physical
coordinate estimates control the whole field and both axes with
fixed losses. No separate estimate on chi_± away from the pure axis,
or on h_-, is needed after this complete plus-axis bound.

The nonlinear system (19) is per canonical column. An arbitrary sum
of different origin columns can have a vanishing leading angular
coefficient and need not possess this logarithm. We do NOT take the
logarithm of that sum. Once the uniform column bounds hold, the
weighted l1 estimate for all finite input arrays follows by linearity
and the triangle inequality. All later origins and both signs remain.

## 5. Exact passage to the accepted primed axis and preservation of sources

Let u,v be the fixed functions in accepted11da2d95328e9c19 and
phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4). For
h_+=F z^q exp(q f(theta,z)), direct substitution yields the EXACT identity

    f'(theta,z)=Log(1+u(theta)z^3)
       +i sigma(m/q)v(theta)z^3
       +f(theta+v(theta)z^3,z+u(theta)z^4),             (20)
    Tphi h_+=F z^q exp(q f').

There is no q-independent phase assumption. The identity follows
by multiplying three formal units and using their scalar logarithms.
At the first pure excess degree3, the accepted normalized coefficient
gives [z^3]f'=O(1/q), uniformly in both signs and existing origins;
no extension of this one coefficient to all degrees is assumed.

The bounded ratio m/q<=sqrt(b)+(3sqrt(b)/2+1/2)/n and the accepted
fixed-loss coordinate estimates imply: a uniform positive-radius,
positive-strip bound on f yields such a bound on f', and conversely,
after fixed losses. For the inverse map
psi(theta,z)=(theta+Ainv(theta,z),z(1+Binv(theta,z))),
the inverse formula is
f=Log(1+Binv)+i sigma(m/q)Ainv+f' composed with psi.
Take a radius where ||Binv||<1 to bound its logarithm by the convergent
scalar sum. The analogous forward bound uses ||u z^3||<1.
Thus MAIN06's sufficient bound on the complete unscaled log q f'
by C0+C1q is the same sufficient route as a uniform normalized f
bound, up to fixed losses, since q>=n.

For nonzero forcing the already verified source transformations are
unchanged: E'h'=f'wall, a'=Ph',
h'=H'a'+U'f'wall,
(Dcal-R')a'=(I-Z')^-1 N Pi_shift Gamma'f'wall,
with EVERY bottom compatibility condition retained before N and the
last unnormalized residual three degrees higher. Here f'wall is a
forcing, distinct from the primed logarithm f' in (20).

The homogeneous logarithmic wall equality (14) is used only for
canonical zero-source columns. If an arbitrary compatible forcing
still permits the same leading factorization, its exact wall equation
is instead the exponential difference
F[xi^q exp(q chi_+)-ups^q exp(q chi_-)]=fwall(theta,xi);
it is not set to zero. If the leading coefficient is not a formal
unit after extraction, no such scalar log is asserted. This preserves
the complete forced E/J organization without inventing a logarithm
for an arbitrary forcing.

## 6. What the new equations establish and what still needs proof

Equations(4),(6),(10±),(13),(14),(17)--(20) supply the requested
full angular-dependent branch organization with exact operator order,
every finite-q term, both characters and both signs. For a=0 the
coefficients A,B are symmetric, M_a is the identity and
chi_-(theta,x,y)=chi_+(theta,y,x). This follows from transposing
the Goursat solution and first-wall uniqueness; epsilon need not be
zero. For general a the two distinct branches are required by(3).
The theta-independent scalar subcase of (10),(14) is precisely
the accepted d4f96bc7e23da36d logarithmic system after rescaling.

The analytic question has NOT disappeared. The first specific term
missed by replacing the scalar eigenvalue in the new equation is

    kappa^2 x B[
       2i sigma(m/q)chi_theta+(1/q)chi_thetatheta+chi_theta^2]. (21)

It is accompanied on the boundary by every term in (15), not just
theta derivatives at fixed transverse coordinates. The accepted
forward Goursat/S estimates bound a field for supplied analytic
axis data; they do not bound the unknown f selected by (19).
A proof of a fixed-radius analytic inverse/solution estimate for the
complete (19), uniform over existing q and both signs, remains unpaid.

This is a more precise boundary problem, not yet an analytic closure.
Further testing below will retain all these terms instead of replacing
them by a limiting q phase, a row majorant, or absolute paths.


## 7. Exact linearization of the full boundary-log equation

This gives a useful source/derivative audit, rather than assuming a
Banach-space inverse. Let f be a canonical solution of (19), and let
varphi be any formal axis variation of positive transverse degree.
Then delta h_+=q h_+ varphi, and by linearity of M_a,Gcal,S,

    delta W=q S(h_+ varphi).
    D B_(q,sigma)[f](varphi)
      =[S(h_+ varphi)](theta,xi,ups)/Y_-(theta,xi,ups).  (22)

To prove (22), differentiate q^(-1)Log(Y_+/Y_-) at fixed geometry.
On the zero-wall solution Y_+=Y_- at that wall; the difference of
their variations is delta W. The factor q cancels. The quotient
is formal: Y_- has leading F exp(-i q alpha)t^q times a unit, and
the numerator has at least the same transverse order. No analytic
lower bound on the denominator is inserted. Away from a solution,
the derivative is the difference of two branchwise ratios; the
replacement by a single denominator in (22) requires B(f)=0.

Thus the linearized log boundary problem is the COMPLETE accepted
wall operator, conjugated by multiplication by the COMPLETE axis and
division by the COMPLETE common branch trace. Logarithms do not erase
the old J or its angular derivatives. Conversely a finite-norm scalar
log would control the inverse of its axis unit by exp(q||f||), at an
origin-dependent exponential cost already allowed by the target norm.
One cannot use this conditional bound to assume the unknown log is
analytic in the first place.

There is a precise coefficient-level diagonal. Let s>=1 be an excess
degree and suppose all smaller coefficient equations are retained.
A variation delta f_s(theta)z^s has leading
delta h_+=F q delta f_s z^(q+s). The leading coefficient of delta B
at degree s is

    2i sin(s alpha) delta f_s.                         (23)

This determines each nonresonant character directly, retaining BOTH
of them. If s=3j>0, first solve the intervening nonresonant equations
at degrees s+1,s+2. The first resonant diagonal is then at degree s+3.
Put p=q+s. From the accepted Schur diagonal -gind_p T_p, and the
leading output parameter xi=exp(i alpha)t, it is

    -i exp(i s alpha) kappa zeta p/[4(p+1)(p+2)]
       *kappa^2[
          partial_theta^2+2i sigma m partial_theta
                       +b s(2q+s+3)] delta f_s.        (24)

Here no later clean-origin eigenvalue was substituted for the old
state. To check the scalar multiplier, the wall residual is
-gind_p exp(i(p+3)alpha) F q (F^-1 T_p F)delta f_s,
whereas its log residual is multiplied back by
F exp(-i q alpha)t^q q. Their phase ratio is
exp(i(s+3)alpha)=eta exp(i s alpha), and
gind_p=i eta kappa zeta p/[4(p+1)(p+2)].
The q and F factors cancel, giving (24).
Variations of the previously determined data at s+1,s+2 are included
via their nonresonant equations; this is the Schur diagonal, not a
claim about raw equations at a shifted parameter.

For offset frequency l in |l|<=rj, the bracket in (24) has multiplier

    mu(p)^2-(sigma m+l)^2
       =b s(2q+s+3)-2sigma m l-l^2.                    (25)

The accepted strict-cone estimate bounds the corresponding T_p
multiplier below by 3kappa^2 delta sqrt(b) j(p+1).
Multiplying by the absolute scalar in (24) gives at least

    [3kappa^3 zeta delta sqrt(b)/4] j p/(p+2)
        >=[9kappa^3 zeta delta sqrt(b)/20]j             (26)

because p>=3. Hence the inverse of this leading logarithmic diagonal
costs at most a fixed constant/j. This is a consequence of the
ALREADY ACCEPTED resonance inverse, here connected to the exact
nonlinear boundary equation. It is not itself a new analytic estimate:
the entire lower-degree right side of (19) still requires a bound.
In particular no independent later origin is divided by (25);
it concerns only the offset frequencies of the fixed earlier origin.

## 8. Two direct closure attempts and minimal falsification tests

### 8a. Scalar angular separation fails at the actual first nontrivial axis term

The claim tested is that the complete branch could stay theta independent
after only the leading F factor is removed, for epsilon!=0. It fails on
the actual existing-origin column, without choosing another mode.
Use the exact first-origin formula from fact11da2d95328e9c19.
For s in{r,-r} put

    c_q=2q(q+4)/[kappa eta zeta(q+3)],
    gamma_q=4c_q/(q+1),
    Delta_(q,s)=kappa^2[6b(q+3)-2sigma m s-s^2]>0,
    N_(q,s)=c_q kappa^2(-s^2-2sigma m s)
                 -gamma_q(k^2-kappa^2b(q+1)(q+2)).

The coefficient of exp(i s theta) in [z^3]f is exactly

    epsilon N_(q,s)/(2q Delta_(q,s)).                  (27)

There are no lower pure coefficients whose logarithmic products could
alter this degree. Both shifted numerators cannot vanish, since

    N_(q,r)-N_(q,-r)=-4c_q kappa^2 sigma m r !=0.        (28)

Thus for EVERY existing q and either sign, epsilon!=0 makes f_3
nonconstant. This uses the same original parameters, m>0,r>=1 and
c_q!=0. No resonance search or physical construction occurs.
It refutes the proposed scalar angular separation in this subfamily;
it does not refute a genuinely angular log solution.
After the accepted phi the first correction becomes O(1/q), but the
coordinate change does not license deleting all theta derivatives.

### 8b. The finite-q angular second derivative is not a bounded small perturbation
of the fixed analytic coefficient norm

The precise auxiliary claim tested is that multiplication by 1/q
makes partial_theta^2 bounded by a uniform constant on the entire
origin-cone axis algebra at a fixed positive radius/strip. Fix any
EXISTING q and fixed rho>0,tau>=0. For integers j>=1 set

    varphi_j(theta,z)=rho^(-3j)exp(-tau rj)
                         z^(3j)exp(i rj theta).

This is one allowed offset monomial, with
||varphi_j||_(rho,tau)=1 and offset rj at excess degree3j.
But

    ||q^(-1)partial_theta^2 varphi_j||_(rho,tau)
                          =r^2 j^2/q -> infinity.      (29)

Thus a contraction argument that calls chi_thetatheta/q a bounded
small error in THIS same norm is invalid, even at a fixed existing
origin. This is a countertest to an operator estimate on cone data;
these independently varied monomials are NOT asserted to be complete
compatible canonical coefficients, and (29) is NOT a divergence claim.

With a smaller strip tau-sigma0, 0<sigma0<tau, the elementary bound is

    ||q^(-1)partial_theta^2 f||_(rho,tau-sigma0)
       <=4/[e^2 q sigma0^2] ||f||_(rho,tau),             (30)

because sup_(x>=0)x^2 exp(-sigma0 x)=4/(e^2 sigma0^2).
For 0<rho'<rho and tau>=0, the exact offset cone gives instead
||q^(-1)partial_theta^2 f||_(rho',tau)
 <=4r^2/[9e^2 q log(rho/rho')^2] ||f||_(rho,tau).
Indeed the excess-degree-s frequency is at most rs/3, and the radial
factor is exp(-s log(rho/rho')). This also handles a zero input strip
without using a negative strip width.
Neither estimate can be iterated indefinitely while spending a fresh
fixed margin at each coefficient. A successful analytic-scale argument
would have to combine these derivatives with the FULL integral factors,
the delayed boundary diagonal (24), and every signed lower-degree
contribution. Equation(26) alone is insufficient for that purpose.

### 8c. Cauchy solution for supplied data does not solve boundary determination

Treating (10+) as a nonlinear Goursat/Cauchy equation would start with
the arbitrary axis f=chi_+(theta,x,0); (17) then fixes the other axis.
The full S estimates bound the field for supplied analytic f, but leave
(19) as an additional boundary equation with diagonal zero on degrees3j
until the delayed row. The good inverse (26) is only its indicial part.
The next unpaid analytic term is the complete nonlinear lower-degree
right side, including (21), angular wall derivatives (15), and every
nonresonant coefficient needed to reach the delayed row. Dropping those
terms does not produce an estimate for the actual f.

These tests leave the angular boundary-log route worth continuing.
They reject two shortcuts and localize the remaining all-order estimate;
they do not establish that the estimate is false for complete columns.


## 9. A positive uniform bulk-log estimate for SUPPLIED cone-axis data

This is an auxiliary result within this author proof, not a new graph
fact and not an extra obligation after the target axis bound. It tests
whether the full mixed derivative in (10) can repair the isolated loss
in (29). The answer at this supplied-data scope is affirmative.

### 9a. Statement and sharper branch support

Fix the same model, n and an angular strip tau>=0. Let R>0,0<=M<infinity.
For every existing(q,sigma), prescribe a formal plus-axis log

    f(theta,x)=sum_(u>=1,l) f_(u,l)x^u exp(i l theta),
    |l|<=c u whenever f_(u,l)!=0, c=r/3,
    sum_(u,l)|f_(u,l)|R^u exp(tau|l|)<=M.              (31)

This is the OFFSET frequency after removing F, not the physical
frequency sigma m+l. Define the FULL Goursat plus branch using the
axis F x^q exp(q f), the exact A,B of (1), and zero minus-axis datum.
Let chi be its formal normalized log as in (6).

There are rho>0,C<infinity depending only on the displayed fixed data
and R,M, but NOT on q,sigma or the particular f in this ball, such that

    sum_(u>=1,v>=0,l)|chi_(u,v,l)|rho^(u+v)exp(tau|l|)
       <=C.                                         (32)

In particular the normalized Goursat unit has a zero-free analytic
representation exp(q chi) on one common positive polydisc after the
usual smaller domains for differentiation. The identical assertion
holds for the minus branch with y replacing x and its supplied
minus-axis log. It does NOT assume that an unknown canonical axis
already satisfies (31).

The stronger support behind this estimate is

    chi_(u,v,l)!=0 implies |l|<=c u.                  (33)

To prove it, exp(q f) preserves the inequality |l|<=c u by addition
of Fourier indices and x exponents. The conjugated angular operator
(partial_theta+i sigma m)^2+1/4 changes coefficients but not their
offset indices. Multiplication by A,B introduces no angular shift
and adds nonnegative x,y exponents. Every Goursat integration adds
one to each exponent. After division by x^q, its coefficient at
x^u y^v still satisfies (33). Finally the scalar log is a sum of
products of positive-degree terms satisfying the same additive
inequality. This proves (33) for the FULL branch, at every order.
For the minus branch the corresponding bound is |l|<=c v.
The bound is stronger than the previously used total-degree cone.

### 9b. Retaining the mixed derivative reduces the angular loss

Let D_x=x partial_x, L_q=1+D_x/q.
Its formal inverse divides the x^u coefficient by 1+u/q.
Rewrite (10+) EXACTLY as

    L_q chi_y
      =-(D_x chi)chi_y
       -(kappa^2/4)xB[
          chi_theta^2+2i sigma(m/q)chi_theta
             +chi_thetatheta/q-b_q]
       -xA/(4q^2),
    b_q=b(1+3/q+2/q^2).                               (34)

This inversion retains the finite-q mixed derivative chi_xy; dropping
it before estimating would lose the next bound.

For a formal scalar series with periodic coefficients write C# for
the nonnegative series obtained by taking its coefficient Fourier l1
norm with weight exp(tau|l|), coefficient by coefficient in x,y.
Let H majorize chi#. Use nonnegative analytic coefficient majorants

    J#=(1+4|a|x^3)(1+4|a|y^3),
    A#=k^2 J#,
    B#=J# [1-(kappa/2)(x+y+|a|(x^4+y^4))]^(-2).       (35)

They majorize every coefficient of the exact A and B. The binomial
series and the triangle inequality verify this directly.

By (33), |partial_theta chi|# is majorized by c D_x H.
More decisively, retain the multiplier of L_q^-1 in the second
angular derivative term. A coefficient of xB chi_thetatheta/q
coming from chi_(u0,v0,l) has output x exponent u>=u0+1 and
its multiplier after L_q^-1 is l^2/(q+u). Consequently

    [L_q^-1(xB chi_thetatheta/q)]#
                  is majorized by c^2 x B# D_x H,     (36)

because l^2/(q+u)<=c^2 u0^2/(q+u)<=c^2 u0.
This is an exact coefficient inequality on the stronger cone, not
a same-norm bound for the isolated derivative in (29).

Put beta=sqrt(b), c_b=3beta/2+1/2,
M_m=beta+c_b/n and b_*=b(1+3/n+2/n^2).
Then m/q<=M_m and b_q<=b_* for q>=n. The remaining ordered terms
in (34) have the coefficient majorants

    [L_q^-1((D_x chi)chi_y)]# <= (D_x H)H_y,
    [L_q^-1(xB chi_theta^2)]# <=c^2 x B#(D_x H)^2,
    [L_q^-1(2i sigma m xB chi_theta/q)]#
                                  <=2c M_m xB# D_x H,
    [L_q^-1(xB b_q)]# <=b_* xB#,
    [L_q^-1(xA/q^2)]# <=xA#/n^2.                      (37)

For the drift, its multiplier is 2m/(q+u)<=2M_m; for all other
printed terms the multiplier q/(q+u) is at most1. Products use
the Fourier norm algebra inequality. No angular derivative of B
is suppressed: B is theta independent in the EXACT first-wall
coordinates being used here. The full theta-dependent wall is
imposed later, not inside this inversion.

### 9c. An analytic scalar majorant proved by characteristics

Choose the initial majorant

    H(x,0)=h0(x)=M x/(R-x).

Each axis coefficient in (31) is at most M R^(-u), so h0 majorizes it.
For a scalar p define the analytic nonnegative function

    Fmaj(x,y,p)
      =x [A#/n^2+kappa^2 B#
          (b_*+(2c M_m+c^2)p+c^2 p^2)]/[4(1-p)].

Consider the scalar equation

    H_y=Fmaj(x,y,xH_x), H(x,0)=h0(x).                  (38)

This is one q-independent majorant. Its formal Taylor coefficients
are nonnegative: expand (1-p)^-1, and solve successively in y.
All derivatives of a nonnegative Taylor series and all products in
this equation preserve nonnegative coefficients. Its formal solution
is unique by that recursion. Equivalently,
(1-D_xH)H_y equals exactly the sum of the right majorants in(36)--(37).

Here is an explicit local analytic existence argument, so no external
analytic Cauchy theorem is used. For initial parameter s, solve the
three ordinary equations in the complex variable y,

    X_y=-X (Fmaj)_p(X,y,P),
    P_y= X (Fmaj)_x(X,y,P),
    U_y= Fmaj(X,y,P)-P(Fmaj)_p(X,y,P),                 (39)
    X(s,0)=s, P(s,0)=s h0'(s), U(s,0)=h0(s).

Choose a sufficiently small positive a0<R/4 so that
|s h0'(s)|<1/8 for |s|<=2a0. Choose a preliminary positive y disk
on which the fixed majorants (35) are analytic for |X|<=3a0.
On the closed smaller domain |X|<=3a0,|P|<=1/4, the right side
of (39) and its first derivatives are bounded by finite constants.
The U variable does not occur in that right side.

On a sufficiently small y disk, Picard's integral map for (39)
maps the ball with |X-s|<=a0/4, |P-s h0'(s)|<=1/16
and a fixed positive U margin into itself. Shrink the y radius so
its Lipschitz constant in the corresponding scaled sup norm is at
most1/2. These inequalities follow by multiplying the bounded
vector field, and respectively its bounded derivative, by the y
radius; every needed margin is positive. Iteration starting from
the analytic initial data converges geometrically and uniformly
on the product of the closed s and y disks. Each iterate is
holomorphic (the integral is along the segment from0 to y);
the limit is holomorphic on their interiors and solves (39).
All choices use only Fmaj,h0 and not q or sigma.

After one further shrink in y, the displacement X(s,y)-s is as
small as needed on |s|<=2a0. Its s derivative on |s|<=a0 is then
less than1/4 by the coefficient/Cauchy derivative bound. For
|x|<=a0/2 the iteration

    s_(new)=x-[X(s_(old),y)-s_(old)]

is a contraction on |s|<=a0, with image there after the same
displacement bound. Its limit s=s(x,y) is jointly holomorphic
and solves X(s(x,y),y)=x. This constructs the needed inverse
rather than assuming it.

Set H(x,y)=U(s(x,y),y). To check that this solves (38), note
X is s times a nonzero analytic unit (its first equation in(39)
has the factor X), and P is also divisible by s. Hence P/X is
analytic near s=0. Differentiation of (39) gives

    partial_y[U_s-(P/X)X_s]=0.

Indeed (P/X)_y=(Fmaj)_x+(P/X)(Fmaj)_p; substituting X_sy and
U_sy cancels all terms, including both p derivatives of Fmaj.
At y=0 the bracket is h0'(s)-(s h0'(s)/s)=0.
It follows that H_x=P/X. Holding x fixed and using X_y from(39)
then gives H_y=Fmaj. Its analytic Taylor coefficients equal the
unique nonnegative formal coefficients of (38).

Choose a fixed rho>0 inside both obtained disks, small enough
that the nonnegative Taylor series of H converges at(rho,rho).
Then C=H(rho,rho) is finite. All constants depend only on the
fixed data and R,M.

### 9d. Comparison and exact scope

Compare chi# with H by total transverse degree, retaining the
given v=0 axis coefficients. For v>=1, the coefficient of
chi_(u,v) in L_q chi_y is v(1+u/q), which is positive.
Every nonlinear occurrence of chi on the other side of (34)
has smaller total degree when that coefficient is solved:
D_x chi has positive degree, and the other differentiated
unknown is multiplied by it; every potential/angle term has
the extra factor x and is then integrated once in y.
Thus (36)--(38) give coefficientwise induction chi#<=H.
The induction also covers all finite Taylor cutoffs consistently.
Summing at(rho,rho) proves (32).

When tau=0, (33) also supplies an actual positive angular strip after
one fixed transverse loss: for any t0>0, replace the distinguished
radius rho by rho exp(-c t0), and exp(t0|l|) is absorbed termwise.
Thus no negative strip width or assumed Fourier analyticity is used
in the analytic interpretation of (32).

This proves, internally, a q-independent normalized Goursat-log
estimate from supplied analytic cone-axis logs. In particular it
does not repeatedly spend a new strip or radius at every coefficient.
The positive first-order majorant carries all orders at once.

For a=0 the first-wall map M_a is the identity, so the SAME supplied
axis f controls both branches. Consequently (31) makes the full
nonlinear second-wall expression (19) analytic and uniformly bounded
on a sufficiently small positive wall radius, for all q,sigma.
Use |xi|,|ups| bounded by
|t|+|a2||t|^4+|epsilon|exp(r tau)|t|^5 in that subcase and choose
this smaller than rho. The geometric log units are analytic after
their norms are made less than1. This gives an actual analytic
boundary operator on a scale of radii for supplied data, not just
a formal notation.

For general a, (32) applies separately to each supplied axis log.
It does not assert an independent uniform bound for the unknown
minus-axis log obtained from M_a, nor introduce such a bound as a
new requirement after the primary complete plus-axis target.
The already accepted S still gives the entire FIELD once that
primary target holds. The new lemma is a positive tool for studying
the boundary equation, and in the flat-first-wall subfamily it
controls both branch logs directly.

The remaining step, even for a=0, is to show that the particular
canonical f selected by (19) lies in a ball (31) with common R,M.
Uniform boundedness of the boundary operator on supplied analytic
data is NOT a right inverse estimate for its resonant equation.
The nonlinear lower-degree boundary loads and their signed
cancellations still need a uniform analytic estimate.


### 9e. The full TWO-axis boundary-log map is analytic on supplied-data balls

The preceding estimate applies to the general curved first wall without
needing to estimate M_a. Keep TWO supplied axis logs f_+,f_- in the
cone algebra (31), with the sum of their norms at most M. Construct
their full branches by (4),(6). On fixed smaller positive wall radius,
define the paired boundary operator

    C1_(q,sigma)(f_+,f_-)
       =chi_+(theta,t,t)-chi_-(theta,t,t),
    C2_(q,sigma)(f_+,f_-)
       =Log a_+-Log a_-
          +chi_+(theta,xi,ups)-chi_-(theta,xi,ups).     (40)

There is a fixed positive output radius and a finite bound for BOTH
outputs, independent of q,sigma and the supplied pair in the ball.
This retains arbitrary a, not just a=0.

Indeed the majorants A#,B# in (35) are symmetric in x,y even though
the exact A,B are not. The same rho,C in (32) controls the plus
branch and the transposed estimate for the minus branch. The fixed
analytic inverse Phi maps and complete g(theta) have finite coefficient
norms on sufficiently small domains. Choose one wall radius so the
norms of xi,ups are at most rho and the norms of a_+-1,a_--1 are
at most1/2. Coefficient substitution and the Fourier norm algebra
then bound each evaluated chi by C, and each unit logarithm by
sum_(j>=1)(1/2)^j/j. The first wall has even simpler substitution.
No angular derivative is moved through these substitutions.

The dependence on the pair of supplied logs is analytic with a
uniform Lipschitz bound after the SAME fixed losses. Here is an
explicit argument for the bound, not an assumption about an inverse.
Apply (32),(40) with the enlarged input bound M+2. For a center in
the M ball and a cone direction v of norm1, each coefficient of
chi[f+z v] is a polynomial in z: at a fixed degree both the
exponential, the Goursat recurrence and the formal logarithm have
only finitely many terms. All these coefficients converge to an
output of norm at most the same fixed C for |z|<=1.
Coefficientwise Cauchy integration on |z|=1 therefore gives a
directional derivative of output norm at most C, on any still
smaller fixed output domain if needed for absolute convergence
of all coefficient sums. Uniform convergence justifies passing
from the polynomial cutoffs to this integral. Apply this bound
along the line segment between two inputs in the M ball to obtain
a Lipschitz constant independent of q and sigma. Repeated Cauchy
integration gives the corresponding convergent local power series
in finite collections of input directions. More explicitly, the universal
H majorant bounds the entire output tail beyond any transverse cutoff
uniformly on this enlarged input ball. The cutoff outputs are continuous
polynomials in finitely many input coefficients. Their Cauchy integrals
therefore converge in output norm to continuous homogeneous Taylor
coefficients. The order-j coefficient in a direction v is bounded by
C||v||^j; for ||v||<1 the remainder is at most
C||v||^(N+1)/(1-||v||). This proves local Banach-space analyticity
directly, as well as consistency at every cutoff.

This proves a positive analytic estimate for the actual COMPLETE
boundary-log operator on supplied data, including the two distinct
branches, the full original geometry and finite-q terms. The
canonical log pair is the particular formal zero of (40) with the
given origin convention. The proof does NOT show that this zero
belongs to the supplied analytic ball, nor give a uniformly bounded
right inverse of (40). On the solution its derivative retains the
complete wall operator as in (22). A bound on an operator for
supplied data is not a bound on its formal kernel parametrization.

This last distinction is the precise remaining step: construct or
bound the particular signed canonical zero of (40), rather than
assume an analytic ball before proving the axis norm. One may
equivalently use the closed one-axis form (19), with M_a kept exact.
The paired formulation introduces no additional bulk-log obligation
after that axis norm; it is an analytic formulation for determining
the data before the already accepted field reconstruction.

===== END BYTE-EXACT SOURCE MANUSCRIPT =====

# Supplements completing the stand-alone proof

## A. Application of the accepted predecessors

Fact c3b12ad171482057 applies with a_1=a, the identical a2,alpha,k,kappa,
epsilon,r,b,n,delta. The assumed derivative inequality holds for every
existing q>=n. Thus its formal canonical columns and uniqueness apply
to both leading signs, and its cone bound excludes every later actual
kernel from an earlier origin's forced cone. In particular at
p=q+3j, j>=1, and |ell|<=rj,
\[
 \mu(p)-|\sigma m+\ell|\ge3\delta j,\qquad
 \kappa^2(\mu(p)^2-(\sigma m+\ell)^2)
 \ge3\kappa^2\delta\sqrt b\,j(p+1).
\]
The second inequality uses mu(p)>=sqrt(b)(p+1). No angular inverse
appears outside this cone. The uniqueness argument also works for
the whole interval of integer offsets in this display: if a first
nonzero difference occurred, its next delayed compatibility would be
T_p times its harmonic coefficient, with a strictly positive multiplier.
The constructed canonical column has the finer r-lattice support.

Fact 652aba28e912217b gives precisely the coordinate germs, full S,
M_a, E=I-Cwall-Jwall, Schur diagonal, and analytic fixed-loss
reconstruction in the statement. Their variables x,y here are that
fact's xi,ups. Its equations(4)--(7) include both pure coordinates
and the complete field; using them makes no separate analytic assumption
on the unknown minus log. The Goursat uniqueness used in the source
is the double-integration argument of fact acf7acdfa8c9fb8b, also
repeated in source sections1--2 for the present coefficients A,B.
The original potential is simply replaced by its exact transformed
A+B L and both integrations still raise both transverse exponents.

Fact 11da2d95328e9c19 supplies the particular common phi, its analytic
inverse and fixed-loss bounds, its first response, and the full forced
Schur conjugacy. The slope hypothesis implies sqrt(b)>=r/3+delta by
letting the real variable tend to infinity in mu', so 9b-r^2>0.
The exact first shifted numerators in source(27) follow by dividing
that fact's first-axis response by Fq. The quartic pure-coordinate
correction has zero angular shift and does not change these two
shifted numerators.

Fact d4f96bc7e23da36d supplies the complete all-gap differential right
factorization and its actual forcing transformation, used here only
as a retained source identity. Its bottom range is exactly degrees
below n+3 after Gamma'; N shifts by three and divides by gind_p only
for positive resonant p. None of these facts is being resubmitted.
The new conclusion is the complete angular logarithmic organization
and its uniform supplied-data analytic estimate.

## B. Delayed indexing and the exact derivative, including s=3

The derivative source(22) is computed before any Taylor elimination.
Indeed delta h=q h varphi, delta(Y_+-Y_-)=q S(h varphi), and
delta B=q^(-1)(delta Y_+/Y_+-delta Y_-/Y_-).
At a homogeneous solution the two denominators on the wall coincide,
which proves the formula. The denominator is a formal unit after
its displayed leading power and frequency have been extracted.

For completeness fix s>=1 and vary f_s alone at the first changed
degree, also varying subsequent nonresonant coefficients as required
by their own equations. Let p=q+s. The initial axis variation is
qF varphi_s z^p. Its leading first-wall field is
qF varphi_s(x^p-y^p). Dividing its leading second-wall trace by the
common leading qF e^(-iq alpha)t^q gives
\[
 e^{iq\alpha}(e^{ip\alpha}-e^{-ip\alpha})\varphi_s
 =2i\sin(s\alpha)\varphi_s.
\]
This proves the unshifted nonresonant diagonal, with both characters.

Now take s=3j>0. Use the actual Schur diagonal of E, at input degree
p and output degree p+3: it is -gind_p T_p. The earlier output
coefficients are all retained; its two intervening nonresonant rows
are solved before this delayed row is normalized. In the parameter t
the leading output substitution is z=e^(i alpha)t, so this coefficient
is multiplied by e^(i(p+3)alpha). Since
\[
 F^{-1}T_pF
 =\kappa^2[\partial_\theta^2+2i\sigma m\partial_\theta
                       +b s(2q+s+3)]
\]
and e^(i(s+3)alpha)=eta e^(is alpha), division by the leading trace
gives exactly source(24) and the statement.

Here is why the complete background multiplications do not change
this diagonal. The canonical f has f_1=f_2=0. Multiplying by exp(qf)
can change the first axis variation at degree p+3 only by an additional
resonant axis coefficient, whose unshifted wall diagonal is zero.
All other added axis terms have degree greater than p+3 or are the
two nonresonant coefficients already retained in the Schur elimination.
When converting delta W into delta B, a nonconstant term of the inverse
common trace can affect the first delayed coefficient only through a
smaller output coefficient. Those outputs vanish after the preceding
equations have been retained. The same reasoning handles the lower
terms of the wall reparametrization. Thus the normalization has used
the actual current row, not a new clean-origin row.

For s=3 specifically, p=q+3 and the row is excess degree6.
The nonresonant equations used are excess degrees4 and5; the
excess-degree3 origin compatibility is already retained and zero,
because T_qF=0. Degree6 does not determine a new f_6 through its
unshifted diagonal, which is again zero; it determines f_3 through
the delayed diagonal. This is the first instance of the stated
triangular convention. In general the row s+3 determines f_s while
the new resonant coefficient at s+3 is left for its later row.

On the permitted cone the diagonal's norm is bounded below by
\[
 {3\kappa^3\zeta\delta\sqrt b\over4}j\,{p\over p+2}
 \ge {9\kappa^3\zeta\delta\sqrt b\over20}j .
\]
Its diagonal Fourier inverse has precisely the reciprocal upper
bound on every Fourier l1 strip norm. This estimates the indicial
operator only; the full right side still contains all lower rows.

## C. Common constants and a complete construction of the majorant

In source section9, the symbol C# for a series means taking the
Fourier l1 norm coefficient by coefficient, with weight e^(tau|ell|).
The positive majorants A#,B# do not use q,sigma or the datum.
Products obey the coefficientwise Fourier convolution inequality.
The source's directional support induction applies first to the
exponential, then to the full double integration, and then to the
formal logarithm; it therefore holds without an analytic assumption.

For L_q^(-1)(x B chi_thetatheta/q), each coefficient contribution has
factor ell^2/(q+u), where u is the exponent of the entire output
product. The input has exponent u0 and |ell|<=c u0, whereas u>=u0+1.
Hence ell^2/(q+u)<=c^2 u0, including u0=0. For the other terms
q/(q+u)<=1 and 2m/(q+u)<=2M_m. These are estimates of the ordered
whole products; L_q^(-1) is not commuted through B. The resulting
single first-order majorant is exactly Fmaj in the statement.

Here are explicit choices behind its analytic construction. Fix an
input bound M0 (use M0=M for the branch bound, M0=M+2 for the map).
Let h0(x)=M0 x/(R-x). Choose a0>0 with 3a0<R and with
|s h0'(s)|<=1/8 for |s|<=2a0. Decrease a0 until the denominator
of B# stays nonzero on |X|<=3a0 and |y|<=3a0; these choices are
possible as a0 tends to zero. Choose a closed smaller positive
y-disk and |P|<=1/4. The analytic vector field
\[
 (-X F_p,\ X F_x,\ F-PF_p)
\]
and its first derivatives have finite bounds on this compact domain;
F here is Fmaj. Give X,P,U the positive margins a0/4,1/16,1
around s,s h0'(s),h0(s), respectively. A sufficiently small
positive y-radius makes the integrated vector-field bounds smaller
than these margins and its Lipschitz bound in this scaled sup norm
less than 1/2. The straight complex integration path has length at
most this radius. Picard iteration is therefore a contraction, and
its iterates are jointly holomorphic in s,y. Geometric uniform
convergence, or the coefficient Cauchy formula on smaller circles,
makes its limit jointly holomorphic.

The first ODE gives X=s times an analytic nonzero unit, explicitly
the exponential of -integral F_p dy. The second and initial P show
P is divisible by s. Thus Q=P/X is analytic. Differentiating gives
\[
 Q_y=F_x+QF_p,\quad
 (X_s)_y=-X_sF_p-X(F_{px}X_s+F_{pp}P_s),
\]
\[
 (U_s)_y=(F_x-PF_{px})X_s-PF_{pp}P_s=(QX_s)_y.
\]
The identity U_s=QX_s holds initially and hence throughout.
On |s|<=a0, the derivative of X-s is at most 1/4 after shrinking
the y-radius: the Cauchy derivative bound follows from its arbitrarily
small uniform displacement on the larger |s|<=2a0 disk. Also make
that displacement at most a0/4. For |x|<=a0/2, the iteration
s=x-(X(s,y)-s) preserves |s|<=a0 and contracts by at most 1/4.
Its analytic limit s(x,y) is the required inverse. Set H=U(s(x,y),y).
Then H_x=P/X and, at fixed x, H_y=Fmaj(x,y,xH_x).
This proves analytic existence internally.

The formal coefficients of H are determined successively by y
degree over the formal x-series algebra. The unit 1-D_xH is
invertible there because H(0,y)=0. All coefficients are nonnegative:
h0 is nonnegative, differentiation and multiplication preserve this,
and (1-D_xH)^(-1) has the positive geometric expansion.
The analytic and formal solutions coincide by that recursion.
A smaller closed polydisc therefore gives a finite value H(rho,rho).
All choices depend on the stated fixed quantities and M0, not on q,
sigma, or an individual supplied datum. Zero M0 causes no exception.

For chi the coefficient of x^u y^v with v>=1 is solved with the
positive denominator v(1+u/q). Every nonlinear occurrence on the
other side has lower total degree: the product (D_x chi)chi_y
has two positive-degree inputs; the angle and potential terms
gain x before y integration. This proves the coefficientwise
comparison by total degree and also at every finite cutoff.
The exact minus equation repeats this argument with D_y and x
integration, using the symmetric A#,B# as majorants but retaining
the original A(x,y),B(x,y). There is no transposition assumption
about the actual PDE.

Since chi converges, exp(q chi) converges for each actual q and
has no zeros. Its formal coefficients are those of the Goursat
quotient, so it is its analytic representative. On smaller transverse
domains and strips, termwise differentiation is justified by geometric
and exponential coefficient margins. If tau=0, the proved support
gives that positive strip after a single distinguished radial loss.
It follows that this representative satisfies the complete PDE,
rather than only its integrated formal identity.

## D. Uniform boundary tails and Banach analyticity in detail

Fix tau>=0 and use the H obtained with input bound M+2. Choose
rho1>rho>0 inside its convergence polydisc. The elementary inverse
coordinate coefficient formula of fact 652aba28e912217b, assertion1
with p=1, gives the nonnegative majorant
\[
 \psi_*(z)=\sum_{j\ge0}{1\over 3j+1}{4j\choose j}|a|^j z^{3j+1}
\]
for both Psi_+ and Psi_-. It converges at some positive radius,
by the inverse-coordinate bound of that fact (or by
binom(4j,j)<=16^j). Set
\[
 X_*(t)=\psi_*(t+|a2|t^4+|\epsilon|e^{r\tau}t^5),\qquad
 A_*(t)=X_*(t)/t-1 .
\]
These have nonnegative coefficients. Both wall coordinate coefficient
norms are dominated by X_*, and both unit deviations a_+-1,a_--1
by A_*. Choose s1>0 so that X_*(s1)<rho and A_*(s1)<1/2; also
s1<rho. This is possible because X_*(t)=t+O(t^4) and A_*(0)=0.

The scalar series
\[
 Z(t)=2H(t,t)+2H(X_*(t),X_*(t))
                   +2\sum_{j\ge1} A_*(t)^j/j
\]
is a coefficientwise majorant for the sum of the Fourier l1
coefficients of the two boundary outputs, uniformly for every
supplied pair in the M+2 ball and all q,sigma. Every substitution
used here raises total degree, since X_*(0)=0. Z(s1) is finite.
Taking s0=s1/2, the output tail above transverse degree N has
norm at most 2^(-N)Z(s1). This explicitly proves the uniform
tail statement in the source, including the full analytic wall
composition and the geometric logarithms.

At a fixed transverse cutoff N, each output depends polynomially
on only the input coefficients of degrees at most N; there are
finitely many of them because |ell|<=cu. Exponentials and logarithms
of positive-degree series have finite coefficient expansions.
The ordered Goursat recurrence has finitely many integrations at
that cutoff. All these coordinate evaluations are continuous on
X_(R,tau). The cutoff output is therefore a continuous polynomial
map into the finite-dimensional cutoff output space. Its degree
can depend on N and q; neither needs to be bounded in this argument.

Consider any center f in the pair ball of radius M and any direction
v of pair norm 1. For |z|<=1 the input f+zv belongs to the M+1 ball
and hence the M+2 ball on which the common majorant holds.
The finite-cutoff polynomial maps converge uniformly in output
norm on this z-disk by the tail bound. Their coefficient Cauchy
integrals on |z|=1 converge in output norm. In particular the
first derivative has norm at most Z(s1), uniformly in f,q,sigma.
Integrating that derivative along the segment between two inputs
in the convex M ball proves the stated Lipschitz bound.

For full Banach analyticity, the j-th Cauchy coefficient at a center
is a continuous j-homogeneous polynomial in the direction, being
the uniform limit on the unit direction ball of those of the
cutoff maps. Continuity and the polynomial identity follow either
by passing the finite polarization formula to the uniform limit
or by taking the same finite multivariable Cauchy integrals.
Its diagonal value at v has norm at most Z(s1)||v||^j.
The sum converges uniformly for ||v||<=eta0<1, and its remainder
beyond order J is at most
Z(s1)||v||^(J+1)/(1-||v||).
This proves a norm-convergent local Banach power series and equality
to the boundary map. The same construction with centers in the
open M+1 ball uses a direction circle smaller than 1 when needed,
still inside M+2. Thus it supplies an open neighborhood of the
closed M ball, all at the same output radius s0 and width tau.

For tau=0, first replace both transverse radii rho1,rho by smaller
ones multiplied by exp(-c t0), for any fixed t0>0. For chi_+,
e^(t0|ell|)<=e^(c t0 u) is paid by that x-radius loss; for chi_-
the y-radius pays it. Shrinking both pays both. Carry out the
preceding wall-majorant construction with |epsilon|e^(r t0).
It proves joint analytic outputs on a positive strip without
requiring strip analyticity of the original zero-strip datum.
Every loss here is fixed once; none is iterated with coefficient
degree or origin q.

## E. Conditional canonical reconstruction and scope

For a canonical f, exp(q f) has norm at most exp(q||f||) in the
coefficient Banach algebra, while ||F z^q||=R^q e^(tau m)/2.
This proves the stated conditional axis bound. A zero-strip
canonical f has |ell|<=c s at excess degree s, so the same radial
argument first supplies a positive strip with no q-dependent
constant. The original axis h also satisfies the physical cone
|frequency|<=mu(degree), by the slope inequality.

The fixed-radius first-wall estimates of fact 652aba28e912217b
then bound S h and its minus-axis restriction. Its coordinate
inverse estimates and the analytic physical multiplier recover
the original field, with fixed losses only. If necessary the
factor e^(tau m) is absorbed in the allowed origin weight, or
in a larger exponential base using m<=sqrt(b)q+c_b. Fact
11da2d95328e9c19 supplies the same statement in the primed
coordinates. This is exactly the sufficient complete-column
norm of the statement. Linearity extends those complete signed
column bounds to finite origin arrays; no logarithm of a sum
is used. All later independent origin coordinates remain inputs.

Nothing in the Picard argument, the boundary-map Cauchy argument,
or the indicial estimate asserts that the canonical formal log
is a supplied datum in a common norm ball. The full nonlinear
lower-degree boundary load is still required for that conclusion.
This is the only conditional arrow asserted here, and no positive
statement about convergence of the canonical zero or the global
uniqueness target is part of this theorem.

## intuition
The finite-q mixed derivative retains an exact multiplier (1+D_x/q)^-1. Directional frequency support turns the angular second derivative into one radial derivative, allowing a q-independent analytic characteristic majorant for supplied logarithmic axes. The full nonlinear walls, signed column structure and source transformations remain; canonical zero containment is not inferred.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current human-authorized STAGE04 — 20261011T164627Z

The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/3a277d1db76a1842.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 652aba28e912217b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Analytic first-wall reduction and the complete second-wall operator

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Let a,a2,epsilon be real
and r a positive integer. Put

    g(theta)=epsilon cos(r theta), D=a2-eta a<0,
    b=-8D/(kappa^3 zeta)>0, L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Let z=X+iY,w=X-iY be independent complex variables, and let
H_p=(z^p-w^p)/(2i), C_p=(z^p+w^p)/2. Consider the coefficientwise
system for a formal series V with smooth complex periodic coefficients,

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5))=0.       (1)

Fix an EXISTING n in3N={3,6,9,...} with mu(n) a positive integer,
and suppose mu'(x)>=r/3+delta for all x>=n, for a fixed delta>0.
All full solutions discussed below vanish in degrees below n. Let
A_n={q>=n:q in3N,mu(q) is a positive integer}. The canonical columns
V^(q,sigma), q in A_n, sigma in {+1,-1}, are the formal columns of
fact c3b12ad171482057: leading term exp(i sigma mu(q)theta)H_q,
with degree-d support in |ell-sigma mu(q)|<=r floor((d-q)/3).
Every later kernel parameter of both signs is retained in their full
coefficientwise product. No infinitude of A_n is assumed.

For F=sum F_(u,v,ell)z^u w^v exp(i ell theta), define

    ||F||_(rho,tau)=sum |F_(u,v,ell)|rho^(u+v)exp(tau|ell|).

For a scalar theta function use ||F||_tau=sum|Fhat(ell)|exp(tau|ell|).
The same coefficient norms are used in every transverse coordinate.
The pure projection pi keeps z-only and w-only monomials; since all
series here vanish below n>=3, there is no constant to count twice.

The following is one reduction theorem for this exact local model.

**1. Both pure coordinates and the complete first-wall inverse.**
Define Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4 and their
inverse germs Psi_+,Psi_-. Then

    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups))

straightens the first wall exactly to xi=ups. The full transformed
PDE is

    4 W_(xi ups)+(Acal+Bcal L)W=0,
    JPhi=Phi_+'(xi)Phi_-'(ups), Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).     (2)

Its exact second wall is

    xi2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).        (3)

If pi V=sum_p(h_p^+ z^p+h_p^- w^p), the two pure outputs satisfy

    tilde h_d^+=sum_(p+3j=d)binom(p,j)(i a)^j h_p^+,
    tilde h_d^-=sum_(p+3j=d)binom(p,j)(-i a)^j h_p^-,
    h_d^+=sum_(p+3j=d)(p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^-=sum_(p+3j=d)(p/d)binom(d+j-1,j)( i a)^j tilde h_p^-.
                                                               (4)

At every finite cutoff the forward substitution is bounded by the
radius change s->s+|a|s^4. If |a|u^3<1/4 and 0<s<=u-|a|u^4,
the inverse substitution has norm at most1 from radius u to radius s.
These bounds hold for the full series and both pure outputs separately,
with constants independent of the cutoff or origin degree. The maps
preserve every origin cone and all its independent kernel coordinates.

For h(theta,xi) vanishing at xi=0 define, coefficientwise,

    R F=(1/4)int_ups^xi ds int_0^ups dt F(s,t),
    S h=sum_(j>=0)(-R(Acal+Bcal L))^j[h(xi)-h(ups)].     (5)

This is the unique full formal solution of (2) with W(xi,0)=h(xi)
and W(t,t)=0. It determines the other pure axis as well. For rho>0
so small that kappa(4rho+|a|(4rho)^4)<1 put

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)],
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

For each Fourier mode and for tau>Sigma_rho, respectively,

    ||S_ell h_ell||_rho <=sum_p |h_(p,ell)|(3rho)^p
       sum_(j>=0)(3M_ell rho^2/4)^j/[j!(p+1)_j],
    ||S h||_(rho,tau-Sigma_rho)<=C_rho||h||_(3rho,tau).  (6)

Here (p+1)_j=(p+1)...(p+j), with value1 at j=0. Both estimates are
uniform at finite cutoffs. On data with |ell|<=mu(p) in degree p>=n,
set beta0=sqrt(b), c_b=3beta0/2+1/2,

    chi=3rho^2 J_rho kappa^2 B_rho b/4,
    D_rho=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]+2chi.

Then for every tau>=0,

    ||S h||_(rho,tau)<=exp(D_rho+c_b tau)
                  ||h||_(3rho exp(chi+beta0 tau),0).    (7)

Thus the estimate starts with one full pure axis and controls the
entire field, including the other pure axis, after fixed losses.

**2. The actual residuals transform with the state.**
The finite residuals in this assertion are defined by the complete
recurrence of fact9186596065d1c965, with its canonical inverse
I(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)]. At nonresonant degrees
both wall values fix the two harmonic coefficients. At a degree p
in3N the first wall fixes the C_p coefficient, the A_p H_p coefficient
is retained as an amplitude, and the entire second-wall residual is
retained. In particular no PDE source is projected out.

Let U_(d,p) be the response to A_p=F and all other resonant amplitudes
zero under that recurrence, without imposing the retained resonant
residuals. It gives V_d=sum_(p<=d)U_(d,p)A_p. Normalize the residual
at degree p+3 by

    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)],

to write Eraw=(diag(T)-Braw)A. Right-divide each current older column
by T_p and replace its quotient times T_p A_p by the ENTIRE earlier
row, in decreasing order of p. This finite algorithm defines Bred
and a strictly lower triangular quotient matrix Qres, with

    Eraw=(I-Qres)Ered, Ered=(diag(T)-Bred)A.            (8)

No angular inverse or kernel deletion occurs in this operation. Every
forcing transforms by the same matrix I-Qres.

The pure-coordinate change(4) defines a finite lower triangular
matrix M by tilde A=M A, where tilde A_d=i(tilde h_d^+-tilde h_d^-)
at resonant degrees. It has diagonal I and

    M_(p+3,p)=0, M_(p+6,p)=a^2 p(p+7)I/2.

Transforming the ENTIRE residual gives

    tilde E=M Ered=(diag(T)-Bstar)tilde A,
    Bstar=([diag(T),M]+M Bred)M^(-1),
    Eraw=(I-Qres)M^(-1)tilde E.                         (9)

In the full cosine model, on inputs supported in |ell|<=mu(p),

    Bred_(p+6,p)=-6a^2 b kappa^2 p^3 I+O_op((p+1)^2),
    Bstar_(p+6,p)=Bred_(p+6,p)
                    +3a^2 kappa^2 b p(p+7)(2p+9)I.     (10)

The O_op notation means that for each fixed tau its Fourier l1
operator norm is bounded by C_tau(p+1)^2 after subtracting the
displayed cubic scalar, with C_tau independent of p. All five cosine
shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
Bstar. Also Bstar_(p+3,p)=Bred_(p+3,p) has the same quadratic bound.
These are statements about those two strips, not all later gaps.

For completeness, the exact older-source identity retained inside
(8)--(10) is as follows. For q in3N, put A=A_q, B=A_(q+3). Let R,C
be respectively the degree q+3 and q+6 residuals of the SAME inherited
state with these two amplitudes zero. Set

    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)],
    f_q=lambda_q s_q,
    Scal_q=-a_q L+s_q-gamma_q g,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    Delta_q=T_(q+3)-T_q=6kappa^2 b(q+3).

Then

    T_q A=-R/K_q,
    T_(q+3)B=Hcal_q A-Scal_q R/K_q-C/K_(q+3).         (11)

For Btilde=B-Scal_q A the correlated remaining old load is

    Chat=C+beta_q R,
    beta_q=eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)],
    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K_(q+3).     (12)

Equivalently, with alpha_q=a_q/K_q and Bhat=B-alpha_q R,

    T_(q+3)Bhat=Hcal_q A-Cbar/K_(q+3),
    Cbar=C+(K_(q+3)/K_q)(s_q-gamma_q g-a_q lambda_(q+3))R.
                                                               (13)

The maps (B,R)<->(Bhat,R) in the sum norm have norm at most
1+5/(2zeta). In contrast, Scal_q on |ell| of order q can be of
order q. No bound for Btilde is substituted for reconstruction of B,
R or the full coefficients V_d. On the accepted bandwidth, for s>rho,

    sum_q rho^(q+3)||R_q||_tau
      <=[kappa^3 zeta(b+1/80)/8]
         rho^3/[e log(s/rho)] sum_q s^q||A_q||_tau.      (14)

This last estimate is conditional on the actual amplitudes; it is
not an input-to-state estimate and is not iterated at every row.

**3. The exact unaveraged second-wall equation.**
Define beta_wall=ups2 o xi2^(-1) at fixed theta,
Cwall h=h(theta,beta_wall(theta,xi)), and
Jwall h=[R((Acal+Bcal L)S h)](theta,xi,beta_wall(theta,xi)). Then

    (I-Cwall)h=Jwall h                                  (15)

is equivalent to the entire formal two-wall problem(1) by(2)--(5).
It keeps every angular derivative before evaluation. The original
wall trace Bwall h=(S h)(theta,xi2,ups2) is a bounded analytic map:
if tau'=tau-Sigma_rho>0, |a|rho^3<1/4 and

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4,

then ||Bwall h||_(s,tau')<=C_rho||h||_(3rho,tau). Its kernel in
that input Banach space is closed. This forward bound is not a
bound for the canonical parametrization of that kernel.

Let omega=e^(-2i alpha) and Fwall=beta_wall o beta_wall o beta_wall.
The full return and its first nonzero term are

    (I-Cwall^3)h=(I+Cwall+Cwall^2)Jwall h,
    beta_wall=omega xi-2i eta D omega xi^4-2i g xi^5+O(xi^7),
    Fwall=xi-6i eta D xi^4+O(xi^7).                     (16)

The return equation is only a necessary consequence of(15); the two
other characters are not deleted. Since D<0, no invertible conformal
transverse germ preserving the real first wall can simultaneously
send this second wall to its straight tangent ray. General real
analytic changes of two transverse coordinates are not excluded.

**4. Exact character Schur reduction and its all-order obstruction.**
Let Eop=I-Cwall-Jwall, C0 h=h(theta,omega xi), A0=I-C0 and F=A0-Eop.
Let Pi_c keep degrees c modulo3, Pi_perp=Pi_1+Pi_2, and let Aperp^-1
divide a nonresonant degree d by 1-omega^d. Define formally

    N=Aperp^-1 Pi_perp F Pi_perp,
    Qchar=(I-N)^(-1)Aperp^-1 Pi_perp F Pi_0,
    Uchar=(I-N)^(-1)Aperp^-1 Pi_perp, Hchar=Pi_0+Qchar.

Each inverse is the coefficientwise finite Neumann sum because F
raises degree by at least2. No analytic boundedness of these inverses
is asserted. For EVERY complete formal forcing f,

    Eop h=f iff h=Hchar a0+Uchar f,
    ScrE a0=Pi_0 f+Pi_0 F Uchar f,
    a0=Pi_0 h, ScrE=Pi_0 Eop Hchar.                    (17)

Thus all three character equations and the transformed forcing are
preserved. On positive resonant powers put D_xi=xi partial_xi,
gind_p=i eta kappa zeta p/[4(p+1)(p+2)] and

    ScrT=-gind(D_xi)^(-1)xi^(-3)ScrE
        =L+kappa^2 b(D_xi+1)(D_xi+2)-Bscr.              (18)

Here Bscr is strictly lower triangular on degrees in3N and its entries
are defined to all orders by(2)--(5),(15),(17)--(18). The entry
Bscr_(p+3h,p) shifts angular frequency by at most hr.

For EVERY fixed integer h>=1 and fixed integer ell, its same-frequency
Fourier coefficient satisfies, as p tends to infinity through3N,

    [e^(i ell theta)]Bscr_(p+3h,p)e^(i ell theta)
       =-4(-2i eta D)^(h+1)p^(h+2)
                       /[i eta kappa zeta(h+1)!]
                           +O_(h,ell)(p^(h+1)).         (19)

The full potential, full g and all character-feedback terms remain in
the remainder. No uniformity in h is asserted or needed. Thus no
constants B,A give ||Bscr_(p+3h,p)F||_tau<=B A^h(p+1)^2||F||_tau
for every h,p on the degree bandwidth |ell|<=mu(p). In fact the
fixed test frequency can be either frequency of any existing origin,
so it belongs to that origin's reachable cone at all subsequent p.
This is an operator-norm obstruction, not a lower bound on a compatible
column. Right reduction can pass these terms to older actual equations
and must pass their forcing too.

Moreover ScrT itself cannot equal any fixed finite-order differential
operator sum_(u+v<=M)a_(u,v)(theta,xi)D_xi^u partial_theta^v with
coefficients analytic in xi at zero. Its fixed-frequency degree-gap
coefficients would be polynomials in p of degree at most M, contradicting
(19) for h+2>M. This does not exclude a further transformation.

**5. The remaining canonical criterion, including all kernels.**
For q in A_n and sigma in {+1,-1}, put d_j=q+3j,
Omega_j={sigma mu(q)+tr: t integer, |t|<=j}. On Omega_j for j>=1,

    kappa^2(mu(d_j)^2-ell^2)
       >=3kappa^2 delta sqrt(b)j(d_j+1).                (20)

Define K_(j,i)=T_(d_j)^(-1)Bscr_(d_j,d_i) only on those cones, for
0<=i<j. At the origin retain e_(q,sigma), whose only coefficient is
exp(i sigma mu(q)theta)/(2i). Then at every finite cutoff the exact
plus-axis column is Hchar(I-K)^(-1)e_(q,sigma). Neither the origin
nor any later true zero mode is divided. All later independent kernels
remain the other origin inputs in the full product.

The following uniform estimate is equivalent, up to fixed positive
radius/strip losses, to a uniform analytic estimate for BOTH original
pure columns, and hence for their full PDE reconstruction:

    sum_(d=q)^N s0^d
       ||[Hchar(I-K)^(-1)e_(q,sigma)]_d||_(tau')
                 <=C R^q exp(tau mu(q))                (21)

for fixed s0,R>0,tau>=tau'>=0,C<infinity, independently of q,sigma,N.
For all finite arrays of kernel inputs the corresponding weighted l1
operator norm equals the supremum of these weighted complete column
norms. The signed sums and all intermediate Fourier indices in(21)
are taken before the norm. Assertions(1)--(20) do NOT establish(21),
its failure, or convergence/divergence of a canonical column. They
establish the exact reduction, the forward estimates, and the specified
all-order obstruction to a raw-row proof of(21).

These are local statements under the precise analytic wall and strict
slope assumptions printed above. They produce no physical scattering
field, new seed, root, incident wave, obstacle pair, open-fluid relation,
or general N/X/CB/SC uniqueness result.

## proof

 succeeded in 0ms:
---
fact_id: 3a277d1db76a1842
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [acf7acdfa8c9fb8b, 652aba28e912217b, c3b12ad171482057, 11da2d95328e9c19, d4f96bc7e23da36d]
glossary_introduces: {}
external_refs: []
---

## statement
# Full angular Goursat logarithms and a uniform analytic boundary map for supplied cone data

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, and omega=exp(-2i alpha). Let a,a2,epsilon
be real, r>=1 an integer, and theta in T=R/(2pi Z). Set

    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    g(theta)=epsilon cos(r theta),
    mu(t)=sqrt(1/4+b(t+1)(t+2)),
    L=kappa^2(partial_theta^2+1/4),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Fix an existing n in {3,6,9,...} with mu(n) a positive integer, and
delta>0 such that mu'(t)>=r/3+delta for every real t>=n. Write
A_n={q>=n:q in 3N and mu(q) is a positive integer}. An origin below
means q in A_n, sigma in {+1,-1}, m=mu(q), and
F(theta)=exp(i sigma m theta)/(2i). No infinitude of A_n is assumed.

All formal coefficients are complex trigonometric polynomials. In
independent transverse variables z,w the complete model is

    4V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
            e^(-i alpha)(t-i a2 t^4-i g t^5))=0.

The canonical column at an origin is the formal solution with leading
F(z^q-w^q), zero lower coefficients, and degree-d Fourier support
|ell-sigma m|<=r floor((d-q)/3). Its existence and uniqueness, and
the independent two kernel coordinates at every later origin in the
full solution space, are those of fact c3b12ad171482057. These kernel
coordinates are not divided. Every canonical column is treated
separately when taking logarithms.

Define the exact first-wall coordinates and full coefficients

    Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    JPhi=Phi_+'(x)Phi_-'(y), A=k^2 JPhi,
    B=JPhi[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    W(theta,x,y)=V(theta,Phi_+(x),Phi_-(y)),
    xi(theta,t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups(theta,t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)),
    a_+=xi/(e^(i alpha)t), a_-=ups/(e^(-i alpha)t).

The inverse germs have their tangent-to-identity branches. Thus a_+,
a_- have constant term 1. Let

    I0 C=(1/4) integral_0^x ds integral_0^y dt C(theta,s,t),
    R0 C=(1/4) integral_y^x ds integral_0^y dt C(theta,s,t),
    G H=sum_(j>=0)[-I0(A+B L)]^j H,
    S h=sum_(j>=0)[-R0(A+B L)]^j[h(theta,x)-h(theta,y)],
    M_a h(theta,y)=-[S h](theta,0,y).

All products involving L are ordered differential composition before
wall substitution. These sums are coefficientwise finite.

For a series C=sum C_(u,v,ell)x^u y^v exp(i ell theta) define

    ||C||_(rho,tau)=sum |C_(u,v,ell)|rho^(u+v)exp(tau|ell|)

for rho>0,tau>=0. Use the same definition with the unused exponent
omitted for axis and wall series; ||C||_tau is the Fourier coefficient
l1 norm. A formal unit logarithm always means
Log(1+C)=sum_(j>=1)(-1)^(j+1)C^j/j for C of positive transverse
degree. No analytic nonvanishing premise is needed for a formal log.

The following conclusions constitute one result about this full model.

1. Complete two-branch equations and the one-axis reduction.

For a canonical column put h_+=W(theta,x,0), h_-=-W(theta,0,y),
Y_+=G h_+, Y_-=G h_-, and

    chi_+=q^(-1)Log(Y_+/(F x^q)),
    chi_-=q^(-1)Log(Y_-/(F y^q)).

Then W=Y_+-Y_-=F[x^q exp(q chi_+)-y^q exp(q chi_-)],
chi_+(theta,0,y)=chi_-(theta,x,0)=0, and, with

    Q_q(chi)=chi_theta^2+2i sigma(m/q)chi_theta
               +chi_thetatheta/q-b(1+3/q+2/q^2),

the full finite-q equations are

    4(1+x(chi_+)_x)(chi_+)_y+(4x/q)(chi_+)_(xy)
       +kappa^2 x B Q_q(chi_+)+x A/q^2=0,
    4(1+y(chi_-)_y)(chi_-)_x+(4y/q)(chi_-)_(xy)
       +kappa^2 y B Q_q(chi_-)+y A/q^2=0.

A and B have the same ordered arguments (x,y) in both equations.
The two complete wall equations are

    chi_+(theta,t,t)=chi_-(theta,t,t),
    Log a_+-Log a_-+chi_+(theta,xi,ups)-chi_-(theta,xi,ups)=0.

Together with the origin cone and leading normalization these equations
are equivalent to the canonical column. In particular both nonresonant
degree characters remain. In either branch

    [xy]chi_+=[xy]chi_-
      =[kappa^2 b(q+1)(q+2)-k^2]/[4q(q+1)].

Here the canonical pure coefficients at q+1,q+2 are zero; arbitrary
supplied axis data in assertion 4 need not have this vanishing.
In general
A(x,y)-A(y,x)=8i a k^2(x^3-y^3) and
B(x,y)-B(y,x)=8i a(x^3-y^3)+O(total degree 4).
For a=0, and only as the stated symmetric-case reduction, M_a=I and
chi_-(theta,x,y)=chi_+(theta,y,x) when the two axes are related by
the first wall. Epsilon need not vanish for this reduction.

For any H(theta,x,y), differentiation of its second-wall restriction
obeys the full rules

    (H|wall)_theta=H_theta+xi_theta H_x+ups_theta H_y,
    (H|wall)_thetatheta=H_thetatheta+2xi_theta H_thetax
       +2ups_theta H_thetay+xi_theta^2 H_xx
       +2xi_theta ups_theta H_xy+ups_theta^2 H_yy
       +xi_thetatheta H_x+ups_thetatheta H_y,

with all derivatives on the right evaluated at (theta,xi,ups).
For Z2=e^(i alpha)(t+i a2t^4+i g t^5),
xi_theta=Psi_+'(Z2)i e^(i alpha)g't^5 and
xi_thetatheta=Psi_+''(Z2)(i e^(i alpha)g't^5)^2
                  +Psi_+'(Z2)i e^(i alpha)g''t^5.
For ups the respective expressions use
W2=e^(-i alpha)(t-i a2t^4-i g t^5), Psi_-, and -i e^(-i alpha).
On the first wall the wall coordinates are theta independent.

For any positive-degree axis log f define h=F x^q exp(q f),
h_-=M_a h, and construct the two branches just specified. The expression

    B_(q,sigma)(f)=Log a_+-Log a_-
         +chi_+[f](theta,xi,ups)-chi_-[f](theta,xi,ups)

is a closed formal equation B_(q,sigma)(f)=0 for the single complete
canonical axis f. It does not assert an analytic inverse for this map.

2. Exact coordinate, derivative, and source identities.

Define the fixed joint change from fact 11da2d95328e9c19 by

    C0=kappa^3(b-1)/8-20eta zeta a,
    u=-C0/6-2epsilon(6b-r^2)cos(r theta)/[kappa eta zeta(9b-r^2)],
    v=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4), T h=h composed with phi.

The denominator is positive by the slope hypothesis. The exact log of
T(F z^q exp(q f)), after removing F z^q and dividing by q, is

    f_phi=Log(1+u z^3)+i sigma(m/q)v z^3
                      +f(theta+v z^3,z+u z^4).

Uniform bounds for f and f_phi on positive radii and strips imply one
another after fixed positive losses, uniformly in q,sigma; zero-strip
cone data first acquire a positive strip by a fixed radial loss.
The coefficient [z^3]f_phi is O(1/q) on every fixed angular strip for
canonical inputs. This is a first-coefficient statement only.

At a formal canonical solution f, for every positive-degree variation
varphi,

    D B_(q,sigma)[f](varphi)
       =[S(h varphi)](theta,xi,ups)/Y_-(theta,xi,ups).

The quotient is well-defined formally after extracting its common
leading factor F e^(-i q alpha)t^q. Away from a zero, the derivative
is the difference of the two separate branch ratios instead.
For an excess degree s>=1, the unshifted coefficient diagonal on a
variation varphi_s(theta)z^s is 2i sin(s alpha)varphi_s. For s=3j>0,
after eliminating both intervening nonresonant equations with all
lower coefficient equations retained, its delayed diagonal at degree
s+3 is, with p=q+s,

    -i e^(i s alpha) kappa zeta p/[4(p+1)(p+2)]
       *kappa^2[partial_theta^2+2i sigma m partial_theta
                          +b s(2q+s+3)].

On offsets |ell|<=rj the inverse of this diagonal has Fourier l1 norm
at most 20/[9kappa^3 zeta delta sqrt(b)j]. This includes s=3. The
diagonal controls no unspecified lower-degree load by itself.

For clarity the source operators in this assertion are defined as
follows. Put beta_wall=ups(theta,xi(theta,.)^(-1)(z)),
Cwall h=h(theta,beta_wall),
Jwall h=[R0(A+B L)S h](theta,z,beta_wall), E=I-Cwall-Jwall.
Let P keep degrees divisible by 3, Q=I-P keep both other characters,
and work on axes vanishing below n. Set

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(z partial_z)^(-1)z^(-3), Dcal=diag(T_p),
    E'=TET^(-1), U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),
    Dcal-Braw'=N Sigma'.

T_P is T restricted to P; (QEQ)^(-1) is its formal triangular inverse.
N acts only on the three-degree shifted resonant range. The exact
unit lower right-division factorization
Dcal-Braw'=(I-Z')(Dcal-R') is the one of fact d4f96bc7e23da36d:
each angular differential entry is divided on the right by T_p in
decreasing earlier p, passing its quotient through the entire earlier
equation; R' has order at most one in theta in each entry.
Thus for arbitrary complete forcing w' vanishing below n, E'h'=w'
is equivalent to all bottom conditions [Gamma'w']_d=0 for d<n+3 and

    (Dcal-R')a'=(I-Z')^(-1)N Pi_shift Gamma'w',
    h'=H'a'+U'w', a'=Ph'.

Pi_shift keeps resonant degrees at least n+3. A final normalized row
of degree M_cut needs the actual residual through M_cut+3. Before the
joint change w'=T w. Before reparametrizing the wall, w(theta,z) is
the actual second-wall forcing expressed using z=xi(theta,t). In
particular when factorization is available its full equation is
F[xi^q exp(q chi_+)-ups^q exp(q chi_-)]=w(theta,xi); it is zero only
for homogeneous canonical columns. No logarithm of an arbitrary
nonunit forcing or an arbitrary superposition of origins is asserted.

3. Two method tests, at precisely their stated scope.

Let c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1), and for
s in {r,-r} put

    Delta_(q,s)=kappa^2[6b(q+3)-2sigma m s-s^2]>0,
    N_(q,s)=c_q kappa^2(-s^2-2sigma m s)
                  -gamma_q[k^2-kappa^2b(q+1)(q+2)].

The exp(i s theta) coefficient of the complete unprimed [z^3]f is
epsilon N_(q,s)/(2q Delta_(q,s)). Since
N_(q,r)-N_(q,-r)=-4c_q kappa^2 sigma m r is nonzero, epsilon!=0
makes this coefficient function nonconstant for every existing q and
both signs. Scalar angular separation after removing F therefore fails.

On the axis cone |ell|<=r floor(s/3), the operator
q^(-1)partial_theta^2 is unbounded in the same fixed ||.||_(rho,tau)
norm, even for a fixed existing q: the unit-norm monomials
rho^(-3j)e^(-tau rj)z^(3j)e^(i rj theta) have output norm r^2 j^2/q.
For 0<loss<tau, its norm from strip tau to tau-loss is at most
4/(e^2 q loss^2). For 0<rho'<rho and tau>=0 its cone norm with
that radial loss is at most 4r^2/[9e^2 q log(rho/rho')^2]. These are
operator tests; no divergence of a canonical column follows from them.

4. Uniform analytic Goursat logs and the full paired boundary map for
supplied data.

Let c=r/3. For R>0 and tau>=0 let X_(R,tau) be the closed complex
Banach space of axis series f=sum_(u>=1,ell) f_(u,ell)z^u exp(iell theta)
with |ell|<=c u on the support and finite norm ||f||_(R,tau).
In particular every f has zero transverse constant term. For every
M>=0 there are rho>0 and C<infinity, depending only on the fixed
model data n,delta,k,kappa,a,a2,epsilon,r, R,tau,M, such that for any
origin and any f_+ in this space of norm at most M the formal branch
G(F x^q exp(q f_+)) has normalized log chi_+ with

    supp chi_(+,u,v) subset {|ell|<=c u},
    ||chi_+||_(rho,tau)<=C.

For independently supplied f_- of norm at most M the branch
G(F y^q exp(q f_-)) has |ell|<=c v and the same bound. These are
common positive radii, uniform in the actual origins, signs, data and
all Taylor cutoffs. The actual analytic branches are zero-free after
division by F x^q or F y^q, and equal exp(q chi_+) or exp(q chi_-).

Here is an explicit q-independent majorant furnishing the constants.
For nonnegative variables x,y set

    J#=(1+4|a|x^3)(1+4|a|y^3), A#=k^2 J#,
    B#=J#[1-(kappa/2)(x+y+|a|(x^4+y^4))]^(-2),
    beta=sqrt(b), c_b=3beta/2+1/2, M_m=beta+c_b/n,
    b_*=b(1+3/n+2/n^2),
    Fmaj(x,y,p)=x[A#/n^2+kappa^2 B#
                  (b_*+(2c M_m+c^2)p+c^2p^2)]/[4(1-p)].

The unique formal solution with nonnegative coefficients of

    H_y=Fmaj(x,y,xH_x), H(x,0)=M x/(R-x)

is analytic on a positive polydisc depending only on these fixed
quantities. It coefficientwise majorizes the Fourier l1 coefficients
of chi_+; H(y,x) does so for chi_-. One may choose any sufficiently
small rho in this polydisc and C=H(rho,rho). The mixed derivative
in the exact equation is essential: with D_x=x partial_x and
L_q=1+D_x/q, on the directional cone the coefficientwise estimate is

    [L_q^(-1)(x B chi_thetatheta/q)]#
                         <=c^2 x B# D_x H.

The inverse acts on the entire product: its coefficient from an input
x^u0 with angular index ell and output exponent u>=u0+1 is
ell^2/(q+u)<=c^2 u0. The minus-branch assertion exchanges the
distinguished exponent only, not the ordered coefficients A,B.

For a supplied pair of sum norm at most M, form both independent
branches and define

    C1(f_+,f_-)=chi_+(theta,t,t)-chi_-(theta,t,t),
    C2(f_+,f_-)=Log a_+-Log a_-
                    +chi_+(theta,xi,ups)-chi_-(theta,xi,ups).

There are a common wall radius s0>0, a finite bound C_out, and a
finite Lipschitz constant L_out depending only on the displayed fixed
data and R,tau,M, for which this pair-valued map is complex Banach
analytic on an open neighborhood of that closed input ball and

    ||C1||_(s0,tau)+||C2||_(s0,tau)<=C_out,
    ||C(f)-C(g)||_(s0,tau;sum)<=L_out||f-g||_(R,tau;sum)

for all supplied pairs f,g in the ball, uniformly in q,sigma and
the coefficient cutoffs. One obtains such constants by applying the
majorant with M+2, taking strict positive output radius margins,
and choosing s0 so that the coefficient norms of xi,ups are strictly
smaller than the resulting rho and ||a_+-1||,||a_--1||<1/2.
No infinite sequence of losses is used. The finite transverse cutoffs
are continuous polynomials in finitely many input coefficients, their
tails converge uniformly on the enlarged ball on this same smaller
output domain, and their Cauchy integrals give the convergent Banach
Taylor expansion and the uniform derivative estimate.

When tau=0, for any fixed t0>0 the directional support gives positive
angular strip t0 after the further fixed distinguished radial loss
rho -> rho exp(-c t0). For the paired wall map shrink both transverse
radii this way before selecting s0, and use ||g||_(t0)=|epsilon|e^(r t0)
in the wall bound. Thus the analytic interpretation never uses a
negative strip. For a=0 the same supplied f on both axes gives the
closed one-axis map B_(q,sigma) with these analytic estimates. For
general a, the analytic assertion here concerns the supplied pair;
it does not infer a bound for Log(M_a h/(F y^q))/q from a field bound.

5. Conditional relation to the canonical target.

If the particular canonical plus-axis logs satisfy
||f||_(R,tau)<=M at common R>0,tau>=0 uniformly in q,sigma, then
||h||_(R,tau)<=R^q exp(qM+tau m)/2. The cone buys a positive strip
when necessary. The fixed-loss S, coordinate inverses, joint change
and physical multiplier (1-kappa X)^(-1/2), where X=(z+w)/2 in the
original coordinates, then give uniform bounds for both complete pure
columns and their full PDE reconstruction. Equivalently they give
the sufficient complete signed-column estimate of fact 652aba28e912217b
with all signs and later independent origins retained; finite input
arrays are handled by linearity after the complete signed columns are
summed. The log bound is sufficient, not claimed necessary.

Assertion 4 does not put the canonical formal zero of (C1,C2) into
any common analytic input ball and supplies no analytic inverse for
its delayed boundary equation. The full lower-degree nonlinear load
remains to be bounded. These statements are local to the exact model,
and assert no general N/X/CB/SC uniqueness theorem, scattering field,
new origin, or physical counterexample.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/11da2d95328e9c19.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 11da2d95328e9c19
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [652aba28e912217b, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Joint analytic normalization and an invariant obstruction in the full Schur rows

Author max2, controlled round18. WHOLE AUTHOR CANDIDATE, UNVERIFIED.
This statement and CANDIDATE_PROOF.md form one proposed intermediate
result. They have not been submitted. Their only proposed predecessors
are accepted facts 652aba28e912217b and c3b12ad171482057; there are no
external theorem dependencies. This is not the project's target theorem.

## Definitions and hypotheses

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, and omega=exp(-2i alpha). Let a,a2,epsilon
be real and r>=1 an integer. Define

    D=a2-eta a<0, b=-8D/(kappa^3 zeta), beta=sqrt(b),
    g(theta)=epsilon cos(r theta), theta in R/(2pi Z),
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Assume that an integer n>=3 divisible by3 satisfies mu(n) in the
positive integers, and that mu'(x)>=r/3+delta for all real x>=n,
where delta>0. Set

    A_n={q>=n: q is divisible by3 and mu(q) is an integer}.

This set is not assumed infinite. An origin is (q,sigma), where
q belongs to A_n and sigma is either 1 or -1. In the physical
reconstruction X,Y denote the original real transverse coordinates.
The variable z below denotes the straightened plus-axis coordinate;
x,y are the two independent straightened complex transverse coordinates.

Define analytic local maps Phi_+(x)=x+i a x^4 and
Phi_-(y)=y-i a y^4, with their inverse germs Psi_+,Psi_-. Put

    xi2(theta,t)=Psi_+(exp(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups2(theta,t)=Psi_-(exp(-i alpha)(t-i a2 t^4-i g(theta)t^5)),
    beta_wall(theta,z)=ups2(theta,xi2(theta,.)^(-1)(z)),
    Acal(x,y)=k^2 Phi_+'(x)Phi_-'(y),
    Bcal(x,y)=Phi_+'(x)Phi_-'(y)
                  [1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R F=(1/4) integral_y^x ds integral_0^y dt F(theta,s,t).

All inverses have nonzero linear coefficient. On formal positive-degree
axis series define the complete first-wall solution and wall operator

    S h=sum_(j>=0)[-R(Acal+Bcal L)]^j[h(theta,x)-h(theta,y)],
    Cwall h=h(theta,beta_wall(theta,z)),
    Jwall h=[R(Acal+Bcal L)S h](theta,z,beta_wall(theta,z)),
    E=I-Cwall-Jwall.

Angular derivatives inside Jwall act before the wall evaluation. These
are the full operators, with no truncated potential or wall series.

Let Pi_c retain transverse degrees congruent to c modulo3, for
c=0,1,2, and set P=Pi_0, Q=Pi_1+Pi_2. The inverse of QEQ below is
the coefficientwise finite triangular inverse on Q, whose diagonal
at degree p is 1-omega^p. Define

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    D_z=z partial_z,
    N=-gind(D_z)^(-1)z^(-3), N^(-1)=-z^3 gind(D_z),
    Tcal=N Sigma=diag(T_p)-Bscr.

N acts on the three-degree-shifted positive resonant range. The rows
Bscr_(d,p), d>p, are consequently defined without angular kernel
division. A normalized cutoff Ncut always requires Sigma through
degree Ncut+3.

For an origin (q,sigma), let h^(q,sigma) be the canonical formal
solution of E h=0, with coefficient exp(i sigma mu(q)theta)/(2i) at
degree q, zero lower coefficients and zero later independent kernel
parameters. Existence and uniqueness with frequency cone

    |ell-sigma mu(q)|<=r floor((d-q)/3)

at degree d are supplied by the proposed predecessors. The two kernel
coordinates at each later admissible degree are both retained.

For t>=0 use the Fourier coefficient norm
||F||_t=sum_ell |F_hat(ell)|exp(t|ell|), and for an axis series define
||h||_(R,t)=sum_(p,ell)|h_(p,ell)|R^p exp(t|ell|).
A centered angular norm replaces |ell| by |ell-c| for a specified
real center c.

## Proposed conclusion

The following assertions hold as one normalization-and-obstruction
proposition for this complete model.

**1. One common analytic change removes the leading first-gap response
for both signs.** Define the real trigonometric polynomials

    C0=kappa^3(b-1)/8-20eta zeta a,
    B_R=C0/6+2epsilon(6b-r^2)cos(r theta)
                              /[kappa eta zeta(9b-r^2)],
    B_I=-2epsilon beta r sin(r theta)
                              /[kappa eta zeta(9b-r^2)],
    u=-B_R, v=-B_I/beta,
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4),
    Tphi h=h composed with phi.

Here 9b-r^2>0 follows from the slope assumption. For every t>0 and
0<s<=min(t,1), set

    K=1+||u||_t+||v||_t+||u'||_t+||v'||_t.

If rho^3 K<=s/64, then phi has a genuine periodic analytic inverse
germ, and both substitution maps satisfy

    ||Tphi h||_(rho,t-s)<=||h||_(5rho/4,t),
    ||Tphi^(-1)h||_(rho,t-s)<=||h||_(5rho/4,t).

These fixed-loss estimates are uniform in the origin and Taylor cutoff.
The maps commute with every Pi_c, preserve all the displayed origin
cones, and preserve the values of both independent kernel coordinates
at every admissible degree. For banded data |ell|<=mu(d), zero-strip
input is covered by the additional bound

    ||h||_(R exp(-beta t),t)
          <=exp((3beta/2+1/2)t)||h||_(R,0).

For every existing origin, write h'=Tphi h^(q,sigma). Then
h'_q=exp(i sigma mu(q)theta)/(2i), h'_(q+1)=h'_(q+2)=0 and

    ||h'_(q+3)/h'_q||_t<=C_t

with C_t independent of q and sigma. Put F=exp(i sigma mu(q)theta).
The proof gives the exact
three-mode response before this cancellation, including g'', the full
background, and strictly positive denominators. It also checks exactly
the -a q F/2,+a q F/2 conversion from the original harmonic amplitude
to the straightened plus axis; no amplitude-coordinate identity is
assumed off its proved range.

**2. This is a conjugacy of the full forced equation.** With T=Tphi,
for arbitrary full formal axis series h and f put h'=Th,
E'=TET^(-1), f'=Tf and a'=P h'. Its exact Schur objects are

    U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),

where T_P denotes T restricted to P. Thus E h=f is equivalent to

    h'=H'a'+U'f', Sigma'a'=Gamma'f'.

If Tcal'=N Sigma'=diag(T_p)-Bscr', then

    Tcal'=(N T_P N^(-1)) Tcal T_P^(-1).

The residual factor is N T_P N^(-1), not T_P. These identities keep
the full integral operator, both nonresonant characters and every source.
The field is recovered as W=S T^(-1)h', followed by the accepted
inverse transverse coordinates and physical factor (1-kappa X)^(-1/2).

**3. The raw all-gap obstruction is invariant under analytic coordinate
corrections.** More generally let chi be any fixed invertible periodic
jointly analytic germ of the form

    chi(theta,z)=(theta+sum_(j>=1)v_j(theta)z^(3j),
                  z[1+sum_(j>=1)u_j(theta)z^(3j)]).

No coefficient depends on the input degree. Form Echi=Tchi E Tchi^(-1),
where Tchi is substitution by chi, and form its complete Schur operator
and its normalization by the SAME N; write the result
diag(T_p)-Bscr_chi. Put A=-2i eta D, which is nonzero. For every fixed
integer ell and fixed integer h>=1,

    [exp(iell theta)] Bscr_chi_(p+3h,p)exp(iell theta)
      =-4 A^(h+1)p^(h+2)/[i eta kappa zeta(h+1)!]
                                   +O_(h,ell,chi)(p^(h+1))

as p tends to infinity through positive multiples of3. The notation
[exp(iell theta)] means the indicated Fourier coefficient. No constant
uniform in h is asserted.

In particular there are no fixed B0,A0>0 with

    ||Bscr_chi_(p+3h,p)F||_t
                      <=B0 A0^h(p+1)^2||F||_t

for every p,h and every trigonometric F with |ell|<=mu(p), on any fixed
common analytic strip of the coefficients. The same fixed-frequency
test lies in the input cone of any one existing origin as p=q+3i
increases. This is not an assertion that these test vectors are
independently attainable compatible states. The natural normalized
operator cannot itself be a fixed finite-order differential operator
with analytic coefficients. Arbitrary chi need not preserve the
Fourier cones; that preservation is asserted above for the actual phi.

**4. The first fully right-reduced transformed row nevertheless has
linear cone growth.** For the actual phi, let Rem_p mean right remainder
under division by T_p in the finite angular differential algebra. Put

    c_p=2p(p+4)/[kappa eta zeta(p+3)], gamma_p=4c_p/(p+1),
    s_p=3a p(5p^2+30p+37)/[eta zeta(p+3)(p+1)(p+2)]
       -kappa p{3k^2+kappa^2[(b-1)p^2+(18b-6)p+29b+7]}
                                   /[8(p+3)(p+1)(p+2)],
    f_p=lambda_p s_p,
    Hcal_p=f_p+c_p[L,g]-gamma_p(k^2+lambda_p)g,
    X_p=p u+v partial_theta, Delta_p=6kappa^2 b(p+3).

The exact first raw row and its right remainder are

    Bscr'_(p+3,p)=Bscr_(p+3,p)+T_(p+3)X_p
                         -(gind_p/gind_(p+3))X_(p+3)T_p,
    Rem_p Bscr_(p+3,p)=Hcal_p,
    R1_p=Rem_p Bscr'_(p+3,p)
        =Hcal_p+Rem_p([L,X_p]+Delta_p X_p)
        =a_p(theta)+b_p(theta)partial_theta,

where

    a_p=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g
        +kappa^2[p u''-2mu(p)^2 v'+6b p(p+3)u],
    b_p=2c_p kappa^2 g'
        +kappa^2[2p u'+v''+6b(p+3)v].

For each fixed strip t, ||a_p||_t<=C_a(t)(p+1) and
||b_p||_t<=C_b(t), uniformly for positive p divisible by3. Therefore

    ||R1_p F||_(t,center)<=C1(t)(p+1)||F||_(t,center)

on |ell|<=mu(p), with the same constant for every angular center.
The cancellations occur as coefficient identities before choosing F.

At every finite cutoff, descending right division, passing each quotient
through the ENTIRE earlier row including its forcing, gives

    Tcal'=(I-Z')[diag(T_p)-Bred'],
    Bred'_(p+3,p)=R1_p,

for a strictly lower quotient matrix Z'. No analytic bounds for Z'
or higher rows are included. On an origin cone p=q+3i, the first
neighbor operator has norm at most c1/(i+1), where
c1=C1/(3kappa^2 delta beta). Its isolated positive path majorant is
exp(c1 rho^3), uniformly in q.

**5. The complete signed-column bound is not proved or disproved.**
For d_j=q+3j define K'_(j,i)=T_(d_j)^(-1)Bscr'_(d_j,d_i) on the
accepted cone for j>i, with no inverse at the origin. Then

    H'(I-K')^(-1)e_(q,sigma)
      =Tphi H(I-K)^(-1)e_(q,sigma),
    e_(q,sigma)=z^q exp(i sigma mu(q)theta)/(2i),

where K is defined from the old Bscr in the same way. A uniform estimate

    sum_(d=q)^Ncut s0^d
       ||[H'(I-K')^(-1)e_(q,sigma)]_d||_(tau')
          <=C R^q exp(tau mu(q))

with fixed positive s0,R, tau>=tau'>=0 and C, for every existing origin,
both signs and every finite cutoff, is equivalent up to fixed losses
to accepted criterion(21). It includes the complete nonresonant trace
and sums signed paths before taking norms. No such estimate follows
from assertions1--4 alone. Once it is available, the accepted first-wall
and inverse-coordinate estimates already reconstruct the entire local
field. No convergence failure, physical counterpair, general geometry
statement, or general N/X/CB/SC uniqueness conclusion is asserted.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/d4f96bc7e23da36d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: d4f96bc7e23da36d
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [652aba28e912217b, c3b12ad171482057, 11da2d95328e9c19]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete right reduction, its cubic method obstruction, and exact scalar branch organization

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)=sqrt(3)/2, omega=exp(-2i alpha). Let a,a2,epsilon
be real numbers, r>=1 an integer, theta in R/(2pi Z), and put

    D=a2-eta a<0, b=-8D/(kappa^3 zeta)>0,
    g(theta)=epsilon cos(r theta),
    L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Assume an EXISTING positive integer n divisible by3 has mu(n) a positive
integer, and mu'(x)>=r/3+delta for every real x>=n, for some delta>0.
Let A_n={q>=n:q is divisible by3 and mu(q) is a positive integer}.
An origin is (q,sigma) with q in A_n and sigma in {+1,-1}.
No infinitude of A_n is assumed.

Here is the complete formal model and the operators used in the conclusion.
For independent complex transverse variables z,w, consider

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g(theta)t^5),
             e^(-i alpha)(t-i a2 t^4-i g(theta)t^5))=0.

Every solution in the statement vanishes in total transverse degree below n.
Define Phi_+(x)=x+i a x^4 and Phi_-(y)=y-i a y^4, with inverse germs
Psi_+,Psi_-. Write

    Acal=k^2 Phi_+'(x)Phi_-'(y),
    Bcal=Phi_+'(x)Phi_-'(y)[1-kappa(Phi_+(x)+Phi_-(y))/2]^(-2),
    R0 F=(1/4) integral_y^x ds integral_0^y dt F(theta,s,t),
    S h=sum_(j>=0)[-R0(Acal+Bcal L)]^j[h(theta,x)-h(theta,y)],
    xi2(theta,t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g(theta)t^5)),
    ups2(theta,t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g(theta)t^5)),
    beta_wall(theta,z)=ups2(theta,xi2(theta,.)^(-1)(z)),
    Cwall h=h(theta,beta_wall(theta,z)),
    Jwall h=[R0(Acal+Bcal L)S h](theta,z,beta_wall(theta,z)),
    E=I-Cwall-Jwall.

All angular derivatives act BEFORE wall evaluation; the entire potential
and wall series are used. Every formal inverse and sum below is
coefficientwise finite. P keeps axis degrees divisible by3, Q=I-P keeps
BOTH other degree characters, and

    U=(QEQ)^(-1)Q, H=P-UEP, Gamma=P-PEU, Sigma=PEH,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    N=-gind(z partial_z)^(-1)z^(-3),
    N^(-1)=-z^3 gind(z partial_z).

The inverse of QEQ is the triangular inverse with nonzero diagonal
1-omega^p on Q. N is only defined on the resonant range shifted upward
by three degrees. Define the accepted common joint change (fact
11da2d95328e9c19)

    C0=kappa^3(b-1)/8-20eta zeta a,
    u(theta)=-C0/6-2epsilon(6b-r^2)cos(r theta)
                              /[kappa eta zeta(9b-r^2)],
    v(theta)=2epsilon r sin(r theta)/[kappa eta zeta(9b-r^2)],
    phi(theta,z)=(theta+v(theta)z^3,z+u(theta)z^4),
    T h=h composed with phi, T_P=T restricted to P,
    E'=TET^(-1), U'=TUT^(-1), H'=THT_P^(-1),
    Gamma'=T_P Gamma T^(-1), Sigma'=T_P Sigma T_P^(-1),
    Dcal=diag(T_p), Dcal-Braw'=N Sigma'.

The slope assumption gives 9b-r^2>0. The last equation defines the strictly
lower differential matrix Braw'. These maps and the canonical columns
are the full maps of accepted facts652aba28e912217b,c3b12ad171482057,
11da2d95328e9c19. The canonical plus-axis column h^(q,sigma) of E has
leading z^q exp(i sigma mu(q)theta)/(2i), and all later independent kernel
coordinates zero. Its primed version is h'^(q,sigma)=T h^(q,sigma).
All canonical columns have degree-d frequency support
|ell-sigma mu(q)|<=r floor((d-q)/3). In the complete solution space BOTH
kernel coordinates at every later admissible degree remain independent
inputs.

For a Fourier series F, define ||F||_tau=sum_ell |Fhat(ell)|exp(tau|ell|),
tau>=0. For an axis series h=sum h_d z^d put
||h||_(rho,tau)=sum rho^d||h_d||_tau. For a scalar series in two transverse
variables use the sum of absolute coefficients times rho^(total degree).

Then the following is one proposition about the exact reduced system.

1. **All-gap differential right reduction with the full forcing.**
For W=sum_(m=0)^M w_m(theta)partial_theta^m define

    Rem_p W=sum_j(-mu(p)^2)^j w_(2j)
              +[sum_j(-mu(p)^2)^j w_(2j+1)]partial_theta,
    Quo_p W=kappa^(-2)sum_(m>=2)w_m
              sum_(j=0)^(floor(m/2)-1)
                    (-mu(p)^2)^j partial_theta^(m-2-2j).

At each finite cutoff and in decreasing p<d, all indices divisible by3,
define, with products meaning ordered differential composition,

    W_(d,p)=Braw'_(d,p)+sum_(p<s<d)Z'_(d,s)R'_(s,p),
    Z'_(d,p)=Quo_p W_(d,p), R'_(d,p)=Rem_p W_(d,p).

Then Dcal-Braw'=(I-Z')(Dcal-R'). R' is the unique strictly lower
matrix with angular order at most1 in every entry that occurs with a
unit lower differential left factor and diagonal Dcal. Thus it is
unchanged if the complete residual and its forcing are multiplied on
the left by any unit lower differential matrix. A state change still
has to be conjugated and right-reduced. Every derivative of every
lower coefficient in the displayed ordered products is retained.

For arbitrary complete forcing f' vanishing below n, the equation
E'h'=f' is exactly equivalent to the following conditions. Every
coefficient of Gamma'f' below n+3 vanishes; and, with Pi_shift keeping
resonant degrees at least n+3 and F'=N Pi_shift Gamma'f',

    (Dcal-R')a'=(I-Z')^(-1)F',
    h'=H'a'+U'f', a'=Ph'.

Forcing below n, if initially supplied, must vanish separately.
A normalized final row of degree M requires the unnormalized residual
through M+3. No last compatibility condition or source is dropped.

For an origin let d_j=q+3j, e_(q,sigma) have sole degree-q coefficient
exp(i sigma mu(q)theta)/(2i), and let
K_red'_(j,i)=T_(d_j)^(-1)R'_(d_j,d_i), j>i, only on its cone.
Define K_raw' with Braw' in place of R'. Then

    h'^(q,sigma)=H'(I-K_red')^(-1)e_(q,sigma)
               =H'(I-K_raw')^(-1)e_(q,sigma).

The inverse is never taken at an origin or on a later actual kernel.

2. **A cubic obstruction in the ACTUAL right-reduced rows.**
In the subfamily a=0, alpha=2pi/3, retain arbitrary fixed k,kappa>0,
b,r,n,delta satisfying the preceding existing-origin and slope hypotheses,
and set a2=-kappa^3 zeta b/8. At epsilon=0 the entries are scalar and

    R'_(p+9,p)=-9 kappa^11 b^3(b-1)p^3/64+O_(k,kappa,b)(p^2),
    R'_(p+3,p)=kappa^5 p b[12pb+20b+16+3(k/kappa)^2]/[8(p+3)]>0

as p tends to infinity through positive multiples of3.
An existing origin implies b!=1. The fixed-frequency cubic coefficient
therefore contradicts any all-gap estimate

    ||R'_(p+3h,p)F||_tau <= C A^h(p+1)^2 ||F||_tau

with fixed C,A for every h>=1 and every input F in the corresponding
origin cone. One may hold F=exp(i sigma mu(q)theta) fixed at ANY existing
origin and let p=q+3i increase. No new periodic origin is asserted.

More generally, at every fixed set of these parameters the same-frequency
gap9 coefficient is a rational function of p of the form
A0(p)+epsilon^2 A2(p), independent of the input frequency. Its Laurent
coefficient of p^3 is
-9 kappa^11 b^3(b-1)/64+epsilon^2 c(k,kappa,b,r)
for some finite real c. Thus for all but at most TWO real epsilon the
quadratic bound fails. Higher powers of p are permitted in this generic
statement. No classification or success assertion is made for the
exceptional epsilon values.

For each such nonexceptional epsilon, including epsilon=0, and each
existing origin of either sign, the absolute sum of reduced path weights
diverges at every positive transverse radius. More precisely, there is a
finite nonzero bridge of gap3, zero-frequency-shift edges from q to some
p0=q+3i0, followed by repeated zero-shift gap9 edges, whose absolute weight
after j gap9 steps is at least c0 c1^j j!, with c0,c1>0 depending on
the fixed data and origin. A path is the product of the corresponding
Fourier coefficients of T_d^(-1)R'_(d,p). All other paths remain in the
system. This is NOT divergence of a signed canonical column: it takes
absolute values before summing paths with the same endpoint.

3. **The finite complete-column cancellation and the exact scalar log.**
In the same subfamily with epsilon=0 put Z=kappa z,W=kappa w,
K=(k/kappa)^2, G(Z,W)=(1-(Z+W)/2)^(-2), and
u0=-(b-1)/48. Normalize the leading coefficient of one scalar plus-axis
column to Z^p. For symbolic p with the angular eigenvalue substituted
as -b(p+1)(p+2), let the complete primed scalar axis after
Z->Z+u0 Z^4 be Z^p(1+sum_(s>=1)c_s(p)Z^s).
This is an algebraic coefficient calculation; at an existing origin
p=q it is the actual normalized canonical column. Both nonresonant
characters are included. For arbitrary fixed K>0 its coefficients obey

    c1=c2=0, c3=b/4+O(1/p), c4=(b/8)p+O(1),
    c5=-b(b-1)p/16+O(1),
    c6=-(108b^3+11b^2-382b+5)p/9216+O(1),
    c7=b(15b^2-43b+7)p/384+O(1),
    c8=b^2 p^2/128+O(p), c9=-b^2(b-1)p^2/128+O(p).

Consequently the formal scalar logarithm has
[Z^8]Log(1+sum c_s Z^s)=c8-c3c5-c4^2/2=O(p) and
[Z^9]Log(1+sum c_s Z^s)=c9-c3c6-c4c5+c3^3/3=O(p).
The degree4 and5 terms belong to the two different nonresonant
characters; their product is part of this complete calculation.

For each EXISTING q and either sign, rescale the entire original column
by kappa^q, use Z=kappa z,W=kappa w, and remove the factor
exp(i sigma mu(q)theta)/(2i). Call the resulting dimensionless UNPRIMED
plus axis h_q(Z)=Z^q+... . Let lambda_hat_q=-b(q+1)(q+2) and define

    I0 B=(1/4) integral_0^Z ds integral_0^W dt B(s,t),
    Y_q=sum_(j>=0)[-I0(K+lambda_hat_q G)]^j h_q(Z),
    chi_q=q^(-1)Log(Y_q/Z^q).

The logarithm is the formal series Log(1+B)=sum_(j>=1)(-1)^(j+1)B^j/j
for a positive-degree B. The quotient is a formal unit and chi_q(0,W)=0.
The ENTIRE dimensionless canonical field is exactly

    exp(i sigma mu(q)theta)/(2i)
       [Z^q exp(q chi_q(Z,W))-W^q exp(q chi_q(W,Z))].

With t now the dimensionless wall parameter, set
a20=-zeta b/8,
Z(t)=e^(2pi i/3)t(1+i a20 t^3),
W(t)=e^(-2pi i/3)t(1-i a20 t^3).
The exact finite-q PDE and full second-wall identity are

    4(1+Z chi_Z)chi_W-bZG
      +(4Z/q)chi_ZW-(3b/q)ZG+(Z/q^2)(K-2bG)=0,
    Log[(1+i a20 t^3)/(1-i a20 t^3)]
       +chi_q(Z(t),W(t))-chi_q(W(t),Z(t))=0.

No finite-q term is omitted. In particular
[ZW]chi_q=[b(q+1)(q+2)-K]/[4q(q+1)].
This log organization is formal and asserts no common analytic
zero-free branch, q-independent phase, or convergence.

4. **The exact analytic target remains conditional.**
If fixed R>0,M<infinity bound the COMPLETE scalar axis logs
||chi_q(Z,0)||_R<=M uniformly over all existing q, then
||h_q||_R<=R^q exp(qM). This alone, using the accepted first-wall and
inverse-coordinate estimates, implies the complete canonical bound

    sum_(d=q)^Mcut s0^d
       ||[H'(I-K_red')^(-1)e_(q,sigma)]_d||_(tau')
         <= C R0^q exp(tau mu(q))

for suitable fixed s0,R0>0, tau>=tau'>=0, C<infinity, uniformly in q,
both signs and every finite cutoff Mcut, in this scalar subfamily.
A separate bulk-log bound is unnecessary. The uniform axis-log premise
is sufficient, not asserted necessary and NOT proved here. In the full
cosine model the same displayed complete signed-column norm is still
the unresolved target; all paths must be summed BEFORE its norms.
The full forcing uses assertion1, not a homogeneous source deletion.

This proposition is confined to the stated exact circular model. It
constructs no scattering field, obstacle pair, new origin, frequency,
radius, donor or physical incident wave. It proves neither convergence
nor divergence of an individual canonical column and no general
N/X/CB/SC uniqueness theorem.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/c3b12ad171482057.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c3b12ad171482057
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete formal solution space above a separated resonance

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), theta in T=R/(2pi Z), and let v_1=(1,0),
v_2=(cos(alpha),sin(alpha)). Let w_i be v_i rotated by pi/2.
Let a_1,a_2,epsilon be real constants and r a positive integer. Set

  f_1(theta,t)=a_1 t^4,
  f_2(theta,t)=a_2 t^4+epsilon cos(r theta)t^5,
  D=a_2-eta a_1<0,
  b=-8D/(kappa^3 zeta)>0,
  mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
  L=kappa^2(partial_theta^2+1/4).

Fix n in {3,6,9,...} such that m=mu(n) is a positive integer.
Suppose there is delta>0 such that mu'(x)>=r/3+delta for every x>=n.
Let X,Y be real transverse coordinates and t a real wall parameter.
For nonnegative integers d write H_d(X,Y)=Im(X+iY)^d and
C_d(X,Y)=Re(X+iY)^d.

Then the coefficientwise system

  (partial_X^2+partial_Y^2)V+k^2 V+(1-kappa X)^(-2)L V=0,
  V(theta,t v_i+f_i(theta,t)w_i)=0, i=1,2,

has exactly one formal solution V=sum_{d>=n}V_d satisfying

  V_n=e^(im theta)H_n,
  supp Fourier(V_{n+s}) subset {m+q r: q in Z, |q|<=floor(s/3)}
  for every integer s>=0.

Here V_d is a homogeneous polynomial of degree d in X,Y with smooth
complex periodic coefficients, and its Fourier support means the union
of the supports of those scalar coefficients. Uniqueness is within the
printed support cone. No uniqueness among formal series outside it is
asserted. Negative leading frequency gives the conjugate solution.

Every scalar coefficient is a trigonometric polynomial. The construction
retains every actual periodic kernel: at each later harmonic degree
l=n+3j, j>=1, the entire forcing lies in the stated cone, whereas all
periodic zero modes of

  T_l=L-8(l+1)(l+2)D/(kappa zeta)

lie outside it. Their forcing is identically zero before their amplitudes
are set to zero. On the retained frequencies ell the multiplier obeys

  kappa^2(mu(l)^2-ell^2)>=3 kappa^2 delta j mu(l).

There is also a complete, but nonanalytic, growth bound. Put z=X+iY,
w=X-iY. For a homogeneous polynomial
P=sum_{a+c=d,ell in Z}p_{a,c,ell}e^(iell theta)z^a w^c,
where a,c are nonnegative integers, define

  ||P||_{tau,m}=sum |p_{a,c,ell}| exp(tau |ell-m|), tau>=0.

For each tau>=0 there is C_tau>0, depending only on
k,kappa,a_1,a_2,epsilon,r,delta,tau (not on n when these data and delta
are fixed), such that

  ||V_{n+s}||_{tau,m} <= [C_tau (n+1)^2]^s s!, s>=0.

This is a Gevrey-one upper bound in excess transverse degree, in the
explicit coefficient convention just defined. It does NOT establish
either convergence or divergence of V. In particular it supplies no
positive transverse radius for an actual full-circle fluid sector.

The complete higher-order formal solution space can also be described.
For the same fixed data set

  A_n={q in {3,6,9,...}: q>=n and mu(q) is a positive integer}.

For each q in A_n, let V^{q,+} be the normalized solution just constructed
with leading degree q and positive leading frequency mu(q), and let
V^{q,-} be its conjugate. Then EVERY formal solution of the two-wall/PDE
system vanishing in degrees below n has the unique form

  sum_{q in A_n}(c_{q,+} V^{q,+}+c_{q,-} V^{q,-}),

where the complex numbers c_{q,+},c_{q,-} are arbitrary. This sum is
interpreted coefficientwise: only finitely many summands contribute at
any fixed transverse degree. In particular, all actual later periodic
kernels are retained as independent formal seed parameters. At degree q
the Fourier coefficient at +/-mu(q) is exactly c_{q,+/-}H_q; lower seeds
have no component at either frequency.

If A_n is infinite, some of these complete compatible formal series
diverge: choosing c_{n,+}=1 and, for q>n in A_n,
c_{q,+}=exp(q^2), with all c_{q,-}=0, gives no uniformly convergent normal Taylor
series on any positive-radius full-circle transverse sector. This does
not establish divergence of an individual normalized V^{q,+}.
Arithmetic infinitude is a separate hypothesis, not proved here.

Conditional consequence, using native fact 9186596065d1c965: define

  S_b={ell in Z: ell^2=1/4+b(q+1)(q+2) for some q in {3,6,9,...}},

and let H_{S_b} be the closed span in L2(T) of exp(iell theta), ell in S_b.
If A_n is infinite and epsilon!=0, no closed complex linear subspace M
of L2(T) containing every angular coefficient of all the normalized seeds
V^{q,+/-}, q in A_n, can have the form

  M=(iota+K)H_{S_b},

where iota is inclusion in L2(T) and K:H_{S_b}->L2(T) is a compact
linear operator. The actual-germ version of this obstruction still
requires actual germs and a common full-circle fluid sector.

These are local formal statements for the two exact analytic wall graphs.
They construct no physical scattering field, obstacle pair, additional
source, open-fluid relation, or general X/CB/SC uniqueness theorem.

## proof

exec
/bin/bash -lc "rg -n '"'^#|''^##|''^###|indicial|R1|R2|R3|c3'"\\(|c6\\(|P3|scalar|symbolic|dimensionless' ../fact_graph/facts/d4f96bc7e23da36d.md ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/d4f96bc7e23da36d.md:10:## statement
../fact_graph/facts/d4f96bc7e23da36d.md:11:# Complete right reduction, its cubic method obstruction, and exact scalar branch organization
../fact_graph/facts/d4f96bc7e23da36d.md:90:||h||_(rho,tau)=sum rho^d||h_d||_tau. For a scalar series in two transverse
../fact_graph/facts/d4f96bc7e23da36d.md:143:and set a2=-kappa^3 zeta b/8. At epsilon=0 the entries are scalar and
../fact_graph/facts/d4f96bc7e23da36d.md:179:3. **The finite complete-column cancellation and the exact scalar log.**
../fact_graph/facts/d4f96bc7e23da36d.md:182:u0=-(b-1)/48. Normalize the leading coefficient of one scalar plus-axis
../fact_graph/facts/d4f96bc7e23da36d.md:183:column to Z^p. For symbolic p with the angular eigenvalue substituted
../fact_graph/facts/d4f96bc7e23da36d.md:184:as -b(p+1)(p+2), let the complete primed scalar axis after
../fact_graph/facts/d4f96bc7e23da36d.md:196:Consequently the formal scalar logarithm has
../fact_graph/facts/d4f96bc7e23da36d.md:204:exp(i sigma mu(q)theta)/(2i). Call the resulting dimensionless UNPRIMED
../fact_graph/facts/d4f96bc7e23da36d.md:213:The ENTIRE dimensionless canonical field is exactly
../fact_graph/facts/d4f96bc7e23da36d.md:218:With t now the dimensionless wall parameter, set
../fact_graph/facts/d4f96bc7e23da36d.md:235:If fixed R>0,M<infinity bound the COMPLETE scalar axis logs
../fact_graph/facts/d4f96bc7e23da36d.md:245:both signs and every finite cutoff Mcut, in this scalar subfamily.
../fact_graph/facts/d4f96bc7e23da36d.md:258:## proof
../fact_graph/facts/d4f96bc7e23da36d.md:259:# Whole proof of the complete right-reduction proposition
../fact_graph/facts/d4f96bc7e23da36d.md:270:Section12 is the fixed-k refinement of every scalar conclusion originally
../fact_graph/facts/d4f96bc7e23da36d.md:278:# All-gap right reduction: a new cubic obstruction and the complete-column remainder
../fact_graph/facts/d4f96bc7e23da36d.md:290:## 1. The full system and the actual closure question
../fact_graph/facts/d4f96bc7e23da36d.md:350:## 2. The exact noncommutative recursion, at every gap
../fact_graph/facts/d4f96bc7e23da36d.md:374:is operator composition, not scalar multiplication. In particular,
../fact_graph/facts/d4f96bc7e23da36d.md:394:the nonzero scalar kappa^2 has order ord(Q)+2>=2, a contradiction.
../fact_graph/facts/d4f96bc7e23da36d.md:420:## 3. Scope of the scalar test
../fact_graph/facts/d4f96bc7e23da36d.md:441:signs give the same scalar system, and right reduction has scalar
../fact_graph/facts/d4f96bc7e23da36d.md:449:## 4. Finite exact coefficient prescription for the first superquadratic row
../fact_graph/facts/d4f96bc7e23da36d.md:453:p+12. It is also a reproducible proof prescription for the scalar
../fact_graph/facts/d4f96bc7e23da36d.md:505:Let kappa_p=p/[8(p+1)(p+2)] denote K_p/zeta in this scalar paragraph.
../fact_graph/facts/d4f96bc7e23da36d.md:517:For j=1,2,3 apply the scalar specialization of(7): polynomial division
../fact_graph/facts/d4f96bc7e23da36d.md:520:The first two reduced scalar rows obtained from(12)--(16) agree with
../fact_graph/facts/d4f96bc7e23da36d.md:551:be the quotient of Braw_2(p;xi)+Q1(p+3;xi)R1(p) by xi-lambda_p.
../fact_graph/facts/d4f96bc7e23da36d.md:554:  R3(p)=Braw_3(p;lambda_p)
../fact_graph/facts/d4f96bc7e23da36d.md:555:       +Q1(p+6;lambda_p)R2(p)+Q2(p+3;lambda_p)R1(p).    (19)
../fact_graph/facts/d4f96bc7e23da36d.md:562:Q1(p+6;lambda_p)R2(p) | 0 | 0 | -3b^3(18b^2+b-62)/2048
../fact_graph/facts/d4f96bc7e23da36d.md:563:Q2(p+3;lambda_p)R1(p) | -b^4(b-1)/3072 | -b^3(25b-9)/4096 | b^2(39b^3+23b^2+28b+6)/3072
../fact_graph/facts/d4f96bc7e23da36d.md:577:             R3(p)=-9b^3(b-1)p^3/64+O(p^2).           (20)
../fact_graph/facts/d4f96bc7e23da36d.md:579:## 5. Why the actual analytic normalization does not remove this term
../fact_graph/facts/d4f96bc7e23da36d.md:581:In the scalar test the state substitution T_P has exact entries
../fact_graph/facts/d4f96bc7e23da36d.md:586:The reduced system is already scalar in theta. Thus conjugating it
../fact_graph/facts/d4f96bc7e23da36d.md:591:The contribution of R2 to R3'-R3 is
../fact_graph/facts/d4f96bc7e23da36d.md:593:  u[(p+6)R2(p)-p R2(p+3)],
../fact_graph/facts/d4f96bc7e23da36d.md:595:which is O(p^2), because R2 is a rational function with expansion
../fact_graph/facts/d4f96bc7e23da36d.md:596:c2 p^2+c1 p+O(1). The contribution of R1 is
../fact_graph/facts/d4f96bc7e23da36d.md:598:  (u^2/2)[(p+3)(p+2)R1(p)
../fact_graph/facts/d4f96bc7e23da36d.md:599:          -2p(p+6)R1(p+3)+p(p+7)R1(p+6)],             (21)
../fact_graph/facts/d4f96bc7e23da36d.md:601:also O(p^2). Substitute R1=c2 p^2+c1 p+c0+O(1/p):
../fact_graph/facts/d4f96bc7e23da36d.md:634:## 6. This is an obstruction to a genuinely reachable absolute path sum
../fact_graph/facts/d4f96bc7e23da36d.md:637:canonical reduced recurrence from(4) in the scalar case(10).
../fact_graph/facts/d4f96bc7e23da36d.md:665:## 7. Generic nonzero cosine coefficients: an exact degree/parity extension
../fact_graph/facts/d4f96bc7e23da36d.md:694:third reduced row is a scalar rational function of p, independent
../fact_graph/facts/d4f96bc7e23da36d.md:727:## 8. Why the signed full-column route remains credible
../fact_graph/facts/d4f96bc7e23da36d.md:730:occur. In the scalar case(10), for a symbolic input degree p
../fact_graph/facts/d4f96bc7e23da36d.md:758:  R3(p)=(lambda_p-lambda_(p+9))A9
../fact_graph/facts/d4f96bc7e23da36d.md:759:                  -R1(p+6)A6-R2(p+3)A3,
../fact_graph/facts/d4f96bc7e23da36d.md:780:operator logarithm, or an all-gap O(p) bound for these scalar log
../fact_graph/facts/d4f96bc7e23da36d.md:785:## 9. Exact current frontier
../fact_graph/facts/d4f96bc7e23da36d.md:811:## 10. Computation and literature ledger
../fact_graph/facts/d4f96bc7e23da36d.md:813:One framed symbolic test was performed via pharos compute DEFAULT,
../fact_graph/facts/d4f96bc7e23da36d.md:814:script computation/max2_round19_scalar_closure.py. The first invocation
../fact_graph/facts/d4f96bc7e23da36d.md:825:test with K=(k/kappa)^2 symbolic, to resolve the fixed-wavenumber scope.
../fact_graph/facts/d4f96bc7e23da36d.md:840:## 11. An exact all-order full-branch logarithmic equation in the scalar subcase
../fact_graph/facts/d4f96bc7e23da36d.md:843:two-branch WKB representation. It applies to the SAME scalar subcase
../fact_graph/facts/d4f96bc7e23da36d.md:847:Remove the scalar angular factor F=exp(i sigma mu(q)theta)/(2i).
../fact_graph/facts/d4f96bc7e23da36d.md:875:the formal scalar logarithm
../fact_graph/facts/d4f96bc7e23da36d.md:879:Log here is the coefficientwise finite scalar series
../fact_graph/facts/d4f96bc7e23da36d.md:921:all-order scalar compatible test. Every nonresonant coefficient
../fact_graph/facts/d4f96bc7e23da36d.md:970:next analytic question exposed by the complete scalar field,
../fact_graph/facts/d4f96bc7e23da36d.md:974:## 12. The obstruction holds for every fixed k,kappa>0 in this subfamily
../fact_graph/facts/d4f96bc7e23da36d.md:979:In these coordinates the scalar PDE is exactly
../fact_graph/facts/d4f96bc7e23da36d.md:984:the same dimensionless coefficient u=-(b-1)/48. Thus redo the
../fact_graph/facts/d4f96bc7e23da36d.md:988:  R1(p)=p b[(b-1)p^2+(18b-6)p+29b+7+3K]/[8(p+3)],
../fact_graph/facts/d4f96bc7e23da36d.md:989:  R1'(p)=p b[12pb+20b+16+3K]/[8(p+3)]>0.               (38)
../fact_graph/facts/d4f96bc7e23da36d.md:1003:were checked symbolically with K an indeterminate, through the
../fact_graph/facts/d4f96bc7e23da36d.md:1007:computation/max2_round19_scalar_closure_k2.py.
../fact_graph/facts/d4f96bc7e23da36d.md:1016:indicial operator gains kappa^2; a gap3h coefficient therefore
../fact_graph/facts/d4f96bc7e23da36d.md:1025:The scalar full-branch equation(34) in the normalized variables
../fact_graph/facts/d4f96bc7e23da36d.md:1036:## Submission clarifications and checkable finite arithmetic
../fact_graph/facts/d4f96bc7e23da36d.md:1044:B. For the original linear second-wall parameter in the scalar calculation,
../fact_graph/facts/d4f96bc7e23da36d.md:1051:factor in (9) are legitimate; the scalar amplitude is 2i times the
../fact_graph/facts/d4f96bc7e23da36d.md:1057:C. In section12 the dimensionless field is kappa^q times the original
../fact_graph/facts/d4f96bc7e23da36d.md:1064:dimensionless wall is a20=a2/kappa^3=-zeta b/8. The actual full cosine
../fact_graph/facts/d4f96bc7e23da36d.md:1067:D. The following finite recipe makes every scalar number in sections4,
../fact_graph/facts/d4f96bc7e23da36d.md:1105:indicial difference for the higher degree, supplied by b>0.
../fact_graph/facts/d4f96bc7e23da36d.md:1106:The full transformed scalar coefficients are
../fact_graph/facts/d4f96bc7e23da36d.md:1136:### Complete arbitrary-fixed-K rational data
../fact_graph/facts/d4f96bc7e23da36d.md:1140:  "scope": "exact scalar a=epsilon=0,kappa=1,k^2=K symbolic,alpha=2pi/3; b symbolic",
../fact_graph/facts/d4f96bc7e23da36d.md:1190:    "quotient1_times_R2": {
../fact_graph/facts/d4f96bc7e23da36d.md:1193:    "quotient2_times_R1": {
../fact_graph/facts/d4f96bc7e23da36d.md:1291:  "independent_column_recovery_R3": true
../fact_graph/facts/d4f96bc7e23da36d.md:1295:### Supplementary implementation of that finite recipe
../fact_graph/facts/d4f96bc7e23da36d.md:1305:"""Exact scalar test of the actual fully reduced system; evidence, not proof.
../fact_graph/facts/d4f96bc7e23da36d.md:1307:kappa=1,k^2=K symbolic, alpha=2pi/3 subcase after the actual phi?
../fact_graph/facts/d4f96bc7e23da36d.md:1308:No parameter/root/physical-mode search. b stays symbolic. Every PDE and wall
../fact_graph/facts/d4f96bc7e23da36d.md:1439:report={"scope":"exact scalar a=epsilon=0,kappa=1,k^2=K symbolic,alpha=2pi/3; b symbolic",
../fact_graph/facts/d4f96bc7e23da36d.md:1464:            "quotient1_times_R2":ev(Z[3][2],lam)*red[2][0],
../fact_graph/facts/d4f96bc7e23da36d.md:1465:            "quotient2_times_R1":ev(Z[3][1],lam)*red[1][0]}
../fact_graph/facts/d4f96bc7e23da36d.md:1469:# Independent full canonical-column recurrence, before any polynomial right division.
../fact_graph/facts/d4f96bc7e23da36d.md:1493:    report["independent_column_recovery_R3"]=True
../fact_graph/facts/d4f96bc7e23da36d.md:1494:out=Path(__file__).with_name("max2_round19_scalar_closure_k2_h%d.json"%N)
../fact_graph/facts/d4f96bc7e23da36d.md:1505:## intuition
../fact_graph/facts/d4f96bc7e23da36d.md:1506:The unique fully reduced rows still have a cubic obstruction; the complete signed columns retain cancellations involving both nonresonant characters. An exact scalar Goursat logarithm organizes the surviving analytic question without assuming its solution.
../fact_graph/facts/652aba28e912217b.md:10:## statement
../fact_graph/facts/652aba28e912217b.md:11:# Analytic first-wall reduction and the complete second-wall operator
../fact_graph/facts/652aba28e912217b.md:45:For a scalar theta function use ||F||_tau=sum|Fhat(ell)|exp(tau|ell|).
../fact_graph/facts/652aba28e912217b.md:167:displayed cubic scalar, with C_tau independent of p. All five cosine
../fact_graph/facts/652aba28e912217b.md:168:shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
../fact_graph/facts/652aba28e912217b.md:338:## proof
../fact_graph/facts/652aba28e912217b.md:339:# Proof of the integrated first-wall and second-wall theorem
../fact_graph/facts/652aba28e912217b.md:361:  full first-wall integral estimate, exact scalar wall equation and return.
../fact_graph/facts/652aba28e912217b.md:362:- Part G proves the unaveraged character Schur equivalence, joint indicial
../fact_graph/facts/652aba28e912217b.md:373:# Part A. Exact finite residual extraction
../fact_graph/facts/652aba28e912217b.md:375:## 1. Definitions and the complete finite state
../fact_graph/facts/652aba28e912217b.md:439:## 2. Direct off-compatibility check of the clean column
../fact_graph/facts/652aba28e912217b.md:509:2q(q^2+6q-7) for kappa^2. These three scalar equalities verify (11)
../fact_graph/facts/652aba28e912217b.md:556:## 3. The two actual rows and exactly what their transform cancels
../fact_graph/facts/652aba28e912217b.md:620:## 4. Every older harmonic column, with its actual coefficient
../fact_graph/facts/652aba28e912217b.md:701:Further scalar expansion, direct principal-term proofs, the complete
../fact_graph/facts/652aba28e912217b.md:705:# Part B. Complete scalar coefficient table
../fact_graph/facts/652aba28e912217b.md:709:    W=P1 P2 P3 P4 P5 P7 P8,
../fact_graph/facts/652aba28e912217b.md:710:    R=P1 P2 P4 P5 P7 P8=W/P3,
../fact_graph/facts/652aba28e912217b.md:711:    Z=P1 P2 P3 P7 P8,
../fact_graph/facts/652aba28e912217b.md:745:listed below are only scalar polynomials, not additional operators.
../fact_graph/facts/652aba28e912217b.md:760:       -kappa^4 a2 pP7(p^3+18p^2+79p+82)/(128 P1 P2 P3 P4 P5)
../fact_graph/facts/652aba28e912217b.md:764:       -zeta kappa a2^2 pP3/(16P1)+pDt^2(p^2+11)/(128 Z),
../fact_graph/facts/652aba28e912217b.md:767:       +eta pP1 P8 a1^3/3-eta pP2 P3 a1 a2^2/2
../fact_graph/facts/652aba28e912217b.md:796:the scalar part of J; each L stays in its original position relative
../fact_graph/facts/652aba28e912217b.md:817:# Part C. Whole-state right reduction and reconstruction
../fact_graph/facts/652aba28e912217b.md:819:## 1. Direct proof of the eighth-derivative inherited term
../fact_graph/facts/652aba28e912217b.md:836:In this angular principal calculation the scalar k^2 does not affect
../fact_graph/facts/652aba28e912217b.md:884:## 2. Direct proof of all three highest fifth-wall words
../fact_graph/facts/652aba28e912217b.md:904:as the coefficient of L^2g. Explicitly the scalar bracket before the
../fact_graph/facts/652aba28e912217b.md:919:Its scalar normal derivative is determined by (32)--(33):
../fact_graph/facts/652aba28e912217b.md:934:## 3. Elimination on the WHOLE inherited compatible state
../fact_graph/facts/652aba28e912217b.md:1035:## 4. The first surviving geometry-jet coefficient and reconstruction
../fact_graph/facts/652aba28e912217b.md:1077:## 5. Actual compatible background: two further high-degree cancellations
../fact_graph/facts/652aba28e912217b.md:1079:The scalar background also changes substantially when actual earlier
../fact_graph/facts/652aba28e912217b.md:1154:## 6. Finite reconstruction estimates in the actual coefficient norm
../fact_graph/facts/652aba28e912217b.md:1156:Use the Fourier l1 norm for the scalar amplitudes, and the sum of its
../fact_graph/facts/652aba28e912217b.md:1261:# Part D0. The complete first-row coefficient norm
../fact_graph/facts/652aba28e912217b.md:1270:## 4. A coefficient estimate that closes on the first-neighbor strip
../fact_graph/facts/652aba28e912217b.md:1326:# Part D. The complete next cosine row
../fact_graph/facts/652aba28e912217b.md:1336:    c_p=2pP4/(kappa eta zeta P3), gamma_p=4c_p/P1,
../fact_graph/facts/652aba28e912217b.md:1361:## Five exact Fourier shifts
../fact_graph/facts/652aba28e912217b.md:1413:## A full-row norm with a singled-out cubic scalar term
../fact_graph/facts/652aba28e912217b.md:1415:Write Z_(p,h)(ell)=u_h(p)+ell v_h(p). Let D6(p)=P1 P2 P3 P4 P5 P6.
../fact_graph/facts/652aba28e912217b.md:1424:explicit scalar polynomials, after a2 has its actual value. A compact
../fact_graph/facts/652aba28e912217b.md:1454:in (C5), with the cubic scalar subtracted for h=0. These are explicit
../fact_graph/facts/652aba28e912217b.md:1467:All FIVE shifts are included. This singles out the exact cubic scalar
../fact_graph/facts/652aba28e912217b.md:1486:# Part E. Correlated older loads and retained residual coordinates
../fact_graph/facts/652aba28e912217b.md:1500:first-wall coefficient a1. The scalar s_q and f_q are the complete
../fact_graph/facts/652aba28e912217b.md:1512:## Reusing the actual first row
../fact_graph/facts/652aba28e912217b.md:1537:## Keeping the residual as a coordinate
../fact_graph/facts/652aba28e912217b.md:1552:The equality |alpha_q|<=5/(2zeta) follows from q>=3. For any scalar
../fact_graph/facts/652aba28e912217b.md:1586:# Part F. Signed analytic coordinate and first-wall reduction
../fact_graph/facts/652aba28e912217b.md:1588:## 1. Fixed objects and the complete two-residual block
../fact_graph/facts/652aba28e912217b.md:1627:For a scalar theta function, ||.||_tau is its weighted Fourier l1 norm.
../fact_graph/facts/652aba28e912217b.md:1706:## 2. An exact analytic change of the EXISTING walls
../fact_graph/facts/652aba28e912217b.md:1795:## 3. Exact all-order signed binomial coefficients
../fact_graph/facts/652aba28e912217b.md:1829:## 4. The exact cancellation of the cubic gap-six term
../fact_graph/facts/652aba28e912217b.md:1885:Its zero-shift scalar is
../fact_graph/facts/652aba28e912217b.md:1895:only the displayed scalar zero shift. It retains all four other
../fact_graph/facts/652aba28e912217b.md:1901:the ENTIRE cubic scalar in (17) cancels exactly. This identifies a
../fact_graph/facts/652aba28e912217b.md:1911:## 5. A full first-wall solution operator with a signed integral estimate
../fact_graph/facts/652aba28e912217b.md:2053:## 6. One exact scalar second-wall equation and the remaining columns
../fact_graph/facts/652aba28e912217b.md:2072:by every accepted kernel coordinate of both signs. This is a scalar
../fact_graph/facts/652aba28e912217b.md:2148:## 8. The exact threefold wall return and a limit of conformal straightening
../fact_graph/facts/652aba28e912217b.md:2180:scalar equation used in section6. Averaging can lose the two other
../fact_graph/facts/652aba28e912217b.md:2254:# Part G. Complete character Schur operator and all-order obstruction
../fact_graph/facts/652aba28e912217b.md:2256:## 1. Exact objects and the question
../fact_graph/facts/652aba28e912217b.md:2323:## 2. Exact elimination, including an arbitrary complete forcing
../fact_graph/facts/652aba28e912217b.md:2357:## 3. The leading joint Euler/angular indicial operator
../fact_graph/facts/652aba28e912217b.md:2409:It is not a scalar polynomial in p independent of the angular operator.
../fact_graph/facts/652aba28e912217b.md:2412:## 4. The complete cone and later kernel coordinates
../fact_graph/facts/652aba28e912217b.md:2459:## 5. An all-order obstruction to a quadratic raw Schur-row majorant
../fact_graph/facts/652aba28e912217b.md:2611:## 6. Why residual covariance still matters after Schur elimination
../fact_graph/facts/652aba28e912217b.md:2638:## 7. The exact remaining signed column norm
../fact_graph/facts/652aba28e912217b.md:2676:# Part H. Independent algebraic check inside this author proof
../fact_graph/facts/652aba28e912217b.md:2678:## Independent handwritten check of the a1-squared cubic coefficient
../fact_graph/facts/652aba28e912217b.md:2686:       [(p^2+9p+22)/(8P4 P5)-P3/(16P1)].
../fact_graph/facts/652aba28e912217b.md:2693:2P1 P8-3P2 P3+(p-2)(p-1)=0. No other beta coefficient has an a^2 term.
../fact_graph/facts/652aba28e912217b.md:2711:whole a^2 scalar has cubic -6 and quadratic -358, agreeing with the
../fact_graph/facts/652aba28e912217b.md:2718:# Completion of the norm equivalence in the statement
../fact_graph/facts/652aba28e912217b.md:2756:## intuition
../fact_graph/facts/652aba28e912217b.md:2757:Straightening the existing first wall preserves both pure axes and reveals signed source covariance. A positive triangular integral controls the full first-wall solution. Exact three-character elimination identifies the remaining joint indicial operator and an all-order obstruction to quadratic raw-row majorants, while retaining the unresolved complete signed canonical-column norm.

codex
The five cited facts have matching hypotheses and support the formal reductions used here. I’m now checking the new off-solution diagonal, the scalar coefficient asymptotics, and the nonlinear source invariance.

exec
/bin/bash -lc "sed -n '2357,2411p' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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

    [z^(p+3)]E(vz^p)=-gind_p T_p v,
    gind_p=i eta kappa zeta p/[4(p+1)(p+2)],
    T_p=L+kappa^2 b(p+1)(p+2).                          (7)

At degrees p+1 and p+2 the nonresonant forcing is zero; at p+3 the
output is resonant. Consequently Q(z^p v) begins at degree p+4.
Since F raises degree by at least2, Pi_0 F Q cannot alter (7).

Let D_z=z partial_z. On positive resonant powers define the exact
normalized operator

    ScrT=-gind(D_z)^(-1) z^(-3) ScrE,
    gind(D_z)z^p=gind_p z^p.                          (8)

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


exec
/bin/bash -lc "rg -n '"'^#|''^##|''^###|Goursat|M_a|supplied|delayed'"' ../fact_graph/facts/3a277d1db76a1842.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
10:## statement
11:# Full angular Goursat logarithms and a uniform analytic boundary map for supplied cone data
63:    M_a h(theta,y)=-[S h](theta,0,y).
115:supplied axis data in assertion 4 need not have this vanishing.
119:For a=0, and only as the stated symmetric-case reduction, M_a=I and
142:h_-=M_a h, and construct the two branches just specified. The expression
183:lower coefficient equations retained, its delayed diagonal at degree
254:4. Uniform analytic Goursat logs and the full paired boundary map for
255:supplied data.
269:For independently supplied f_- of norm at most M the branch
304:For a supplied pair of sum norm at most M, form both independent
319:for all supplied pairs f,g in the ball, uniformly in q,sigma and
335:negative strip. For a=0 the same supplied f on both axes gives the
337:general a, the analytic assertion here concerns the supplied pair;
338:it does not infer a bound for Log(M_a h/(F y^q))/q from a field bound.
356:its delayed boundary equation. The full lower-degree nonlinear load
361:## proof
362:# Proof of the full angular supplied-data theorem
375:delayed-current-row details explicit. All its mathematical conclusions are
398:  The separate supplied-data theorem permits any zero-constant cone
402:# Full angular branch/log system for the complete circular model
411:acf7acdfa8c9fb8b (full two-axis Goursat reconstruction),
418:## 1. Entire model and two different branch axes
473:Define the FULL Goursat operator
509:## 2. Exact angular equations, including the finite-q terms
517:Then the two full PDEs equivalent to the Goursat branches are
569:## 3. Both complete wall equations
598:Uniqueness of the individual Goursat problems identifies the branches
627:## 4. A closed equation on ONE complete axis, without an extra bulk obligation
632:    M_a h(theta,y)=-[S h](theta,0,y).                   (17)
639:    h_+=F x^q exp(q f), h_-=M_a h_+,
643:The exact first-wall identities and Goursat uniqueness imply
652:log f. The operator Gcal and M_a are full operators, not a finite
672:## 5. Exact passage to the accepted primed axis and preservation of sources
720:## 6. What the new equations establish and what still needs proof
725:coefficients A,B are symmetric, M_a is the identity and
727:the Goursat solution and first-wall uniqueness; epsilon need not be
740:forward Goursat/S estimates bound a field for supplied analytic
750:## 7. Exact linearization of the full boundary-log equation
755:Then delta h_+=q h_+ varphi, and by linearity of M_a,Gcal,S,
830:## 8. Two direct closure attempts and minimal falsification tests
832:### 8a. Scalar angular separation fails at the actual first nontrivial axis term
863:### 8b. The finite-q angular second derivative is not a bounded small perturbation
902:the delayed boundary diagonal (24), and every signed lower-degree
905:### 8c. Cauchy solution for supplied data does not solve boundary determination
907:Treating (10+) as a nonlinear Goursat/Cauchy equation would start with
909:The full S estimates bound the field for supplied analytic f, but leave
911:until the delayed row. The good inverse (26) is only its indicial part.
914:nonresonant coefficient needed to reach the delayed row. Dropping those
922:## 9. A positive uniform bulk-log estimate for SUPPLIED cone-axis data
927:in (29). The answer at this supplied-data scope is affirmative.
929:### 9a. Statement and sharper branch support
939:frequency sigma m+l. Define the FULL Goursat plus branch using the
949:In particular the normalized Goursat unit has a zero-free analytic
952:holds for the minus branch with y replacing x and its supplied
964:and adds nonnegative x,y exponents. Every Goursat integration adds
972:### 9b. Retaining the mixed derivative reduces the angular loss
1033:### 9c. An analytic scalar majorant proved by characteristics
1117:### 9d. Comparison and exact scope
1137:This proves, internally, a q-independent normalized Goursat-log
1138:estimate from supplied analytic cone-axis logs. In particular it
1142:For a=0 the first-wall map M_a is the identity, so the SAME supplied
1150:boundary operator on a scale of radii for supplied data, not just
1153:For general a, (32) applies separately to each supplied axis log.
1155:minus-axis log obtained from M_a, nor introduce such a bound as a
1164:Uniform boundedness of the boundary operator on supplied analytic
1170:### 9e. The full TWO-axis boundary-log map is analytic on supplied-data balls
1173:needing to estimate M_a. Keep TWO supplied axis logs f_+,f_- in the
1185:outputs, independent of q,sigma and the supplied pair in the ball.
1199:The dependence on the pair of supplied logs is analytic with a
1205:exponential, the Goursat recurrence and the formal logarithm have
1227:boundary-log operator on supplied data, including the two distinct
1231:belongs to the supplied analytic ball, nor give a uniformly bounded
1234:supplied data is not a bound on its formal kernel parametrization.
1239:equivalently use the closed one-axis form (19), with M_a kept exact.
1246:# Supplements completing the stand-alone proof
1248:## A. Application of the accepted predecessors
1264:nonzero difference occurred, its next delayed compatibility would be
1269:M_a, E=I-Cwall-Jwall, Schur diagonal, and analytic fixed-loss
1273:on the unknown minus log. The Goursat uniqueness used in the source
1294:and its uniform supplied-data analytic estimate.
1296:## B. Delayed indexing and the exact derivative, including s=3
1320:are solved before this delayed row is normalized. In the parameter t
1338:common trace can affect the first delayed coefficient only through a
1349:the delayed diagonal. This is the first instance of the stated
1362:## C. Common constants and a complete construction of the majorant
1429:sigma, or an individual supplied datum. Zero M0 causes no exception.
1443:has no zeros. Its formal coefficients are those of the Goursat
1451:## D. Uniform boundary tails and Banach analyticity in detail
1479:supplied pair in the M+2 ball and all q,sigma. Every substitution
1490:The ordered Goursat recurrence has finitely many integrations at
1532:## E. Conditional canonical reconstruction and scope
1556:is a supplied datum in a common norm ball. The full nonlinear
1562:## intuition
1563:The finite-q mixed derivative retains an exact multiplier (1+D_x/q)^-1. Directional frequency support turns the angular second derivative into one radial derivative, allowing a q-independent analytic characteristic majorant for supplied logarithmic axes. The full nonlinear walls, signed column structure and source transformations remain; canonical zero containment is not inferred.

exec
/bin/bash -lc "sed -n '974,1135p' ../fact_graph/facts/d4f96bc7e23da36d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "rg -n '\"(N|X|CB|SC)\"' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 12. The obstruction holds for every fixed k,kappa>0 in this subfamily

The specialization k=kappa=1 above was only a convenient table.
There is no need to select a new frequency. For arbitrary fixed
k,kappa>0 set Z=kappa z, W=kappa w and K=(k/kappa)^2>0.
In these coordinates the scalar PDE is exactly

  4 V_(ZW)+[K+(1-(Z+W)/2)^(-2)(partial_theta^2+1/4)]V=0,

and the second-wall coefficient is -zeta b/8. The actual phi has
the same dimensionless coefficient u=-(b-1)/48. Thus redo the
SAME finite identities(12)--(16), replacing only Q0=1+xi by K+xi.
The first row becomes

  R1(p)=p b[(b-1)p^2+(18b-6)p+29b+7+3K]/[8(p+3)],
  R1'(p)=p b[12pb+20b+16+3K]/[8(p+3)]>0.               (38)

The p5 and p4 entries of the cancellation table(19) are unchanged.
The p3 entry in its first row is now

  b^2(6Kb+84b^3-901b^2+244b-12)/6144,

and that in its third row is now

  b^2(-3Kb+39b^3+23b^2+31b+6)/3072.

The middle entry is unchanged. The K terms CANCEL in their sum.
Hence(20) and(23) hold for EVERY K>0 with the same leading cubic
coefficient; their O(p2) terms can depend on K. These identities
were checked symbolically with K an indeterminate, through the
same complete recurrence and independent full-column recovery,
not by a frequency sweep. This was the fourth DEFAULT compute
invocation, about two seconds, with script
computation/max2_round19_scalar_closure_k2.py.

Returning to the original variables gives

  R'_(p+9,p)=-9 kappa^11 b^3(b-1)p^3/64+O_(k,kappa,b)(p^2),
  R'_(p+3,p)
    =kappa^5 p b[12pb+20b+16+3(k/kappa)^2]/[8(p+3)]>0.  (39)

Indeed normalized amplitudes scale by kappa^(-p), while the
indicial operator gains kappa^2; a gap3h coefficient therefore
gains kappa^(3h+2). The absolute-path argument in section6 now
holds with those fixed k,kappa. The epsilon grading and parity
argument in section7 also applies unchanged, with
epsilon_hat=epsilon/kappa^4. Thus for ANY fixed k,kappa>0,
a=0,alpha=2pi/3 and a fixed b,r admitting the prescribed origin
and slope, all but at most two epsilon violate the quadratic
all-gap envelope and the corresponding absolute-path bound.

The scalar full-branch equation(34) in the normalized variables
retains its exact form with the final term
(Z/q^2)(K-2bG) in place of (z/q^2)(1-2bG).
Its zw coefficient becomes [b(q+1)(q+2)-K]/[4q(q+1)].
The leading complete-column coefficients displayed in section8
are unchanged. This gives the same surviving signed cancellation
mechanism without changing the original fixed wavenumber.


END COMPLETE ORIGINAL MATHEMATICAL MANUSCRIPT

## Submission clarifications and checkable finite arithmetic

A. The full source conditions in section1 include EVERY coefficient of
Gamma'f' below n+3 before applying N. The inverse (I-Z')^-1 multiplies
the complete normalized forcing, not just its resonant leading term.
The canonical recurrence is homogeneous only after the forcing is zero;
the general forced assertion retains H'a'+U'f'.

B. For the original linear second-wall parameter in the scalar calculation,
its leading plus coordinate is exp(2pi i/3)t. Rescale the parameter by
this constant rotation before the tangent-to-identity part of (9). On
resonant degree p in3N the diagonal rotation exp(2pi i p/3) is exactly1.
The diagonal nonresonant wall trace is sin(2pi t/3)/zeta=s_t after
extracting the harmonic amplitude, as in (13)--(15). Both such diagonals
are nonzero. Therefore their elimination and the unit resonant left
factor in (9) are legitimate; the scalar amplitude is 2i times the
resonant plus-axis coefficient at EVERY degree. Division of the
resonant wall trace by K_p/zeta yields (16) and the displayed diagonal
xi-lambda_p. The factor 2i is constant on all resonant state coordinates
and hence leaves every reduced row unchanged.

C. In section12 the dimensionless field is kappa^q times the original
canonical field expressed at z=Z/kappa,w=W/kappa. After removing
exp(i sigma mu(q)theta)/(2i), its plus axis is h_q(Z)=Z^q+... .
This harmless leading normalization is explicit here; returning to the
original field multiplies its column by kappa^(-q), a fixed exponential
origin weight. It changes none of the row/path assertions or the
conditional complete-column criterion. The coefficient of the quartic
dimensionless wall is a20=a2/kappa^3=-zeta b/8. The actual full cosine
coefficient would be epsilon_hat=epsilon/kappa^4.

D. The following finite recipe makes every scalar number in sections4,
8 and12 a specified rational identity, independent of software:
work in the field Q(p,b,K); treat xi as a polynomial indeterminate.
Set top=12. For each t=0,...,12 use P=p+t and compute (12) only to
s=12-t, taking Q0=K+xi and Qh=(h+1)xi/2^h for h>=1.
Use generalized binomial coefficients
binom(x,j)=product_(i=0)^(j-1)(x-i)/j!, with binom(x,0)=1.
Form every W_(t+s,t) by (13)--(14), and then every H_(t,i) by (15).
For j=0,1,2,3 form its full residual at degree p+3j+3 by (16);
the diagonal coefficient is checked as the polynomial
xi+b(p+3j+1)(p+3j+2). For decreasing i<j divide
raw_(j,i)+sum_(i<l<j)Z_(j,l)R_(l,i) by
xi+b(p+3i+1)(p+3i+2). Polynomial division is the finite synthetic
recurrence printed just after (19). This produces all three R rows.
There are no other wall/PDE terms at this degree, since each excluded
term has strictly larger total degree. In each integration the
coefficient denominator 4(P+a)e in (12) is nonzero for p>=3.

For conjugacy set u=-(b-1)/48,
T_(j,i)=binom(p+3i,j-i)u^(j-i), and obtain its finite inverse by
Tinv_(j,j)=1,
Tinv_(j,i)=-sum_(i<=l<j)T_(j,l)Tinv_(l,i).
Let M_(j,j)=-b(p+3j+1)(p+3j+2), M_(j,i)=R_(j,i) for i<j.
The complete primed rows are the entries of T M Tinv below its
diagonal. This is exactly the conjugacy in section5, not a new row
approximation.

For independent compatible coefficients set lambda=-b(p+1)(p+2),
A0=1. For d=1,...,9 not divisible by3 put
A_d=-sum_(j<d) W_(d,j)(lambda)A_j/s_d.
For d>0 divisible by3, first put
Aextra=-sum_(j<d)W_(d+1,j)(lambda)A_j/s_(d+1), and then
A_d=-[sum_(j<d)W_(d+3,j)(lambda)A_j+
                 W_(d+3,d+1)(lambda)Aextra]/W_(d+3,d)(lambda).
The missing degree-d term in Aextra has zero coefficient because the
wall gap1 coefficient vanishes. The degree d+2 term also has wall gap1
in the delayed row, and the degree d+3 diagonal is zero. These are all
possible omitted indices. The displayed denominator is the nonzero
indicial difference for the higher degree, supplied by b>0.
The full transformed scalar coefficients are
c_d=sum_(j=0)^floor(d/3) A_(d-3j)binom(p+d-3j,j)u^j.
Their polynomial parts give the complete table in section8.

For clarity on extracting asymptotic coefficients of any resulting
rational expression N(p)/D(p), collect N=sum N_a p^a,
D=sum D_a p^a, with highest denominator index d and D_d!=0.
Compute its polynomial part downward, starting at e=deg(N)-d, by
c_e=[N_(d+e)-sum_(j>e)c_j D_(d+e-j)]/D_d.
Apply this to each of the three terms in (19). The three p5/p4/p3
rows for arbitrary K are exactly the cubic_audit table printed next.
The p5 and p4 entries cancel. At p3 the common numerator over6144
is the sum
b^2(6Kb+84b^3-901b^2+244b-12)
-9b^3(18b^2+b-62)
+2b^2(-3Kb+39b^3+23b^2+31b+6)
=-864b^3(b-1).
The K terms cancel here as well. This gives -9b^3(b-1)/64.
Every rational equality in the following full data can also be checked
by multiplying by its displayed denominators and using these finite
recurrences. No numerical approximation or parameter sample is used.

The complete finite data are printed rather than outsourced to a file.
The entries called old_exact and new_exact are rational functions;
double asterisks denote powers. The elapsed time and final boolean
describe supplementary computation only. The proof is the exact
coefficient prescription and rational identities above; it does not
ask the reader to trust that boolean or rerun a tool. The author does
not claim to have independently hand-recomputed every long numerator.


 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

codex
The off-solution delayed diagonal checks out: the residual starts at excess degree six, so its correction terms cannot affect the first delayed row. I’m finishing the fixed-gap and scalar asymptotic checks, then I’ll apply the reference and report skills.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The checks found no critical errors or gaps. The conclusions stay within the stated formal and fixed-gap scope, and the full forcing is retained through the reductions. I’m writing the verification JSON now.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..39a77b22481a2a5b51626d8aa123723d8c1be396
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the supplementary Sections A-D and the complete manuscript sequentially. The five cited facts were checked against their fact-graph statements; their hypotheses and operator conventions match, and no prohibited conditional premise is inherited. The off-solution logarithmic identities, derivative corrections, complete forced transport, inherited residuals, and seed terms are valid. The changed-state recurrence retains the correct angular shifts and current diagonal, with the stated cone lower bound. The fixed-gap estimates justify the raw leading coefficients and formal arcsinh cancellation on fixed finite frequency sets. The scalar compensation coefficients follow from the cited symbolic rows with the correct physical scaling and current-row denominator. The off-zero delayed diagonal, bottom compatibility condition, and polynomial averaging establish the specified nonlinear presentation. Ordered right-division uniqueness preserves its remainder and fully reduced source under the stated left multiplication, without inverting angular kernels. The final conjugated operator annihilates the unit at the canonical zero. No external-paper reference requires retrieval, and no hard-prohibition violation, critical error, or proof gap was found. The proof does not establish the explicitly excluded convergence or uniform analytic bounds.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..39a77b22481a2a5b51626d8aa123723d8c1be396
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the supplementary Sections A-D and the complete manuscript sequentially. The five cited facts were checked against their fact-graph statements; their hypotheses and operator conventions match, and no prohibited conditional premise is inherited. The off-solution logarithmic identities, derivative corrections, complete forced transport, inherited residuals, and seed terms are valid. The changed-state recurrence retains the correct angular shifts and current diagonal, with the stated cone lower bound. The fixed-gap estimates justify the raw leading coefficients and formal arcsinh cancellation on fixed finite frequency sets. The scalar compensation coefficients follow from the cited symbolic rows with the correct physical scaling and current-row denominator. The off-zero delayed diagonal, bottom compatibility condition, and polynomial averaging establish the specified nonlinear presentation. Ordered right-division uniqueness preserves its remainder and fully reduced source under the stated left multiplication, without inverting angular kernels. The final conjugated operator annihilates the unit at the canonical zero. No external-paper reference requires retrieval, and no hard-prohibition violation, critical error, or proof gap was found. The proof does not establish the explicitly excluded convergence or uniform analytic bounds.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the supplementary Sections A-D and the complete manuscript sequentially. The five cited facts were checked against their fact-graph statements; their hypotheses and operator conventions match, and no prohibited conditional premise is inherited. The off-solution logarithmic identities, derivative corrections, complete forced transport, inherited residuals, and seed terms are valid. The changed-state recurrence retains the correct angular shifts and current diagonal, with the stated cone lower bound. The fixed-gap estimates justify the raw leading coefficients and formal arcsinh cancellation on fixed finite frequency sets. The scalar compensation coefficients follow from the cited symbolic rows with the correct physical scaling and current-row denominator. The off-zero delayed diagonal, bottom compatibility condition, and polynomial averaging establish the specified nonlinear presentation. Ordered right-division uniqueness preserves its remainder and fully reduced source under the stated left multiplication, without inverting angular kernels. The final conjugated operator annihilates the unit at the canonical zero. No external-paper reference requires retrieval, and no hard-prohibition violation, critical error, or proof gap was found. The proof does not establish the explicitly excluded convergence or uniform analytic bounds.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..39a77b22481a2a5b51626d8aa123723d8c1be396
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the supplementary Sections A-D and the complete manuscript sequentially. The five cited facts were checked against their fact-graph statements; their hypotheses and operator conventions match, and no prohibited conditional premise is inherited. The off-solution logarithmic identities, derivative corrections, complete forced transport, inherited residuals, and seed terms are valid. The changed-state recurrence retains the correct angular shifts and current diagonal, with the stated cone lower bound. The fixed-gap estimates justify the raw leading coefficients and formal arcsinh cancellation on fixed finite frequency sets. The scalar compensation coefficients follow from the cited symbolic rows with the correct physical scaling and current-row denominator. The off-zero delayed diagonal, bottom compatibility condition, and polynomial averaging establish the specified nonlinear presentation. Ordered right-division uniqueness preserves its remainder and fully reduced source under the stated left multiplication, without inverting angular kernels. The final conjugated operator annihilates the unit at the canonical zero. No external-paper reference requires retrieval, and no hard-prohibition violation, critical error, or proof gap was found. The proof does not establish the explicitly excluded convergence or uniform analytic bounds.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the supplementary Sections A-D and the complete manuscript sequentially. The five cited facts were checked against their fact-graph statements; their hypotheses and operator conventions match, and no prohibited conditional premise is inherited. The off-solution logarithmic identities, derivative corrections, complete forced transport, inherited residuals, and seed terms are valid. The changed-state recurrence retains the correct angular shifts and current diagonal, with the stated cone lower bound. The fixed-gap estimates justify the raw leading coefficients and formal arcsinh cancellation on fixed finite frequency sets. The scalar compensation coefficients follow from the cited symbolic rows with the correct physical scaling and current-row denominator. The off-zero delayed diagonal, bottom compatibility condition, and polynomial averaging establish the specified nonlinear presentation. Ordered right-division uniqueness preserves its remainder and fully reduced source under the stated left multiplication, without inverting angular kernels. The final conjugated operator annihilates the unit at the canonical zero. No external-paper reference requires retrieval, and no hard-prohibition violation, critical error, or proof gap was found. The proof does not establish the explicitly excluded convergence or uniform analytic bounds.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..39a77b22481a2a5b51626d8aa123723d8c1be396
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T203024Z_0c69f64259e9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the supplementary Sections A-D and the complete manuscript sequentially. The five cited facts were checked against their fact-graph statements; their hypotheses and operator conventions match, and no prohibited conditional premise is inherited. The off-solution logarithmic identities, derivative corrections, complete forced transport, inherited residuals, and seed terms are valid. The changed-state recurrence retains the correct angular shifts and current diagonal, with the stated cone lower bound. The fixed-gap estimates justify the raw leading coefficients and formal arcsinh cancellation on fixed finite frequency sets. The scalar compensation coefficients follow from the cited symbolic rows with the correct physical scaling and current-row denominator. The off-zero delayed diagonal, bottom compatibility condition, and polynomial averaging establish the specified nonlinear presentation. Ordered right-division uniqueness preserves its remainder and fully reduced source under the stated left multiplication, without inverting angular kernels. The final conjugated operator annihilates the unit at the canonical zero. No external-paper reference requires retrieval, and no hard-prohibition violation, critical error, or proof gap was found. The proof does not establish the explicitly excluded convergence or uniform analytic bounds.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
92,099
{
  "verification_report": {
    "summary": "Verified the supplementary Sections A-D and the complete manuscript sequentially. The five cited facts were checked against their fact-graph statements; their hypotheses and operator conventions match, and no prohibited conditional premise is inherited. The off-solution logarithmic identities, derivative corrections, complete forced transport, inherited residuals, and seed terms are valid. The changed-state recurrence retains the correct angular shifts and current diagonal, with the stated cone lower bound. The fixed-gap estimates justify the raw leading coefficients and formal arcsinh cancellation on fixed finite frequency sets. The scalar compensation coefficients follow from the cited symbolic rows with the correct physical scaling and current-row denominator. The off-zero delayed diagonal, bottom compatibility condition, and polynomial averaging establish the specified nonlinear presentation. Ordered right-division uniqueness preserves its remainder and fully reduced source under the stated left multiplication, without inverting angular kernels. The final conjugated operator annihilates the unit at the canonical zero. No external-paper reference requires retrieval, and no hard-prohibition violation, critical error, or proof gap was found. The proof does not establish the explicitly excluded convergence or uniform analytic bounds.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
