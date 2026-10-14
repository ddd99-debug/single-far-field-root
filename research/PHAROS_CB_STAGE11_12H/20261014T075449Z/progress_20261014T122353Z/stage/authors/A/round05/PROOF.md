# Complete author proof and evaluated limitations

Execution backend: PHAROS. AUTHOR_UNVERIFIED. This is the proof of the
single statement in STATEMENT.md. Earlier A03/A04/A07 author manuscripts
are advice and notation sources, never accepted predecessors. The
calculations needed here are included below. No fact_submit is made.

## 1. Original sources, domains, and the Poisson operator

Use every definition and hypothesis in STATEMENT.md. Accepted
edce6d1507222d53(1), proof Sections 0 and 2, supplies smooth own-wall
densities, the complete source equation and its sign LS=-Id. Accepted
4cd51a75ed22d09d(6), proof Section 7, supplies compact H^1 relative
fields without identifying hidden fluids. In particular W_i are globally
bounded, continuous, piecewise smooth and locally H^1. Their sources
mu_i are finite compact surface measures with smooth complex densities.

The kernel P_t is nonnegative. Polar integration, with r=t v, gives
integral P_t=4/pi integral_0^infinity v^2/(1+v^2)^2 dv=1.
The last integral is pi/4 by v=tan(theta). Direct differentiation
gives (partial_t^2+Delta_x)P_t=0. The kernel and each fixed positive-t
derivative needed here are integrable. Its Fourier transform therefore
solves partial_t^2 hat P_t=|xi|^2 hat P_t, is bounded by one, and tends
to one as t decreases to zero, by the approximate-identity rescaling.
The unique bounded solution is

             hat P_t(xi)=exp(-t|xi|).                         (1.1)

This also proves the semigroup and the exact identity
P_t*p=exp(-kt)p, hence A_t p=p. There is no change of incident amplitude.

Convolution of P_t with a bounded field is absolute. Its convolution
with the compact measure mu_i is smooth and, off a fixed large ball,
has derivatives bounded by C_l t exp(kt)(1+|x|)^(-4-l) after applying
A_t. The potential S(A_t mu_i) is absolute: its density is bounded
locally and O(|x|^-4) at infinity, while |Phi_k|=1/(4pi|x|).
Fubini in S P_t mu_i=P_t S mu_i is justified by replacing the compact
density by its total variation and Phi_k by the Newton kernel. For a
fixed source point y the resulting convolution is bounded by

      (P_t*N_0)(x-y)=arctan(|x-y|/t)/(2pi^2|x-y|),          (1.2)

including its finite value at zero. To verify (1.2), polar Fourier
inversion of exp(-t|xi|)/|xi|^2 gives
(2pi^2r)^(-1) integral_0^infinity exp(-t rho)sin(r rho)/rho d rho.
Differentiation in r gives t/(t^2+r^2); the integral at r=0 is zero.
This proves the arctangent formula directly.

Distributional derivatives commute with these convolutions, either
by testing against compact smooth functions and applying Fubini, or
by the integrable differentiated kernels. Consequently

    A_t W_i=p-S(A_t mu_i),       L(A_t W_i)=A_t mu_i.        (1.3)

Nothing in (1.3) makes the smoothed source compact or sets it to zero
in material. No physical PDE is continued through material.

## 2. Radiation and every original fluid and wall trace

It is useful to prove the precise radiation statement rather than
inherit it from a compact-source theorem whose hypothesis has changed.
Let Q_t=P_t*Phi_k. The elementary sphere integral gives
Im Phi_k=(k/(16pi^2))integral_S2 exp(ik omega.x)d omega.
Equation (1.1) implies that A_t Im Phi_k=Im Phi_k. Thus

          A_t Phi_k=Phi_k+mathcal R_t

with mathcal R_t real and radial. Its explicit expression, for r>0, is

 mathcal R_t(r)=-exp(kt)/(k r)
                  integral_r^infinity sin(k(s-r))s P_t(s)ds.   (2.1)

Here is a check fixing BOTH homogeneous radial constants. Write
y(r)=r mathcal R_t(r). The equation away from zero is
y''+k^2y=-exp(kt)rP_t(r), which the right side of (2.1) satisfies.
Since A_t Phi_k is finite at zero, y(0)=-1/(4pi). Equation (1.1)
evaluated at |xi|=k says
integral_0^infinity sP_t(s)sin(ks)ds=k exp(-kt)/(4pi),
which gives that same value from (2.1). Moreover
y'(0)=exp(kt)integral_0^infinity sP_t(s)cos(ks)ds,
on both sides: for the convolution this is its real value at zero,
and for (2.1) it follows by differentiation. The scalar ODE and these
two initial values prove (2.1), with no outgoing assumption on Q_t.

