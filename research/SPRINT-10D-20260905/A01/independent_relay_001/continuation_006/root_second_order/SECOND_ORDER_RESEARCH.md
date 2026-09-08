# Direct second-order attack on the complex dipole continuation

Working derivation by root, not a verified nonlinear construction.
The original coefficient-one plane problem remains unresolved.
The auxiliary base is k=1, U0=j1(r) Psi(theta),
Psi=theta_x+i theta_y, at two simple positive j1 roots a<b.
The two spherical balls have the same zero scattered field only for this
different entire Herglotz incident field. They are NOT an original pair.

Suppose a candidate common total field and its radial graphs have expansions

    U_epsilon=U0+epsilon W+epsilon^2 Z+o(epsilon^2),
    r_i(epsilon,theta)=R_i+epsilon f_i(theta)+epsilon^2 g_i(theta)+o(epsilon^2).

Here f_i,g_i are real smooth, and an exactly linear incident path makes Z
purely outgoing. Let kappa_i=j1'(R_i). Taylor expansion of the whole complex
Dirichlet condition gives

    W(R_i)+kappa_i Psi f_i=0,
    Z(R_i)+f_i partial_r W(R_i)+kappa_i Psi(g_i-f_i^2/R_i)=0.       (A)

Indeed the radial Bessel equation gives j1''(R_i)=-2 kappa_i/R_i;
there are no angular Taylor terms for this fixed-angle radial graph.
Thus the new forcing modulo real multiples of kappa_i Psi is
Q_i=f_i partial_r W(R_i). The f_i^2 term can be absorbed in the unknown
real second-order normal displacement. It must not be dropped from the
actual reconstructed g_i.

For the additive path U0+epsilon plane, W=plane+V has azimuthal sectors
0 and 2 in the worker's construction. For the interpolating incident path
(1-epsilon)U0+epsilon plane one instead has W=plane+V-U0. The extra
contribution to Q is -f kappa Psi, a real multiple of kappa Psi, and is
absorbed into g in (A). Its contribution to the flux identity below is zero.
For a first-order solution in azimuthal sectors 0 and 2, f has sectors -1
and 1, so Q and a possible Z have sectors -1,1,3. The quotient by Psi has
sectors -2,0,2. The required phase equations are

    (Z+Q)_3=conjugate((Z+Q)_{-1}),
    Im((Z+Q)_1)=0,                                               (B)

as functions of polar coordinate on each sphere, plus the full smooth
divisibility at the poles. These equations are necessary; solving a finite
truncation would not by itself prove a second-order solution.

## A resonant compatibility condition that is automatic

The m=1 phase equation has a resonant ell=1 channel because j1(a)=j1(b)=0.
It is tempting to interpret this as a new obstruction. The relevant scalar
compatibility is already forced by Green's identity for the first-order
common field W on the annulus.

Let dtheta denote spherical area, and define

    I_i = integral_{S2} f_i Im(conjugate(Psi) partial_r W(R_i)) dtheta.

The field W solves real-coefficient Helmholtz throughout a<r<b and is smooth
up to both boundary spheres. Hence its conserved imaginary flux is

    b^2 Im integral conjugate(W(b)) partial_r W(b) dtheta
      - a^2 Im integral conjugate(W(a)) partial_r W(a) dtheta = 0.

Substituting the exact first-order boundary equation in (A), with real
f_i,kappa_i, yields the necessary identity

    b^2 kappa_b I_b = a^2 kappa_a I_a.                            (C)

To compare (C) with the ell=1 scalar compatibility, use an m=1 harmonic
Psi (any fixed real normalization is harmless). The imaginary projection
of Q_i onto Psi is exactly I_i divided by the same positive normalization
constant. A purely outgoing ell=1 coefficient c has radial factor
h1=j1+i y1, and at each root Im(c h1)=Re(c) y1. Thus the two imaginary
boundary equations can be solved in this channel precisely if

    I_b/y1(b)=I_a/y1(a).

The spherical Bessel Wronskian j1 y1'-j1' y1=1/r^2 gives
1/y1(R_i)=-R_i^2 kappa_i at either simple root. Therefore this condition is
exactly (C). No assertion that Im of an outgoing field is itself outgoing
is used. This one resonant scalar condition is automatically satisfied.

For the coupled m=-1/3 equations a further directly checkable angular
identity is useful (Condon-Shortley associated Legendre convention):

    P_n^3=-(n-1)(n-2)P_n^1
          +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j^1.             (D)

This follows by differentiating the ordinary Legendre identities, and
can also be checked coefficientwise. It is the same triangular structure
as the first-order m=0/2 equation but with different diagonal/off-diagonal
coefficients. Eliminating the m=-1 boundary coefficient therefore gives a
new tau commutator. Its normalized finite inverse and entire tail must be
checked separately; the previous first-order inverse is not its certificate.

This calculation does not dispose of other resonances, the coupled m=-1/3
equations, smooth pole division, convergence of all outgoing series, or
nonlinear continuation to the prescribed pure plane. Those are genuine
remaining tasks. In particular first-order solvability is not an implicit
function theorem and does not establish any exact same-data family.

## Source search scope

The root made an actual primary literature search for sound-soft Herglotz
shape continuation and single-plane uniqueness during this derivation.
The returned plane-wave uniqueness papers had extra size, polyhedral,
nonanalytic, or other geometric hypotheses; no applicable nonlinear
continuation theorem was established from those search hits. This note
uses the displayed direct Taylor and Green calculations, not an inferred
literature theorem. Native lead is separately doing full primary searches.
