# R2A18 — uniform prescribed response on an independent Gevrey ball

execution_backend: PHAROS. Worker stage11r2a, 2026-10-22 UTC.
Status: AUTHOR_UNVERIFIED. This is one complete candidate, not a fact.
No gate is invoked. The frozen R16 and R17 objects remain unchanged.
The R16 verdict wrong/one critical/zero gaps is explicitly incorporated
by correcting the component-summed norm conversion in the internal
local proof. Its other conclusions are re-proved inside this object,
not adopted as a predecessor.

## Physical data fixed before the family

Fix k>0 and d in the real unit sphere in R3, and retain the sole incident
plane p(x)=exp(ik d·x), with coefficient exactly one. A legal CB material
is a nonempty bounded path-connected open set D in R3 with compact,
connected, embedded, one-sided C-infinity complete boundary Gamma_D
and connected own exterior G_D=R3\closure(D). Its actual total field
U_D=p+s_D solves (Delta+k²)U_D=0 on the whole G_D, U_D=0 on the whole
Gamma_D, and s_D is outgoing. The material normal nu_D points into G_D.
Write q_D=partial_nu_D U_D and use the full complex FF4 convention
s_D(r theta)=exp(ikr)F_D(theta)/(4 pi r)+O(r^-2).

Choose ONE finite legal D_* with an actual transverse zero of q_*,
lying on a protected real analytic patch. No analyticity is required
on the rest of its wall. Fact 710f3a7e2925744b supplies an example after
its construction parameters, including its positive mouth size, have
been fixed. Nothing below is uniform as those parameters degenerate.

Fix an analytic chart X_0:V -> Gamma_*, nested relatively compact real
patches V_out inside V_mid inside V, a closed support set S inside
V_out, and fixed positive collar, chart and support separations. Fix
the entire exterior truncation and its full outgoing sphere operator,
K_*=||B_*^-1|| for the complete weak inverse, and finite trace-lifting
and fixed-chart constants. These are full physical constants.

Fix a legal enclosing observer B separated from every permitted
deformation, with D_* compactly contained in B and connected shell.
Fix a real compact collar K of ALL of boundary B; a common enclosing
representation surface Gamma' inside B; and eta_o>0 such that the
entire compact O={x+iy:x in K, |y|<=eta_o} and an open enlargement O+
have positive source-to-entire-wall clearance and the principal
square-root branch for the free kernel. Fix sigma>0, the ENTIRE
Q_sigma={zeta in C3:zeta·zeta=1, |Im zeta|<=sigma}, its open enlargement,
and a finite analytic atlas with positive coordinate margins. Set

  ||v||_X = sup_O |v| + sup_(Q_sigma) |F_v|.                 (S1)

The dot in the complex quadric is bilinear. O and Q_sigma never depend
on a graph, profile, frequency, sign, or requested error. Holomorphic
extensions in this statement concern observers only.

## Independent input balls and exact physical-area transport

For v>=1, r>0, and a scalar function a on a real d-dimensional domain
define

  |a|_(v,r) = sum_alpha r^|alpha|/(|alpha|!)^v
                                      ||partial^alpha a||_infinity. (S2)

For vectors/matrices sum this norm over every scalar component/entry.
Every supported function has smooth zero extension. Fix 1<s<s_+,
rho>0, independently of all graphs. The base family is exactly

  B_delta={f real smooth on Gamma_*: supp f subset X_0(S),
                                |f composed X_0|_(s,rho;V)<=delta}. (S3)

The proof chooses delta>0 from these data alone. It is a full norm
ball, not an image of previous outputs. Let D_f be the actual normal
graph material, X_f(z)=X_0(z)+f(X_0(z))nu_*(X_0(z)). Use the actual
U_f, q_f, complete outgoing Dirichlet solver E_f, and complete outgoing
DtN Lambda_f=partial_nu_f E_f on the entire Gamma_f.

Before variable graphs, select nested reference real q-image disks
W compactly contained in W+ around zero and annuli

  0<a<a_0<a_1<b_1<b_0<b<radius(W),
  A={a<|w|<b}, A_0={a_0<|w|<b_0}, A_1={a_1<=|w|<=b_1}.    (S4)

Take the disks within one injective reference q_* chart and all
closures strictly inside the protected patch. They remain fixed.
The proof shrinks delta so Q_f(z)=(Re q_f(X_f(z)),Im q_f(X_f(z)))
has an actual inverse Z_f on W+, with a common positive singular-value
bound and common real Gevrey bounds. Put

  x_f(w)=X_f(Z_f(w)),
  mu_f(w)=sqrt(det(DX_f^T DX_f)(Z_f(w))) |det DZ_f(w)|.       (S5)