For f(s)=sP_t(s), repeated integration by parts in the sine integral
in (2.1) bounds it and its r derivatives by C_l t r^(-3-l) for large
r and 0<t<=1. The boundary term is f(r)/k and the next terms use
integrable derivatives of f. Thus mathcal R_t=O(t r^-4),
grad mathcal R_t=O(t r^-5), with exp(kt) absorbed in the constant.
After convolution with any original compact mu_i,

 A_t W_i-W_i=-mathcal R_t*mu_i=O(t|x|^-4),
 grad(A_t W_i-W_i)=O(t|x|^-5).                              (2.2)

At infinity W_i=U_i. It follows that A_t W_i-p is outgoing and has
the same complete FF4 far field as s_i. This is an inhomogeneous
outgoing mathematical field; no exterior-homogeneity statement is
being smuggled into (2.2).

For explicit domain accounting, put
Hhid=(G_1 intersect G_2) minus closure(E),
M_1=D_2 intersect G_1, M_2=D_1 intersect G_2.
Let U_i^R=Re(exp(-i phi)U_i), U_i^I=Im(exp(-i phi)U_i), with
their common E restrictions denoted U^R,U^I. Up to null walls,

 R=1_M1 U_1^R-1_M2 U_2^R+1_Hhid(U_1^R-U_2^R),
 Z=(1-lambda)1_E U^I+1_M1 U_1^I-lambda 1_M2 U_2^I
                              +1_Hhid(U_1^I-lambda U_2^I).   (2.3)

A_t is applied to the ENTIRE right side of each line. In particular
R_t=A_t R has its full tail on E, on both materials, and at infinity.
Its values need not vanish on E. The unbounded E term of Z is
retained, especially when lambda=-1; it is absolutely convolvable
because the original fields are bounded and P_t is integrable.

For either i and either original wall Gamma_j its complete trace is

 (A_t W_i)|Gamma_j=p|Gamma_j-S(A_t mu_i)|Gamma_j
               =exp(kt) integral_Gi P_t(x-y)U_i(y)dy, x in Gamma_j.
                                                                  (2.4)

These are ordinary smooth traces. They are not assigned zero even
when i=j. Both own-fluid values and all induced cross traces in (2.4)
are preserved. No equality of full own-exterior response maps is used.

## 3. Full Green comparison before localization

Set H_h=S_R(h sigma_I) for h=a,b and K_t[h]=[A_t,h]sigma_R.
Since A_t sigma_R=LR_t, the product rule applied AFTER (1.3) is

 A_t(h sigma_R)=h LR_t+K_t[h]
                    =L(hR_t)-C_hR_t+K_t[h].               (3.1)

This differs from smoothing four arbitrary independent columns.
Here the original R_t, its complete source and its complete traces
appear in the same identity. The commutator is explicitly

 K_t[h](x)=exp(kt) sum_i s_i integral_Gamma_i
                P_t(x-y)(h(y)-h(x))a_i(y)dS_y,
                 (s_1,s_2)=(1,-1).                       (3.2)

Let B_t^H be the skew with kernel S_R P_t. Symmetry of P_t and (3.1)
give

 B_t^H=exp(-kt){<L(aR_t),H_b>-<L(bR_t),H_a>
                  -<C_aR_t,H_b>+<C_bR_t,H_a>
                       +<K_t[a],H_b>-<K_t[b],H_a>}.

The first two terms are exactly

             -<ab R_t,sigma_I>+<ba R_t,sigma_I>=0.         (3.3)

They are the COMPLETE original-wall smoothing traces. Their equality,
not a zero-trace assertion, is the reason for their cancellation.
The operator C_h is formally skew-adjoint on real volume pairings.
Hence

 B_t^H=exp(-kt)(V_t+C_t),
 V_t=integral_R3 R_t(C_aH_b-C_bH_a),
 C_t=integral_R3(K_t[a]H_b-K_t[b]H_a).                     (3.4)

The first integrand is supported where weights or their derivatives
are supported. The SECOND integral is not so restricted. Outside
supp(a) union supp(b) it is exactly

       integral [A_t(f_a)H_b-A_t(f_b)H_a].                (3.5)

