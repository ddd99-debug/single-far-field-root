# Third-order curved-incidence construction with all shell resonances resolved

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New bounded third-order result. All frozen first/second-order fields,
velocities and files are unchanged. No native verdict is a premise.

## 1. Fixed lower-order data and exact conclusion

Use k=1, d=e_z, the first two positive j_1 zeros a<b, and

    Psi(theta)=theta_x+i theta_y, t=theta_z,
    U_0(x)=j_1(r)Psi(theta), p(x)=exp(ix_z),
    kappa_R=j_1'(R), tau=y_1(b)/y_1(a), R=a,b.

Fix precisely the canonical first-order field W_p=p+V_p and real
velocities f_R. Fix also g_R, the entire v_2, and the common total
second coefficient Z=v_2+Z^s constructed in the frozen
curved_incident_test/PROOF.md, including its choice of zero regular
l=1 coefficient. Put W=W_p-U_0. Their exact whole-boundary identities are

    W_R+kappa_R Psi f_R=0,
    Z_R+f_R W_R'+kappa_R Psi(g_R-f_R^2/R)=0.             (1.1)

Primes denote radial derivatives evaluated at the base radius, and
the coefficients of epsilon^j, rather than raw j-th derivatives,
are used throughout.

There exist real analytic real third graph coefficients h_a,h_b
and an entire Helmholtz incident v_3, holomorphic on all of C^3,
such that the genuine obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R
                              +epsilon^2 g_R+epsilon^3 h_R} (1.2)

under the common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p
                                +epsilon^2 v_2+epsilon^3 v_3 (1.3)

have full complex scattered far-field difference O(epsilon^4) in
every fixed C^m(S^2) norm as real epsilon tends to zero. The first
and second coefficients in (1.1) are held fixed, not reselected.
The common third field is T=v_3+T^s with T^s outgoing and smooth
on r>=a. We assert an entire incident class, not bounded illumination
or a finite-measure Herglotz representation.

This is a local finite-order statement. The plane coefficient in
(1.3) is epsilon. No convergence of an all-order scheme, control
at epsilon=1, or exact original fixed-plane data equality is asserted.

## 2. The full third-order boundary Taylor equation

The l=1 radial equation is

    j_1''+(2/r)j_1'+(1-2/r^2)j_1=0.

At either root it gives

    j_1''(R)=-2kappa_R/R,
    j_1'''(R)=(8/R^2-1)kappa_R.                         (2.1)

The second identity follows by differentiating the displayed ODE:
j_1'''+(2/r)j_1''+(1-4/r^2)j_1'+4j_1/r^3=0.

