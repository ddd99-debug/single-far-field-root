# Full original forward-error bound for the current star-shaped candidates

R015 coordinator author derivation; not independently accepted and not a
uniqueness theorem, counterpair, or near-root certificate. Its purpose is to
turn a computed nonlinear candidate's complete boundary defect into a bound
on the ACTUAL original far field, without assuming a truncated field equals
the physical response. This is a standard multiplier method specialized here,
not a claimed new scattering theorem. It is applicable to C's radial graph
family only after its geometric and continuous defect bounds are proved.

## Statement

Let D be a smooth Jordan material containing the origin, with

    x dot nu_D >= a > 0,  |x| <= R  on Gamma=boundary D.

Let p be the original coefficient-one plane wave at the original k. Let
U_app=p+s_app, where s_app is exactly outgoing and solves Helmholtz throughout
the exterior of D. All mathematical singularities of s_app must be strictly
inside D. A finite multipole formula can satisfy this hypothesis exactly; a
finite approximate boundary solution need not satisfy the Dirichlet condition.
Set g=-U_app|Gamma. Let U_D be the actual original solution, w=U_D-U_app,
q_w=partial_nu_D w, G0=norm(g,L2(Gamma)), G1=norm(partial_s g,L2(Gamma)).
Then w is outgoing, has trace g, and

    B=R G1+(1/2+k R)G0,
    Q=norm(q_w,L2(Gamma))
       <= Qmax=(B+sqrt(B^2+a R G1^2))/a,
    norm(F_D-F_app,L2(S1)) <= sqrt(8 pi G0 Qmax).       (1)

This keeps the full physical response, both phases and all Fourier channels.
It needs no interior nonresonance and no inverse of an annular kernel. The
star-shaped assumption is a restriction on this construction certificate,
not added to the original uniqueness target.

## Derivation including the outgoing boundary limit

For a smooth Helmholtz solution w define r=|x| and the real vector

    J=2 Re[(x dot grad(conj(w))) grad(w)]
      -x(|grad w|^2-k^2|w|^2)
      +Re[conj(w) grad(w)]-2 k r Im[conj(w) grad(w)].

Direct product differentiation gives, in dimension two,

    div J = |partial_r w-i k w|^2
              +|grad w|^2-|partial_r w|^2 >= 0.       (2)

For transparency, the x-multiplier divergence contributes
2 Re[(x dot grad(conj(w)))(Delta+k^2)w]
+2 k^2 |w|^2 in dimension two; the Re(conj(w)grad w) term contributes
|grad w|^2-k^2|w|^2, and the last term contributes
-2k Im[conj(w)partial_r w]. Their sum is (2) when Lw=0.
Thus every term, including the radial imaginary term, is accounted for.

In a large exterior annulus, integrate (2). On the outer circle of radius t,

    J dot e_r = t|partial_r w-i k w|^2
                -t|grad_tangential w|^2
                +Re[conj(w)partial_r w].

For a smooth outgoing solution outside a compact set, the full differentiable
two-dimensional Hankel expansion gives w=O(t^(-1/2)),
partial_r w-i k w=O(t^(-3/2)), angular-gradient w=O(t^(-3/2)), and
Re(conj(w)partial_r w)=O(t^(-2)). Hence its circle integral tends to zero.
These bounds can also be obtained by differentiating the compact-boundary
Green representation; no finite truncation is used. The nonnegative bulk
integral exists by monotonicity and is the limiting inner-boundary integral.

On Gamma the exterior domain's outward normal is -nu_D. Write h=x dot nu_D
and x_t=x-h nu_D. The complete inner boundary expression is

    J dot (-nu_D)
      =-h|q_w|^2+h(|partial_s g|^2-k^2|g|^2)
       -2 Re[(x_t dot grad_Gamma(conj(g))
                    +(1/2+i k r)conj(g)) q_w].       (3)

Consequently the integral of (3) is nonnegative. Using h>=a, h<=R,
|x_t|<=R, r<=R, dropping only the NONPOSITIVE term -h k^2|g|^2,
and applying Cauchy-Schwarz gives

    a Q^2 <= R G1^2+2 [R G1+(1/2+k R)G0] Q.

Solving this real quadratic inequality proves the first bound in (1).
Finally the ordinary imaginary Green identity with the project normalization
gives

    norm(F_w,L2(S1))^2 =8 pi Im integral_Gamma conj(g) q_w ds
                       <=8 pi G0 Q.

Here the outward material normal is used on Gamma; the sign follows from the
negative inner normal of the truncated exterior. The outgoing prefactor has
squared modulus 1/(8 pi k), so the outer imaginary flux is
norm(F_w)^2/(8 pi). This proves (1).

## Geometry and continuous residual for radial graphs

If Gamma(theta)=rho(theta)(cos theta,sin theta), with certified bounds
0<r_min<=rho<=r_max and |rho'|<=M1, one may take

    R=r_max,  a=r_min^2/sqrt(r_max^2+M1^2).

The exact arclength factor is j=sqrt(rho^2+rho'^2). Therefore

    G0^2=integral_0^(2pi) |g(theta)|^2 j(theta) dtheta,
    G1^2=integral_0^(2pi) |g'(theta)|^2/j(theta) dtheta.

They require continuous upper bounds, not sampled residuals. Exact finite
source coefficients, full plane wave, roundoff, quadrature between nodes and
all special-function errors must be enclosed. Shape coefficients must define
a fixed exact geometry (e.g. exact rationals), not an ambiguous decimal state.

## Application to a reflection candidate and a genuine nonlinear step

For S(x,y)=(x,-y) preserving p, let E_D=(I-S)F_D and E_app=(I-S)F_app.
The reflection is unitary on L2(S1), so (1) yields

    |norm(E_D)-norm(E_app)| <=2 epsilon,
    epsilon=sqrt(8 pi G0 Qmax).                         (4)

For two newly recomputed geometries D0,D1, an ACTUAL strict residual decrease
is certified if

    norm(E_app,1)+2 epsilon_1
      < norm(E_app,0)-2 epsilon_0.                    (5)

This certifies only that specific full nonlinear step. It provides neither a
uniform contraction to zero nor a non-diagonal root. The protected asymmetry,
reach, support and limiting regularity remain separate obligations. If
norm(E_app,1)-2 epsilon_1>0, it also certifies that the new state is not a root.
The presently displayed discovery numbers alone do NOT establish (5), since
the continuous defect bounds have not been paid yet.

## Primary-source check and scope

Method reference: Spence, Chandler-Wilde, Graham and Smyshlyaev,
“A New Frequency-uniform Coercive Boundary Integral Equation for Acoustic
Scattering”, author PDF https://people.bath.ac.uk/eas25/papers/scom.pdf,
Section 2, Lemmas 2.1, 2.2, 2.4, 2.5. The exposed statements, Rellich
derivation and outgoing-limit calculation were read through the primary
PDF extraction. A subsequent retrieval of two omitted line ranges timed out;
no complete-paper read is claimed. The standard identity and exterior limit
were cross-checked there. Equations (1)--(5) above are supplied with their own
complete calculation, rather than importing an unexamined inverse theorem.
No general original uniqueness consequence or novelty claim is asserted.