All integrations by parts in (3.3) have compact factors aR_t,bR_t.
Thus no unproved outer-boundary cancellation is required. The volume
integrals in (3.4) are defined: H_h is locally H^1 as a single layer
with compact H^-1 source, R_t is smooth, and (3.2) has an O(|x|^-4)
tail multiplying an O(|x|^-1) potential. This is absolutely integrable
at infinity. Colliding surface delta distributions are never multiplied.

For a second check, smooth the WHOLE imaginary source before weighting
as well. Let sigma_A^lambda=a_1 delta_Gamma1-lambda a_2 delta_Gamma2,
p_I=Im(exp(-i phi)p), Z_t=A_t Z, and S_I=(Im Phi_k)*.
Taking real and imaginary parts of the original complex source identity
gives

 S_R sigma_I=(1-lambda)p_I-Z-S_I sigma_A^lambda.

Every Fourier component of S_I sigma_A^lambda has |xi|=k, so (1.1)
fixes this entire function under A_t. Therefore

 S_R P_t(h sigma_I)=exp(-kt){
 h[(1-lambda)p_I-Z_t-S_I sigma_A^lambda]
       +[S_R,h]A_t sigma_I+S_R[A_t,h]sigma_I}.             (3.6)

The last two terms retain both product commutators; normalized ones
satisfy [A_t,h]=exp(kt)[P_t,h]. In the desired skew the three h terms
on the first line multiply the same ab sigma_R and cancel exactly.
For lambda=-1 they include 2p_I and the complete sum source. They
are not first dropped as zero or outgoing. Equations (3.2) and (3.6)
display the commutators in both actual phase slots. The calculation
uses the original plane and original full F through S_I, not extra
incident measurements.

Writing mathcal E_t=N_t-S_R P_t, the target comparison is exactly

 B_epsilon^(1/t)=exp(-kt)(V_t+C_t)+D_t^skew,
 D_t^skew=<f_a,mathcal E_t g_b>-<f_b,mathcal E_t g_a>.       (3.7)

The rest of the first comparison evaluates EVERY term in this equality
at its combined log scale, not a positive source norm.

## 4. Actual finite-width source moments and the finite kernel correction

The complete first odd section and normal calculation in
ca96da6a801f83a9, proof SOURCE_CURRENT_TEST (S2), give for a phase
of origin j with leading amplitude gamma_j h_j

 q_1[j]=gamma_j j h_j t^(j-1)
                  {1+[x/2-(j+1)e_g]t}+O(t^(j+1)),
 q_2[j]=-gamma_j j sigma_j h_j t^(j-1)
                  {1+[y/2+(j+1)a_g]t}+O(t^(j+1)),
 dS_1=(1-xt+O(t^2))dsdt, dS_2=(1-yt+O(t^2))dsdt.        (4.1)

Here gamma_n=alpha and gamma_m=beta. To see the signs directly,
the normal numerators are e_2-2a_g t e_1-tau t T+O(t^2) and
e_1+2e_g t e_2+tau t T+O(t^2). Apply them to the full leading
and first odd gauged sections h_j H_j and
-j h_j[a_g C_(j+1)+e_g H_(j+1)], and multiply by the real
gauge factors 1+xt/2 and 1+yt/2. The derivative of the gauge
multiplies the zero wall trace. This proves every term in (4.1).

Put c_1j=-x/2-(j+1)e_g, c_2j=-y/2+(j+1)a_g,
c_R=c_1n+sigma_n c_2n, c_I=c_1m-sigma_n c_2m,
V_R=e_1+sigma_n e_2, V_I=e_1-sigma_n e_2. For h=A,B
define curve distributions

 <L_R^h,v>=integral c_n h[c_R v(gamma)+V_R.grad v(gamma)]ds,
 <L_I^h,v>=integral c_m h[c_I v(gamma)+V_I.grad v(gamma)]ds.

The actual tube sources satisfy, fiberwise and with one longitudinal
derivative,

 f_h=epsilon^(n+1)L_R^h+E_R^h,
 g_h=epsilon^(m+1)L_I^h+E_I^h,
 |<E_j^h,v>|<=C epsilon^(j+3)||v||_(C^3), j=n,m.          (4.2)

