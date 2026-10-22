# MAIN28 — the full relative-field phase law has an actual wall-source defect

Main personal carrying derivation,2026-10-14. AUTHOR_UNVERIFIED.
This is a global interface for existing A08, not another assignment,
fact, physical counterpair, or a claim that N's Haar law transfers to X.
It uses the actual original fields, including every hidden common fluid.

## 1. The actual compact field and the nonlinear distribution identity

Let U_i^0 be the zero extension of the original sound-soft U_i into D_i,
with material-to-fluid normal nu_i and q_i=partial_nu_i U_i. Equality
of the prescribed full FF4 data gives equality outside a containing
ball, so

    W=U_1^0-U_2^0, S=q_1 dS_Gamma1-q_2 dS_Gamma2,
    (Delta+k^2)W=S                                       (28.1)

has compactly supported W. Each zero extension is locally Lipschitz:
its own field is smooth to the smooth wall and has zero trace. Thus
W is compactly supported Lipschitz, with bounded weak gradient. In a
hidden common fluid W=U1-U2 is retained; in a one-material region it
is the signed other actual field. There is no PDE continuation into
material. S is a finite complex measure, including coincident wall
patches with their actual signed sum, rather than double-counted faces.

Set rho=abs(W), J=Im(conj(W)grad W), sigma_e=sqrt(rho^2+e^2),
rho_e=sigma_e-e, and define the nonnegative volume density

    M_e=(abs(J)^2+e^2 abs(grad W)^2)/sigma_e^3.

For each e>0 the exact distribution identity is

    (Delta+k^2)rho_e
       =Re(conj(W)/sigma_e S)+M_e
                          +k^2(e^2/sigma_e-e).          (28.2)

The coefficient of S is the continuous trace of W. To justify the
chain rule without assuming regular intersections, mollify W globally.
For fixed e, the derivatives of z->sqrt(abs(z)^2+e^2)-e are bounded on
the bounded range. The mollified gradients converge strongly locally
in L2; the continuous coefficient of the mollified measure converges
uniformly to its trace. Testing against a smooth compact function and
passing to the limit gives (28.2). The two-real-component identity
rho^2 abs(grad W)^2-abs(Re(conj(W)grad W))^2=abs(J)^2
is applied separately in each spatial derivative. No extra interface
term is omitted by this mollification argument.

Choose a compact smooth test equal to one on the support of W and S.
Equation(28.2) bounds the total mass of M_e by
k^2 integral rho+total_variation(S)+O(e). Therefore its positive
measures have subsequential weak limits. Dominated convergence in the
surface term and distributional convergence of rho_e identify EVERY
limit as the same positive measure M. In particular

    (Delta+k^2)rho=B+M,
    B=1_{rho>0} Re(conj(W)/rho S),
    M>=0,
    M(R3)+B(R3)=k^2 integral_R3 rho.                    (28.3)

Off the zero set and original interfaces, M has density
abs(J)^2/rho^3. Its remaining positive singular part is retained,
not silently declared zero. This is not yet a first-moment constraint
on the prescribed plane or an upper sign for the period source.

On Gamma1, W=-U_2^0; on Gamma2, W=U_1^0. Hence the ENTIRE signed
surface term is

 B(R3)=-Re integral_{Gamma1, U_2^0!=0} q1 conj(U_2^0)/abs(U_2^0)
       -Re integral_{Gamma2, U_1^0!=0} q2 conj(U_1^0)/abs(U_1^0).
                                                               (28.4)

These are actual opposite-field traces, not p, and include hidden-fluid
wall patches. At coincident walls both traces vanish and this term is
zero; any positive kink belongs to M, with the combined actual slope.

For orientation, at a smooth isolated interface where W=0 on an open
patch and W(t)=a_+ t+O(t^2) for t>0, W(t)=a_- t+O(t^2) for t<0,
the surface mass in M is (abs(a_+)+abs(a_-))dS. This follows directly
from the one-sided normal derivatives of abs(W), or from the filled
core in(28.2). On an exposed wall patch bordering E, one slope is zero
and the other is the actual q_i, giving abs(q_i)dS. On a coincident
hidden wall patch it is the combined slope abs(q1-q2), not the sum
of two independently counted absolute sources. No assertion about
every arbitrary critical interface stratum follows from this example;
the full measure(28.3) remains the general statement.

