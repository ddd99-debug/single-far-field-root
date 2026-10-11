# Root mathematical synthesis: signed log variations and a fixed-loss estimate
2026-10-11 18:58 UTC. Author derivation; UNVERIFIED and not a graph fact.
Same original stage04/main/Goal; no new assignment or submission.
The sole N22 native review started 18:55:01 UTC and was pending at 18:57;
X20's d4f96bc7e23da36d call is terminal. Keep the current four actors.

## Reading and status
Read the complete 760-line current X20 FULL_ANGULAR_LOG.md (SHA256
a3f584c887b92203c3be88fe87ddccafdd714e741f9f70458d8e32437104110c),
N22 complete statement and pre-call binding, main10 and BEAT_1850.
Read the N21 frozen v2 complete proof in the preceding root turn; N22 proof
hash 9edb683c0b7781d29bf5a080a69146e61ff9c69ca4481d98977d128a120ad91c
is identical. No reread is represented as new acceptance.
All of X20's post-terminal angular sections, especially its positive
supplied-axis lemma in section9, are outside accepted d4.

## 1. Audit of the positive supplied-axis argument
For the plus branch, the sharper offset support is |ell| <= c*u,
c=r/3, where u is the x exponent AFTER removing F*x^q.
A,B are theta independent in these exact first-wall coordinates, so both
Goursat integration and the formal scalar logarithm preserve that cone.
Keeping L_q=1+D_x/q gives the coefficient multiplier
ell^2/(q+u_out) <= c^2*u_in when u_out>=u_in+1.
This is why the combined mixed/second-angular term has a first-order
majorant, whereas the isolated same-norm second derivative is unbounded.

I checked the characteristic proof in section9 directly. If H_y=F(x,y,p),
p=x H_x, the proposed equations X_y=-X F_p, P_y=X F_x,
U_y=F-P F_p have
d_y[U_s-(P/X)X_s]=0. Indeed (P/X)_y=F_x+(P/X)F_p, and substitution
cancels every F_xp and F_pp term. The initial bracket is zero.
X and P are divisible by s; the division at s=0 is removable. Thus the
constructed characteristic solution yields H_x=P/X and H_y=F.
The positive-coefficient comparison retains all finite-q terms and has
smaller total degree on its right side. This supports the supplied-data
lemma at its printed scope; it does not verify a canonical-axis bound.

## 2. Exact complete signed Hessian of the boundary logarithm
This is a further algebraic consequence, with no row truncation.
For a supplied axis f write h=F*x^q exp(q f). Let
K_+ h=(Gcal h)(theta,xi,ups), and
K_- h=(Gcal M_a h)(theta,xi,ups),
with the full ordered Goursat operators and accepted first-wall map.
The leading factors of K_+h and K_-h agree since q is an existing
resonant origin, so their formal ratios below are well defined.
Put
  B(f)=(1/q)Log[(K_+h)/(K_-h)]
       =g_geom+chi_+[f]_wall-chi_-[f]_wall,
  T_±(v)=K_±(h*v)/(K_±h), L(v)=T_+(v)-T_-(v),
  M(v)=(T_+(v)+T_-(v))/2.
The geometric log is independent of f. Differentiating the complete
exponential axis, delta h=q*h*v and delta^2 h=q^2*h*v*w, gives
  DB(f)[v]=L(v),
  D^2B(f)[v,w]
    =q{T_+(vw)-T_+(v)T_+(w)-T_-(vw)+T_-(v)T_-(w)}
    =q{L(vw)-M(v)L(w)-M(w)L(v)}.                 (A)
Both formulas are exact formal coefficient identities at arbitrary f.
At a zero-wall solution K_+h=K_-h=Y_wall, the first derivative becomes
  L(v)=[S(h*v)]_wall/Y_wall,
agreeing with X20(22). Every old source, nonresonant coefficient and
angular operator remains inside these full maps. No inverse of Y_wall
in an analytic norm is being assumed by this formal identity.

Equation(A) identifies the nonlinear boundary load as a signed Leibniz
defect of the COMPLETE operator, rather than a sum of absolute paths.
The explicit q is not itself a divergence statement. For multiplicative
composition maps each branch covariance is exactly zero; the surviving
quantity measures the full Goursat/first-wall failure of multiplicativity.
Estimating the four terms separately would discard this cancellation.

## 3. Conditional positive fixed-loss derivative consequence for a=0
Assume only the internally proved supplied-axis lemma X20 section9,
not the unknown canonical estimate. Fix input radius R, strip tau and
0<M0<M1. On the offset-cone Banach ball ||f||_(R,tau)<=M1 the plus
normalized log is uniformly bounded by C on fixed smaller disks.
For a=0, M_a=I, so transpose supplies the minus branch with the same
bound. Choose a single wall radius r_w>0 such that both full wall
coordinate substitutions have Fourier-l1 norms less than the bulk radius.
Then
  ||B_q,sigma(f)-g_geom||_(r_w,tau) <= 2C            (B)
uniformly in all existing q and both signs on that input ball.
The wall coordinates contain the full epsilon*cos(r theta), and the
Fourier-l1 algebra bound applies to the complete convergent substitution.

This also supplies a uniform parameter-analytic estimate, not just a
pointwise-in-f bound. For ||f||<=M0, v in the same cone space and
|z|*||v||<M1-M0, every formal coefficient of B(f+zv) is holomorphic
in z (finite Goursat/log operations). The same positive majorant gives
uniform convergence on one smaller output domain throughout any closed
parameter disk. Integrating its uniformly convergent series around a
circle of radius t<(M1-M0)/||v|| and then taking t to that limit yields
  ||D^j B(f)[v,...,v]||_(r_w,tau)
      <= j! * 2C * (||v||_(R,tau)/(M1-M0))^j.      (C)
The geometric term differentiates to zero. Mixed variations follow from
the same multi-parameter circle integral, keeping the total input
variation inside the M1 ball. This proof uses no unknown root or same-
radius inverse and spends one fixed loss for the whole family, not one
loss per coefficient. In particular, the exact q-weighted signed
covariances in (A) have a uniform bound in this supplied-data setting.
All assumptions of (B),(C) include a=0; no general-a minus-log estimate
is imported from the accepted field norm.

## 4. The precise unpaid implication
A bounded analytic boundary map on input radius R to output radius r_w
does not give a uniform inverse from output back to R. Applying the
accepted delayed diagonal inverse (cost const/j) controls its indicial
part only. It does not control the complete lower-state right side on
a common domain, and repeated use of a fixed strict radius loss is not
an all-order argument. The actual canonical f is still not known to
belong to ANY common R,M0 ball. Thus (C) is useful only as a complete
signed-load tool inside a proposed analytic-scale proof, not a proof
of (21), a global relation, or general N/X/CB/SC uniqueness.
For general a the same formal Hessian holds; the two-branch issue and
the selected plus-axis estimate remain as in X20 section9d.

Original main may relay this as advice within existing X20 work after
checking for overlap. Do not create another worker, repeat a completed
fact submission, interrupt N22 review, or start a fragment review.
The existing N22 whole cap/rim result must retain its current accurate
scope. Main10's typical-slice consequence is outside that frozen call.