In this section f_h means chi(r/epsilon)h(s)sigma_R and likewise
g_h. The leading signed t^(j-1) is odd. The first nonzero moment
has one further transverse power and is epsilon^(j+1)M_j.
Expansion of density, Jacobian and test through two transverse
powers cancels the next odd moment; the order-three remainder has
size epsilon^(j+3). On the actual graph r=|t|(1+O(t^2)). Its first
cutoff correction is even after t=epsilon v, and its next odd
correction has an extra epsilon. The same expansion differentiates
once in s, because r_s/epsilon=O(epsilon^2) on the cutoff support.
This proves (4.2) with actual higher coefficients retained, including
when the real phase has later origins below m.

The exact kernel difference in (3.7) is

 mathcal E_t=P_t*D_k,
        D_k(x)=(1-cos(k|x|))/(4pi|x|).                     (4.3)

D_k is globally bounded and Lipschitz. Therefore mathcal E_t and
its first derivatives have bounds independent of 0<t<=1. On every
fixed compact spatial set, for l>=2,

       |partial^l mathcal E_t(x)|
                       <=C_l[1+(|x|+t)^(1-l)].           (4.4)

For completeness these differentiated bounds do not assume ordinary
integrability of high derivatives of D_k at zero. Its Fourier
multiplier is -k^2/[|xi|^2(|xi|^2-k^2)] with the real principal value.
Split at a smooth fixed cutoff above 2k+1. The compact-frequency part
has uniformly bounded spatial derivatives: near k subtract the smooth
radial numerator in the principal value, and near zero |xi|^-2 is
locally integrable in three dimensions. On a dyadic annulus |xi|~M,
the high multiplier has order -4. After l spatial derivatives and
J integrations by parts in xi its inverse-transform contribution is
bounded by

 C_(l,J) M^(l-1) exp(-tM/2)(1+M|x|)^(-J).

Derivatives of exp(-t|xi|) contribute polynomial powers of tM,
absorbed by exp(-tM/2). Summation over M>=1, with J>l+3,
gives (4.4). The l=0,1 bounds were already supplied by convolution
of the bounded Lipschitz kernel. This proves the needed bounds.

