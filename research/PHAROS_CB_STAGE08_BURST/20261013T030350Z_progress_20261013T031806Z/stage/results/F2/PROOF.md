# F2 — finite Killing derivatives with the actual second-wall forcing

Status: FIRST SAVED FORMULA; native helper candidate, not a fact. No fact_submit.
UTC first save: 2026-10-13T03:13 (stage hard stop 03:33:50.871359).

Let K=(a_axis cross (x-o)) dot grad be the globally defined axial rotation,
so K=partial_theta in the exact circle chart. Put H=Delta+k^2. For every
finite polynomial P and each ORIGINAL actual exterior field U_j=p+s_j,

    H[P(K)U_j]=0 on G_j,
    (partial_R-Lambda_out)P(K)U_j
       =P(K)(partial_R-Lambda_out)p on an enclosing sphere.       (F2.1)

The second equality uses a sphere centered at o, where K is tangent and
commutes with both radial differentiation and the outgoing DtN map. It
retains P(K)s_j, the derivative of the whole response; P(K)U_j is not
asserted to obey the second zero wall.

For the exact second wall write B_2 U(theta,t)=U(theta,t v_2+f w_2),
f=a_2 t^4+g(theta)t^5, g=epsilon cos(r theta), and N_2=w_2 dot grad_(X,Y).
Differentiation at fixed t gives the exact first commutator

    B_2 K U = partial_theta(B_2 U)-g'(theta)t^5 B_2 N_2 U,
    B_2 K U = -g'(theta)t^5 B_2 N_2 U       when B_2 U=0.          (F2.2)

On the exact first wall, whose defining function is theta-independent,
B_1 K U=0. Thus even the first propagated derivative has a definite
second-wall forcing. All further finite projections must retain its
higher-order commutators. The next work is to give their full formula,
express the first two in physical Cauchy data, and pair them with the
complete source on a genuine exterior truncation.

Sources opened: fixed PROBLEM; stage TASK; 24e75b775030b033 statement and
proof sections 1–3; 652aba28e912217b statement. Native fact_search/get were
attempted first and returned tool errors; exact project fact files used
as the task expressly permits. No sibling draft read.

## First finite annihilator and its unpaid boundary term

For the ACTUAL first nonzero degree n write V_n=F H_n, where
F=c_+ exp(i m theta)+c_- exp(-i m theta), m=mu(n). The accepted
source theorem gives this only for an existing n; no root is selected.
Take W=(K^2+m^2)U. It is a legitimate actual-exterior Helmholtz field
and its leading carrier coefficient is zero. But exact wall composition
at degree n+4 gives

    [t^(n+4)]B_2 W=-n cos(n alpha)(g''F+2g'F').          (F2.3)

More generally that coefficient is
-n cos(n alpha)[P(partial_theta),g]F for W=P(K)U. Indeed the only
non-theta-constant wall coefficient contributing a commutator at this
first degree is the single displacement g t^5 of V_n. Every other term
commutes at this order. The theta-independent restoring multiplier
(1-kappa X)^(-1/2) changes no first nonzero commutator coefficient.
For g=epsilon cos(r theta), m>r, the outer frequencies +/- (m+r)
in (F2.3) have coefficients

    n cos(n alpha) epsilon*r*(r+2m)c_+/2,
    n cos(n alpha) epsilon*r*(r+2m)c_-/2,

respectively. They are distinct, and at least one is nonzero. This is the
explicit source retained when the finite carrier annihilator is used.

## Exact finite normal-jet implementation

Use orthonormal transverse coordinates (t,b) along (v_2,w_2). Write
f(theta,t)=a_2 t^4+g(theta)t^5 and rho=b-f(theta,t). Set

    uhat(theta,t,rho)=U(theta,t v_2+(rho+f(theta,t))w_2),
    h_l(theta,t)=partial_rho^l uhat(theta,t,0).

These are jets of the SAME actual germ, and h_0=0. The original rotation
is pulled back to D=partial_theta-f_theta partial_rho. For every j>=1,

    B_2 K^j U
      = sum_(l=1)^j (-1)^l j!/l!
          sum_(a_1+...+a_l+b=j; a_i>=1,b>=0)
          (prod_i partial_theta^(a_i)f)/(a_1!...a_l! b!)
             partial_theta^b h_l.                           (F2.4)

Proof: with an auxiliary scalar z, differentiate at z=0 the exact identity

    U(theta+z,t v_2+f(theta,t)w_2)
      =uhat(theta+z,t,f(theta,t)-f(theta+z,t)).

Only l<=j contributes to its jth derivative; finite Taylor's formula
therefore proves (F2.4) without any infinite-order closure assumption.
In particular

    B_2 K U=-f_theta h_1,
    B_2 K^2 U=-f_thetatheta h_1-2f_theta partial_theta h_1
                                      +f_theta^2 h_2.       (F2.5)

Here is the COMPLETE PDE closure of h_2. Put c=cos(alpha), s=sin(alpha),
X=c t-s(rho+f), A=(R-X)^(-2), B=(R-X)^(-1). The original physical U
satisfies

    U_XX+U_YY-B U_X+A U_thetatheta+k^2 U=0.

In (theta,t,rho) variables this is exactly

    (1+f_t^2+A f_theta^2) uhat_rhorho
      -2f_t uhat_trho-2A f_theta uhat_thetarho
      +uhat_tt+A uhat_thetatheta-B c uhat_t+k^2 uhat
      +[-f_tt+B(c f_t+s)-A f_thetatheta]uhat_rho=0.    (F2.6)

Evaluate coefficients A,B at rho=0 and set J=1+f_t^2+A f_theta^2>0.
Since all tangential derivatives of h_0 vanish,

    h_2=J^(-1){2f_t partial_t h_1+2A f_theta partial_theta h_1
           +[f_tt-B(c f_t+s)+A f_thetatheta]h_1}.      (F2.7)

Differentiating (F2.6) l times in rho determines h_(l+2) from the
already retained h_0,...,h_(l+1) and their tangential derivatives. The
coefficient of the new h_(l+2) is J>0. Thus any FIXED finite polynomial
P(K) has a genuine finite Cauchy formula with explicit PDE remainders;
no resonance inverse, formal seed deletion, or common convergence claim
is involved.

For either physical orientation choose sigma in {+1,-1} so that the
actual material-outward normal on this patch is

    nu=sigma [w_2^phys-f_t v_2^phys-(f_theta/(R-X))e_theta]/sqrt(J).

Then h_1=sigma q/sqrt(J), q=partial_nu U, and

    K dot nu=-sigma f_theta/sqrt(J),
    B_2 KU=(K dot nu)q.                                (F2.8)

This keeps the angular slope as well as the meridional slope. In
particular neither sqrt(1+f_t^2) nor a transverse-only normal may replace
sqrt(J). All calculations take place in the existing analytic germ;
the globally propagated quantity is the differential field P(K)U on G_j.
