# Signed canonical transfer and exact first-wall straightening

Author max2, controlled round15. This is an UNVERIFIED continuation of
the whole rounds13--14 calculation, not an accepted intermediate premise.
The verified inputs are the complete recurrence in fact
9186596065d1c965 and the strict-cone formal classification in fact
c3b12ad171482057. No arbitrary-input complement inverse is used.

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
are carried from the continuing whole proof in round13
TWO_ACTUAL_BLOCKS.md (1)--(19). They are not presumed verified because
they have already appeared in a finding. All new conclusions below
remain part of that unverified whole calculation.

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

The complete round14 gap-six cosine row has five shifts -2r,-r,0,r,2r.
Its zero-shift scalar is

    Z_p=Gphys_p+8epsilon^2 p(p+7)/[zeta^2(p+6)]
         [r^2+4k^2/(kappa^2(p+1))-4b(p+2)],
    Gphys_p=-6a^2 b kappa^2 p^3+O(p^2).                (17)

Its complete nonzero shifts, not only their principal terms, are the
finite rational formulas in the continuing round14
COMPLETE_COSINE_ROW.md (C1)--(C4); those derive from the full ninth
residual (27)--(28) and eleven words of round13. Equation (16) adds
only the displayed scalar zero shift. It retains all four other
shifts and all g terms. Since

    3a^2 kappa^2 b p(p+7)(2p+9)
      =a^2 kappa^2 b(6p^3+69p^2+189p),                 (18)

the ENTIRE cubic scalar in (17) cancels exactly. This identifies a
specific signed coordinate cancellation of the term underlying the
round14 factorial absolute-path subfamily. It does not supply an
actual-field lower bound or a full analytic estimate.

The all-order formula (14), rather than removing a1 from the model,
is essential: higher rows retain the transformed PDE and every term
of the second wall (6). Uniform bounds for those rows and for the
complete two-component pure transfer remain to be proved.

## 5. A full first-wall solution operator with a signed integral estimate

The straight first wall permits a more useful all-order grouping than
termwise subtraction of diagonal traces. This section proves the
grouping and estimate internally. It is not a Cauchy-Kowalevsky black
box and not the projected two-wall inverse refuted by fact
f86e3c9327b099ee.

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
shifts, using (16)--(18) and the continuing round14 full-row coefficient
bound. For example, if B2 is its explicit coefficient-sum constant,
the second-row constant may be increased to

    B2star=B2+258 a^2 kappa^2 b,

since 69p^2+189p<=258(p+1)^2. Its complete origin-cone two-strip
positive majorant consequently has generating function

    exp{(q+1) int_0^z
               (C1+C2star t)/(1-3C1 t-3C2star t^2) dt},
    C2star=B2star/[3kappa^2 delta sqrt(b)],
    3(C1 z+C2star z^2)<1.                              (32)

Here C1 is the first-row constant from the full continuing calculation.
Multiplying the comparison recurrence by z^j gives
zU'=(C1z+C2star z^2)[(q+1)U+3zU'], which verifies (32).
This two-strip estimate now permits GENERAL a1, not only a1=0.
It is still not the full operator: the rows Bstar_(p+3h,p), h>=3,
and their signed interaction in (26)--(31) have no uniform bound here.
No conclusion about actual seed convergence or divergence follows.

## 7. Actual-input scope

MAIN_19_ACTUAL_ANALYTIC_SEED_INPUT.md was read in full as exposed
advice. Its original-boundary analytic theorem concerns an ALREADY
EXISTING field on its own analytic wall, under the exact analytic
model hypotheses. The accepted strict-cone extraction then bounds that
field's kernel coefficients. That necessity statement neither constructs
the canonical solutions of (26) analytically nor supplies (31) for
arbitrary normalized kernel inputs. No boundary-regularity theorem is
used as a premise of the internal proofs (6)--(31), and no claim is made
that general smooth CB walls are analytic. All original physical data,
both complete walls and all protected routes remain fixed.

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