Apply (4.2) twice and include the exact scalar skew
Delta_AB(s,s')=A(s)B(s')-B(s)A(s'). Near the diagonal it is
O(|s-s'|). For the leading curve moments the strongest derivative
is of order two; its bound (|s-s'|+t)^(-1) is integrable after this
skew. One order-three source error needs at most four derivatives,
and two such errors at most six. Their integrated contributions are
bounded by

 C epsilon^(N+4) integral_0^h0 h(h+t)^(-3)dh
       +C epsilon^(N+6) integral_0^h0 h(h+t)^(-5)dh
 <=C epsilon^(N+4)t^-1+C epsilon^(N+6)t^-3.

Separated parts have uniformly smooth kernels. At t=epsilon/c_*
these errors are O(epsilon^(N+3)), while the leading curve term is
O(epsilon^(N+2)). Hence

                    D_t^skew=O(epsilon^(N+2)).            (4.5)

This pays the full real-frequency kernel correction, not merely its
radiating part or a selected angular sector.

## 5. Exact cancellation of the full smoothed response

Expand only the COMMUTATOR in (3.4), keeping its whole volume support:

 C_t=C_t^loc-integral LR_t(aH_b-bH_a),
 C_t^loc=integral[A_t(f_a)H_b-A_t(f_b)H_a].                (5.1)

The second integrand has a compact weight. Distributional Green gives
integral LR_t(aH_b-bH_a)=integral R_t L(aH_b-bH_a)=V_t,
because the two ab sigma_I terms cancel as in (3.3). Thus C_t=C_t^loc-V_t
EXACTLY. Every material-filled, hidden-fluid and common-fluid term
in (2.3), including the loss of equality on E after smoothing,
occurs in both copies of V_t and cancels with the displayed sign.
This is where a putative absorption into the smoothed bulk term fails.
It is not an estimate saying either V_t or C_t is small individually.

The surviving term is the explicit whole physical-source integral

 C_t^loc=exp(kt) sum_(i,j=1,2) s_i t_j
  integral_Gamma_i integral_Gamma_j
   chi(r_x/epsilon)chi(r_y/epsilon)Delta_AB(s_x,s_y)
                a_i(x)b_j(y) Q_t^R(x-y)dS_y dS_x,
 Q_t^R=P_t*Re Phi_k, (s_1,s_2)=(1,-1), (t_1,t_2)=(1,-lambda).
                                                                  (5.2)

The coordinates s_x,s_y in this formula are needed only on the
weighted tube. Formula (5.2) is obtained by absolute Fubini; it
contains all four wall blocks. No source column is free to vary.

For clarity the outside-tail accounting can be made quantitative.
Outside any fixed small tube of radius r_0 around the loop, (4.2)
applied to the smooth Poisson and layer kernels yields

 |A_t(f_h)(x)|<=C t epsilon^(n+1)(1+|x|)^-4,
 |H_h(x)|<=C epsilon^(m+1)(1+|x|)^-1.

Consequently (3.5) outside that FIXED tube is
O(t epsilon^(N+2)). The annulus between the shrinking support and
this fixed tube is retained in (5.1)--(5.2); no fixed-tube estimate
is misapplied to that annulus. Its entire contribution, together
with the inner volume and trace terms, is evaluated next. This
specifies rather than hides the outside-tube remainder.

## 6. The complete logarithmic evaluation

Let K_t(r)=arctan(r/t)/(2pi^2 r), the kernel of N_t. For every l>=0
its differentiated kernel satisfies

       |partial^l K_t(x)|<=C_l(|x|+t)^(-l-1).             (6.1)

At |x|<=t this follows from the absolutely convergent Fourier
integral and scaling; at |x|>=t it follows by differentiating the
arctangent expression. In (4.2) the transverse interpolation
points have distance+t bounded below by c(|s-s'|+t) when
epsilon<=c_*t, for a fixed small c_*.

One source remainder and one leading distribution require four
kernel derivatives; two remainders require six. To retain the
correct epsilon scale use midpoint coordinates v=(s+s')/2,h=s'-s.
The EXACT weight skew is odd in h. Freeze at v the transverse
profiles, frames and amplitudes while retaining the two centers
gamma(v)-hT(v)/2 and gamma(v)+hT(v)/2. Every radial-kernel
transverse derivative in an integral Taylor remainder is then even
in h. The frozen term integrates to zero. Unfreezing coefficients
and frames costs O(|h|). The chord error is O(h^2); a transverse
position error is O(epsilon|h|). One further kernel derivative
therefore also costs at most O(|h|) relative to (6.1), since
epsilon<=c_*t. The additional weight skew supplies another |h|.
The complete error is bounded by

 C epsilon^(N+4) integral_R h^2(|h|+t)^(-5)dh
 +C epsilon^(N+6) integral_R h^2(|h|+t)^(-7)dh
 =O(epsilon^(N+4)t^-2+epsilon^(N+6)t^-4).                 (6.2)

This argument applies fiberwise to the integral Taylor remainders,
including the longitudinal derivative bound in (4.2). Away from a
fixed diagonal neighborhood, all kernels are smooth and the same
epsilon factors apply. Thus it remains to evaluate the full leading
curve pairing, not only its diagonal wall part.

The geometry gives

 V_R.V_I=0, V_R.V_I'=2sigma_n tau,
 Delta_AB(s,s+h)=h Omega(s)+O(h^2),
 V_R(s).(gamma(s)-gamma(s+h))=O(h^2),
 V_I(s+h).(gamma(s)-gamma(s+h))=O(h^2).

For A_t^rad(r)=-K_t'(r)/r and e=(x-y)/|x-y|,

 partial_(x,V)partial_(y,W)K_t(x-y)
 =A_t^rad(r)V.W-[K_t''(r)-K_t'(r)/r](V.e)(W.e).          (6.3)

Only the first term can give a logarithm, and its complete singular
coefficient is

 2sigma_n integral c_n c_m tau Omega ds
                  integral_(-h0)^h0 h^2 A_t^rad(|h|)dh.

Indeed scalar-scalar and scalar-dipole pieces are integrable after
the skew; the normal projection in the second term of (6.3) is
O(h^2), again making it integrable. All O(h^3) errors in the first
term have a uniformly bounded integral. The same estimates hold
inside |h|<=t by scaling, and an embedded compact curve has positive
separation off the fixed diagonal neighborhood. Finally,

 integral_0^h0 h^2 A_t^rad(h)dh
       =-h0 K_t(h0)+integral_0^h0 K_t(h)dh
       =(1/(4pi))log(1/t)+O(1).                           (6.4)

The interval h<=t has bounded rescaled integral, while for h>=t,
K_t(h)=1/(4pi h)+O(t/h^2). Combining (6.2)--(6.4), at
t=epsilon/c_* (decreasing the same fixed c_* if needed), proves

 B_epsilon^(1/t)=epsilon^(N+2)ell_AB log(1/epsilon)
                                          +O(epsilon^(N+2)). (6.5)

By (4.5), exactly the same log appears in exp(-kt)C_t^loc.
Equations (5.1) and (6.5) evaluate the FULL trace/tail/commutator
combination exp(-kt)(V_t+C_t), without suppressing terms that may
be larger before their exact cancellation.

Here is its allocation to the complete physical wall blocks. Their
leading dipoles, INCLUDING signs, are

 real slot: (c_n e_1,c_n sigma_n e_2),
 imaginary slot: (c_m e_1,-c_m sigma_n e_2).

Each cross block in midpoint coordinates has signed scalar product
sigma_n tau h+O(h^2); its log coefficient is
(sigma_n/(2pi))integral c_n c_m tau Omega. The two add.
The two same-wall blocks have opposite constant products. Their
possible logarithmic amplitude term is respectively plus and minus
(1/(4pi))integral Omega(c_n c_m'-c_n'c_m), so they cancel.
All their other terms were bounded in (6.3). These explicit cross
blocks of (5.2) are the physical source terms carrying the surviving
logarithm. For lambda=-1 the imaginary column is the SUM; deleting
its extra wall-2 contribution changes these dipoles and the answer.

## 7. Connection to the original skew and the primitive

One must also pay the unsmoothed complement. Split the original
double source integral into longitudinal separations |h|<=Cepsilon,
Cepsilon<|h|<h0, and the separated complement. The kernel S_R-N_0
has size O(|x-y|) near zero and derivative bounds C_l|x-y|^(1-l).
In the near region rescale both transverse variables and h by epsilon;
the total source factors are epsilon^N, longitudinal measure costs
epsilon, the skew epsilon and this kernel difference epsilon.
Its contribution is O(epsilon^(N+3)). In the middle region the two
leading moments use at most two derivatives, giving an integrable
bound after the skew. Single and double source remainders give
O(epsilon^(N+4)int_epsilon^h0 h^-2 dh) and
O(epsilon^(N+6)int_epsilon^h0 h^-4 dh), both O(epsilon^(N+3)).
The separated region costs O(epsilon^(N+2)). Therefore the complete
replacement of S_R by N_0 costs O(epsilon^(N+2)).

For the Newton kernel itself the middle region has the same
coefficient ell_AB log(1/epsilon) by (6.3). The remainder kernels
require the same midpoint parity subtraction as (6.2): their bounds
are epsilon^(N+4)|h|^-3 and epsilon^(N+6)|h|^-5, integrals of size
O(epsilon^(N+2)). In the near rescaled region the naive leading
epsilon^(N+1) term is odd in h and integrates to zero. The first
geometry/amplitude correction has one further epsilon. At same-wall
points its singular majorant is 1/sqrt(z^2+(v-v')^2), and at cross-wall
points it is 1/sqrt(z^2+v^2+v'^2); both are locally integrable in
the corresponding two or three variables. Smooth original charts
perturb these distances by a bounded small relative error. Hence
the whole near region is O(epsilon^(N+2)). This proves

 B_epsilon=epsilon^(N+2)ell_AB log(1/epsilon)+O(epsilon^(N+2)),
 B_epsilon-B_epsilon^(1/t)=O(epsilon^(N+2)).                (7.1)

For A=c I_R,B=c J_nm, all primitives defined in Appendix A,
c=(h_n h_m|tau|)^(-1/2). Differentiation gives
Omega=c^2(I_R J_nm'-J_nm I_R'); terms involving c' cancel.
Since the based primitives are periodic, integration by parts gives

 integral h_n h_m tau Omega=-2 sign(tau)integral I_R' J_nm
                         =-2 sign(tau)p_nm.              (7.2)

This proves the stated coefficient of p_nm without division by a
primitive or a possibly vanishing source. If the selected weights
are proportional, the exact skew is already zero for every kernel.
Neither (1.3) nor the full Green comparison supplies another row:
its putative new smoothed work is cancelled by the explicitly kept
unweighted-source part of its own product commutator. This does not
say an independently derived source bound is false.

The following sections execute the distinct ORIGINAL-field test
required after this evaluated smoothing limitation. It is the radial
Euler Green test; the previously recorded unweighted phase-current
or fixed-direction current test is not presented as a new constraint.