## 2. The exact phase pushforward, including its source

Unlike the original nested-shell U, W has a nonzero measure-valued
Helmholtz source. Its complete current equation is

    div J=j, j=Im(conj(W) S).                           (28.5)

This follows by the same mollification argument; the gradient-square
term and -k^2 abs(W)^2 term are real. In actual own-wall notation

    j=-Im(conj(U_2^0)q1)dS_Gamma1
       -Im(conj(U_1^0)q2)dS_Gamma2.                    (28.6)

In particular j vanishes wherever W=0, but it need not vanish on the
whole original walls. Its total mass is zero since J has compact
support. This does not imply vanishing of its phase-weighted moments.

Off {W=0}, write theta=arg W modulo2pi and set

    mu=abs(J)^2/rho^2, with mu=0 on {W=0}.

This is a bounded compactly supported nonnegative function. For any
smooth periodic H, test(28.5) with chi_e(rho)H(theta), where chi_e
is zero near rho<=e and one for rho>=2e. The extra cutoff integral is
bounded by C integral_{0<rho<2e} abs(grad W)^2 and tends to zero.
Indeed abs(J)<=rho abs(grad W), abs(grad rho)<=abs(grad W), and
rho/e is bounded on the cutoff support. The j term converges by its
finite variation and its zero value on {rho=0}. Consequently

    integral_R3 mu H'(theta) + integral_R3 H(theta) dj=0. (28.7)

Define positive nu=theta_*(mu dx), signed eta=theta_*j on S1; values
of theta on the zero set do not matter to either measure. The exact
circle distribution equation is

                    derivative_theta nu=eta.           (28.8)

For m a nonzero integer this is equivalently

    i m integral mu exp(i m theta)dx
                    =-integral exp(i m theta)dj.        (28.9)

There is a concrete full density description. eta(S1)=0. Choose a cut
and let K be a periodic bounded-variation primitive of eta, including
its atoms and the matching jump at the cut. Subtract its circle mean.
Then

    nu=[kappa+K(theta)-mean(K)]dtheta,
    kappa=(2pi)^-1 integral mu.                          (28.10)

To verify this without an unjustified density assumption, the right
side has derivative eta. Their difference is a circle distribution
with zero derivative, hence a constant multiple of Lebesgue measure
(test periodic derivatives, which are exactly smooth zero-mean tests).
Their masses determine that constant. The displayed density is
nonnegative because nu is. The phase law is Haar exactly when eta=0;
that is an additional SOURCE conclusion, not automatic from equality
of the exterior far fields. If kappa=0 the identity is still valid;
no division by it is made.

The nested shell limit is a useful check: if W is the signed common
shell field, zero on both complete walls and zero elsewhere, j=0.
Then(28.8) recovers the Haar law used in N08. For general X the actual
cross-wall densities(28.6) are the missing transfer term. The positive
singular part M of the modulus equation and the bounded volume mu of
the phase equation are different objects and are not interchanged.

## 3. Why the unit plane does not remove this defect by an entire test

For every entire Helmholtz test v, compactness and(28.1) give

                    <S,v>=<W,Lv>=0.                   (28.11)

In particular the fixed p and its conjugate give the full linear
source cancellation. The weights conj(W)/abs(W), H(arg W), and the
opposite-field phases in(28.4),(28.6) are not those entire tests.
Their complete distributional defects are exactly what(28.2),(28.7)
compute. Replacing them by p, or discarding j using(28.11), would be
an unpaid transfer arrow.

There is also no gain merely by gauging out the incident plane. Put
Z=W/p, rho=abs(Z), J_Z=Im(conj(Z)grad Z)=J-k rho^2 d. In each
source-free piece, the equation is (Delta+2ik d.grad)Z=0, and

    Delta rho=abs(J_Z)^2/rho^3+2k d.J_Z/rho.

The complete right side is abs(J)^2/rho^3-k^2 rho. Thus the apparent
positive angular term in the gauged field retains an indefinite drift;
it is the SAME amplitude balance, not a new upper bound. On the full
domain the source and singular measure remain as above.

The executable A08 question is whether the correlated actual
cross-wall quantities(28.4),(28.6), after their COMPLETE comparison
with the original period sources and both physical phases, have a
restriction strong enough to constrain R_nm+p_nm or the all-zero
branch. This note does not supply it. GeneralN/X/CB/SC remain OPEN.
