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