Thus q_f(x_f(w))=w_1+iw_2 and dS_f=mu_f(w)dw. Fix rho_r>0 and M>=0.
The independent profile ball is

  R_M={rhat real: supp rhat subset A_1,
          |rhat|_(s,rho_r;W+)<=M, integral mu_0 rhat dw=0}.  (S6)

For EVERY f and rhat in these two balls define the actual density by

  r_f(x_f(w))=mu_0(w)rhat(w)/mu_f(w),                       (S7)

and zero outside this annulus. Then integral_(Gamma_f) r_f dS_f=0
exactly. The reference weight mu_0 is fixed at f=0. No flat-area mean,
freely assigned conormal, or post hoc successful-response class is used.

## Claimed uniform physical theorem

There are a finite constant lambda>=1, a positive output width rho_+,
positive c and N_0, and finite C_1,C_2,C_3,C_G, depending only on the
independently fixed data above, with the following properties.
For every 0<alpha<1/2 and every requested eta>0 there is ONE
epsilon_*(alpha,eta)>0, independent of f, rhat, and sign, such that
every 0<epsilon<=epsilon_* admits the following explicit construction.

A single finite list of constant nonzero covectors kappa_j in the
real w plane is fixed for the WHOLE family. All doubled covectors and
all signed sums for distinct indices have a common positive lower
length. The real phases are phi_(f,j)=kappa_j·q_f in real coordinates,
exactly linear in w. There are supported real Gevrey-s amplitudes
a_(f,rhat,j)^tau, tau in {+1,-1}, with common bounds after division by
sqrt(lambda). Using the actual surface metric, they satisfy

  K_(f,rhat)^tau=sum_j (a_j^tau)^2 |grad phi_j|^-1
                                      (I-e_j tensor e_j),
  div_(Gamma_f)(K_(f,rhat)^tau J_f)=tau r_f,
  J_f=Im(conj(q_f)grad_(Gamma_f)q_f), e_j=grad phi_j/|grad phi_j|. (S8)

For integer N form the SINGLE real profile and its ENTIRE real
compensator

  h_N^tau=sum_j a_j^tau cos(N phi_j),
  g_N^tau=H_f(h_N^tau)^2
                +2h_N^tau Re[Lambda_f(q_f h_N^tau)/q_f],
  H_f=div_(Gamma_f)nu_f.                                  (S9)

Every supported quotient uses a fixed larger nonzero-q annulus and
zero extension; no division occurs at the actual zero. Put

  A=max(1,2/c), L=log(1/epsilon), N=ceil((A L)^s),
  t=sqrt(epsilon N), rho_(f,epsilon)^tau=t h_N^tau+t²g_N^tau/2. (S10)

For both signs, separately relative to the actual original U_f,
the resulting normal graph is a legal material D_(f,epsilon)^tau and

  ||(U_(D_(f,epsilon)^tau)-U_f)/epsilon
             -tau(i/4) E_f[r_f/conj(q_f)]||_X <= eta,       (S11)
  |rho_(f,epsilon)^tau composed X_f|_(s_+,rho_+;V)
                              <= C_G lambda epsilon^alpha. (S12)

The pulled scalar is zero outside its moving annular support in V;
the norm uses its entire smooth zero extension. The displacement
vector (rho nu_f) composed X_f obeys the same estimate after one
fixed recorded width loss and a fixed constant enlargement. The proof
also gives a normal graph over Gamma_* for the final body: if its
height is f_new, then |(f_new-f) composed X_0|_(s_+,rho_ref)
<=C_ref lambda epsilon^alpha at one COMMON rho_ref>0. The real
reparameterization and its inverse are included in that conclusion.

The full quantitative error before selecting epsilon_* is

  C_1 sqrt(lambda)epsilon^-1/2 N^1/2 exp(-c N^(1/s))
       + C_2 lambda/N + C_3 lambda^(3/2)epsilon^1/2 N^(13/2). (S13)

The common output width includes the actual q-chart inverse, both
chart compositions, all Gevrey cutoffs, the full nonhomogeneous DtN
loss, physical curvature and the annular reciprocal. The explicit
threshold contains a term with exponent s_+/(s_+-s). The complete
material, entire boundary, and own exterior remain connected; their
topology, fixed observation gaps, and a nearby actual transverse q-zero
are preserved. The actual zero can move even though the additional
graph vanishes near it. No favorable response sequence m_N is used.

For alpha<=0 the corresponding bound follows from any positive
alpha'<1/2, so every fixed real alpha<1/2 is covered.
The output is asserted at order s_+, not inside the original order-s
input ball. There is no claim of a same-order self-map, parameter
continuity through integer-frequency switches, control of an arbitrary
target, h-uniform seed cost, convergent iteration, second entire zero
wall, or original equal-FF4 counterpair. The target theorem of the
project remains open.