Substitute the actual radial displacement
d=epsilon f_R+epsilon^2 g_R+epsilon^3 h_R into
U_0(R+d)+epsilon W(R+d)+epsilon^2 Z(R+d)+epsilon^3 T(R+d).
The coefficients of degrees zero, one and two vanish by (1.1).
The complete coefficient of degree three is

    T_R+f_R Z_R'+g_R W_R'+(f_R^2/2)W_R''
                  +f_R g_R U_0''(R)+(f_R^3/6)U_0'''(R)
                  +h_R U_0'(R).

Therefore define

    Q_R^(3)=f_R Z_R'+g_R W_R'+(f_R^2/2)W_R'',
    c_R=(8/R^2-1)/6,
    eta_R=h_R-2f_R g_R/R+c_R f_R^3.                    (2.2)

The exact required third boundary equation is

    T_R+Q_R^(3)+kappa_R Psi eta_R=0.                    (2.3)

No term in this load is omitted. In particular W is the actual
interpolation derivative W_p-U_0. Since g_R already has the frozen
second-order interpolation correction, no new unrecorded shift of
g_R is made here. Once real eta_R is chosen, the real third graph
coefficient is

    h_R=eta_R+2f_R g_R/R-c_R f_R^3.                    (2.4)

## 3. A legitimate moving-surface flux calculation

The use of a moving shell requires actual fields on a collar inside
r=a, not an assumed continuation of an arbitrary smooth outgoing
field. That extension follows here from the established coefficient
bounds.

The canonical X_l,Y_l obey |X_l|+|Y_l|<=C A^l/l!. The outgoing
coefficients X_l/h_l(a), Y_l/h_l(a), with the fixed polynomial
normalization factors for their azimuthal orders, are consequently
bounded by C A_1^l/(l!)^2. Indeed
|h_l(a)|>=(2l-1)!! a^(-l-1) and (2l-1)!!>=l!.
The frozen Z^s has the same A2 coefficient bound. For any fixed
0<r_0<M,

    |h_l(r)|<=(2l-1)!! r^(-l-1)exp(r^2/(l+1)),
                                        r_0<=r<=M.     (3.1)

Its fixed radial derivative recurrences and angular derivative
bounds then make the outgoing series converge with all derivatives
on this whole compact annulus. Thus W and Z solve Helmholtz on
R^3 minus the origin, and in particular on a fixed collar containing
both slightly inward and outward deformations of the two spheres.
The incident parts are entire. This extension uses the actual A1/A2
data and is not a general assertion about smooth scattering fields.

Consider the finite polynomial of genuine Helmholtz fields

    P_epsilon=U_0+epsilon W+epsilon^2 Z.

For each real epsilon it solves Helmholtz on that fixed collar.
Use the quadratic surfaces

    Gamma_R(epsilon): r=R+epsilon f_R+epsilon^2 g_R.

Their shell is contained in the collar and remains smooth and nested
for sufficiently small epsilon. Taylor expansion and (1.1) give,
uniformly in theta with all fixed derivatives,

    P_epsilon|Gamma_R
       =epsilon^3 B_R+O(epsilon^4),
    B_R=Q_R^(3)+kappa_R Psi[-2f_R g_R/R+c_R f_R^3].     (3.2)

Let nu_R(epsilon) be the outward normal of the ball enclosed by
Gamma_R, on both the inner and outer surface. The real graph geometry
and the smooth field imply

    nu_R(epsilon)=theta+O(epsilon),
    dS_R(epsilon)=[R^2+O(epsilon)]dOmega,
    partial_(nu_R(epsilon))P_epsilon
                       =kappa_R Psi+O(epsilon).        (3.3)

Here the base angular gradient of U_0 vanishes because j_1(R)=0.
No area or normal correction of lower order is suppressed: the
first nonzero boundary trace is order epsilon^3, so each O(epsilon)
correction in (3.3) first contributes at order epsilon^4.

The current J_epsilon=Im(bar(P_epsilon)grad P_epsilon) has divergence
zero, since the field solves Helmholtz with real wavenumber.
The divergence theorem on the actual moving shell gives equality of
the fluxes with the two outward-from-the-ball normals. Equations
(3.2)--(3.3) give the complete leading flux

    int_Gamma_R J_epsilon.nu_R dS
       =-epsilon^3 R^2 kappa_R
                          Im int bar(Psi)Q_R^(3)dOmega
                                      +O(epsilon^4).   (3.4)

The real multiple of kappa_R Psi in B_R contributes no imaginary
part. Comparing the two fluxes and dividing by epsilon^3 proves

    b^2 kappa_b Im int bar(Psi)Q_b^(3)dOmega
       =a^2 kappa_a Im int bar(Psi)Q_a^(3)dOmega.        (3.5)

This is the true third-order compatibility identity. It is derived
from a finite exact Helmholtz field and the actual moving surfaces;
no unconstructed infinite expansion is used.

## 4. All three complex l=1 equations, including m=0

The Wronskian at a j_1 zero gives

    y_1(R)=-1/(R^2 kappa_R),
    tau=a^2 kappa_a/(b^2 kappa_b).                     (4.1)

Write the whole degree-one projection as

    P_1(Q_b^(3)-tau Q_a^(3))
          =delta_+ Psi+delta_- bar(Psi)+delta_0 t.       (4.2)

Unlike the second-order load, a nonzero m=0 coefficient is permitted
here. The norms are ||Psi||^2=||bar(Psi)||^2=8pi/3 and
||t||^2=4pi/3. Each delta is the corresponding complex orthogonal
projection coefficient. Equation (3.5) implies Im delta_+=0.

The image of the real map eta -> P_1(Psi eta) is exactly the real
hyperplane of degree-one fields whose Psi coefficient is real.
Necessity follows from int bar(Psi)Psi eta=int|Psi|^2 eta in R.
For sufficiency, the exact projections are

    P_1(Psi)=Psi,
    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi),
    P_1(Psi^3)=0,
    P_1(Psi t bar(Psi))=(2/5)t,
    P_1(Psi t Psi)=0.                                  (4.3)

The second coefficient is
int(1-t^2)^2/int(1-t^2)=4/5. For the fourth, the only possible
degree-one order is zero, and the coefficient is
int t^2(1-t^2)/int t^2=2/5. The two zero projections have
azimuthal orders three and two. These computations identify the
full real rank five, not only an axial subspace.

In particular choose real polynomial functions

    eta_b=0,
    eta_a=(1/(tau kappa_a)){
       delta_+
       +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
       +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi]}.     (4.4)

Their reality uses precisely Im delta_+=0. Equations (4.2)--(4.4)
give P_1(tau kappa_a Psi eta_a)=P_1(Q_b^(3)-tau Q_a^(3)).
Thus for the target traces

    F_R^(3)=-Q_R^(3)-kappa_R Psi eta_R                  (4.5)

we have

    P_1 F_b^(3)=tau P_1 F_a^(3).                       (4.6)

This resolves every complex l=1 resonance, including both real
components of the possibly nonzero m=0 coefficient. All real
corrections are global sphere polynomials; no division by a
vanishing Psi is used. Equation (2.4) now defines the real analytic
third graph functions h_R.

## 5. The whole third load retains the factorial estimate

We verify the required regularity quantitatively instead of assuming
that arbitrary smooth shell data produce an entire incident field.
For a finite set of azimuthal orders, a field of the form

    sum_m exp(im phi)(1-t^2)^(|m|/2) F_m(t),             (5.1)

with each F_m entire of finite exponential type, has spherical
coefficients bounded by C A^l/l!. The proof is the same direct
Taylor/orthogonality estimate: truncate F_m through degree l-|m|-1,
which yields no degree-l projection, and bound the entire Taylor
remainder on [-1,1] by C A^l/l!. Conversely, A1 spherical coefficients
with finitely many fixed azimuthal orders give such entire amplitudes
by the finite associated-Legendre formula and its polynomial
normalization factors. Finite products preserve (5.1): opposite
azimuthal signs add an integer power of 1-t^2, and entire finite-type
amplitudes are closed under finite products.

The fields W_p and every fixed radial derivative at a or b have this
property by the canonical A1 bound. Subtracting U_0 adds only degree
one. The frozen Z has radial coefficients alpha_lm j_l+beta_lm y_l,
where |alpha_lm|<=C A^l and |beta_lm|<=C A^l/(l!)^2, and its azimuthal
orders are -1,1,3. At a fixed positive R the regular Bessel bound,
the irregular bound (3.1), and the fixed derivative recurrences give
A1 spherical coefficients for Z and each fixed radial derivative.
Therefore they too satisfy (5.1).

The frozen f has orders -1,1. The frozen second correction is
g=h^(2)+f+f^2/R, where h^(2) is the real degree-zero/two polynomial
in the previous construction. Hence g has orders in {-2,-1,0,1,2}
and satisfies (5.1). It follows from the exact load (2.2) that

    |Q_(R,lm)^(3)|<=C B^l/l!, and |m|<=4.               (5.2)

For specificity the union of possible orders is {-2,-1,0,1,2,3,4}:
f Z' has -2,0,2,4; the g W' and f^2 W'' terms fill the indicated
remaining orders. No claim that the m=0 load vanishes is made.
Adding the finite polynomial in (4.5) preserves (5.2).

## 6. Entire v_3 and genuine outgoing common third field

Let F_(R,lm)^(3) be the orthonormal harmonic coefficients of (4.5).
For l!=1 use the exact radial solution

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    alpha_lm=[F_(a,lm)^(3)y_l(b)-F_(b,lm)^(3)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)^(3)-j_l(b)F_(a,lm)^(3)]/Delta_l. (6.1)

The complete radial proof in the second-order construction gives
Delta_0!=0 and Delta_l>0 for all l>=2, including every shell mode.
In a sufficiently large tail it proves the quantitative estimate

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (6.2)

For clarity its ingredients are
j_l(R)=R^l J_l(R)/(2l+1)!!,
y_l(R)=-(2l-1)!! R^(-l-1)U_l(R), with both J_l,U_l eventually
between 1/2 and 2. The ratio of the smaller product in Delta_l to
the larger is at most 16(a/b)^(2l+1), hence below one half.
All finite nonzero determinants are absorbed in the constant.

At l=1 set alpha_1m=0 and beta_1m=F_(a,1m)^(3)/y_1(a).
Equation (4.6) supplies both boundary values for all three m.

Combining (5.2) and (6.2), using
(2l-1)!!/l!<=2^l and (2l+1)!!>=(l+1)!, gives

    |alpha_lm|<=C H^l, |beta_lm|<=C H^l/(l!)^2.         (6.3)

Define the exact common fields

    v_3=sum_(l,m)(alpha_lm+i beta_lm)j_l(r)Y_lm(theta),
    T^s=sum_(l,m)(-i beta_lm)h_l(r)Y_lm(theta),
    T=v_3+T^s.                                        (6.4)

The sign follows from y_l=(h_l-j_l)/i. Therefore T equals the radial
j/y solution (6.1) and has the required traces F_R^(3).

We record the global convergence explicitly. With the homogeneous
harmonic polynomial H_lm(x)=r^lY_lm(theta),

    j_l(r)Y_lm(theta)
       =H_lm(x) sum_(s>=0)(-1)^s(x.x)^s
                              /[2^s s!(2l+2s+1)!!].    (6.5)

For the finite set |m|<=4, on a complex ball of radius M the harmonic
polynomial is bounded by C^l(1+l)^q M^l, by its finite Legendre formula.
The remaining series is bounded by
[(2l+1)!!]^-1 exp(C_M/[2(2l+3)]). Thus (6.3) proves normal convergence
of the regular sum on every compact subset of C^3, with all complex
derivatives. It is genuinely entire and solves Helmholtz termwise.

Equation (3.1) and (6.3) similarly prove smooth convergence of the
outgoing sum on every real compact annulus r_0<=r<=M, r_0>0. Its
smooth inner-sphere trace has the unique outgoing spherical Dirichlet
extension with exactly the coefficients in (6.4). This identifies
the sum with a radiating solution and a smooth full far field,
without a nonuniform infinite large-radius interchange. Consequently

    T_R+Q_R^(3)+kappa_R Psi eta_R=0, R=a,b,             (6.6)

holds on the complete boundaries. No merely local shell solution is
being used as an entire incident coefficient.

## 7. Actual O(epsilon^4) agreement, not a formal third-order identity

Use the cubic graphs (1.2), with h_R now fixed by (2.4),(4.4), and
the cubic entire incident path (1.3). They are smooth genuine nested
deformed balls for sufficiently small real epsilon, by positivity
and the fixed gap b-a.

The fixed-domain outgoing-DtN proof gives smooth dependence on epsilon
in H1 and every fixed spatial C^m collar norm. Briefly, choose a fixed
outer sphere S>b+1 and the radial pullback equal to the identity near S
with displacement chi(r)(epsilon f+epsilon^2 g+epsilon^3 h). Its
coefficients are smooth in epsilon in every fixed spatial norm and
uniformly elliptic. The unperturbed truncated form is invertible:
a coercive mass shift makes it Fredholm of index zero, and its kernel
vanishes by the strictly positive imaginary part of the outgoing
DtN form, followed by outer Cauchy uniqueness. A Neumann inverse near
zero and smooth elliptic regularity prove smooth solution dependence.
The incident right side is
<partial_r v_epsilon-T v_epsilon,trace test> on the fixed outer sphere.
The cubic entire input is smooth there, and causes no change in
invertibility or regularity.

This argument supplies four bounded parameter derivatives in each
fixed norm, hence a genuine Taylor remainder O(epsilon^4) after the
coefficients of degrees zero through three are subtracted. It is
a finite differentiation statement, not a claim of convergence of
an all-order series. The exact proof of this fixed-domain mechanism
is included in the complete physical two-jet source; the smooth
Neumann inverse and local elliptic estimates just stated apply
to this finite fourth-derivative remainder as well.

The actual zero-order field is U_0. The first coefficient is W and
the second is the frozen Z by their unchanged incident coefficients
and boundary identities (1.1). Exterior outgoing Dirichlet uniqueness
identifies these with the genuine Eulerian coefficients for each
obstacle. The genuine third coefficient has incident v_3. Its boundary
trace is (2.3), so its difference from the constructed T is outgoing
with zero whole boundary trace. The same uniqueness identifies it
with T. Thus both obstacle families have common scattered coefficients

    0, V_p, Z^s, T^s

through degrees zero, one, two and three.

On the fixed outer sphere the scattered trace-to-far-field map is

    phi -> (1/(4pi))int[phi partial_n e^(-i xhat.y)
                                -(T phi)e^(-i xhat.y)]dS.

It is bounded H^(1/2)->C^m(S^2) for every fixed m, by the smooth
observation kernels and the bounded DtN. Hence the genuine far-field
Taylor remainders are O(epsilon^4) in every C^m. The common four
coefficients prove the claimed far-field difference.

## 8. Scope and the sharp finite-order boundary

There is no unremovable shell resonance at this third order when
an entire incident v_3 is allowed. The previously absent m=0
compatibility is real work: (4.3)--(4.4) corrects its two real
components, while the remaining real codimension-one condition
is supplied by the actual moving-surface flux with its true
normal and area orders.

The fixed f,g,v_2,Z from the second-order construction are retained.
A new v_3 is selected; it is not asserted to equal the preset
-v_2 in the earlier endpoint-preserving cubic path. The theorem
does not prove third-order matching for that particular preset
third incident coefficient.

This direct third-order theorem makes no assertion about higher
orders. The separate companion FINITE_ORDER_REALIZATION.md proves
an actual realization for every fixed finite truncation while
retaining this third-order seed. It does not provide uniform
coefficient bounds, a common global entire-function norm, a
convergent incident/shape series, or graph control to epsilon=1.
Those are different problems and are not consequences of the
finite A1/A2 estimates here. The original fixed coefficient-one
plane Goal and every previously frozen result are unchanged.

No native verifier, additional numerical experiment, Git/GitHub,
Goal/B action, installation, purchase, or recursive worker was
used by this author.
