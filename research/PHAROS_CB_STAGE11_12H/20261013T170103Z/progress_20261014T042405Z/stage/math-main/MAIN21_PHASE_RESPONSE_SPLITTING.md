# Main21 — complete phase response and its transverse wall compensation

2026-10-14, same Stage11. AUTHOR_UNVERIFIED personal synthesis. This is
conditional on the phase/domain reconstruction in N05, not a native fact.
It combines MAIN20 with N05's actual conserved current, preserving the
same canonical separator and every shell mode. It is not a new source or
an assertion that the original physical pair exists.

Write a(x)=rho|grad theta|^2, dA=a dx and let Q be the Hermitian form
Q(v,z)=integral(grad v.grad conjugate(z)-k^2 v conjugate(z)). Inner products
are linear in their first entry. The current div(rho^2 grad theta)=0,
including its zero normal wall flux and the paid cutoff limit at zeros,
gives the identity already reconstructed in N05 Section6:

    theta_*(rho a dx)=kappa dtheta, kappa=E2/(2pi)>0.       (21.1)

This is not the generally nonconstant density of theta_*(a dx).
For odd smooth h on the circle, V_h=rho h(theta) is in H1_0 and its
complete volume equation is L V_h=(h+h'')a. Odd parity cancels the
interior regular-sheet jump. Thus, for odd smooth h,g,

    Q(V_h,V_g)=kappa integral(h' conjugate(g')-h conjugate(g)). (21.2)

All physical wall distributions have zero pairing with H1_0 tests.
The map h->V_h extends continuously from odd H1(S1) to H1_0(Omega).
Indeed h is bounded by its one-dimensional H1 norm, grad rho is L2,
and integral rho^2|beta|^2|h'(theta)|^2=kappa integral|h'|^2.
No spatial H1 assertion about h(theta) alone is used.

Let the SAME F(v)=integral psi conjugate(v)dA annihilate the entire
Dirichlet eigenspace, with conditional mean E_A(psi|theta)=0. Let w be
any complete zero-wall solution Lw=-F. MAIN20 defines the density

    c(theta)=a_T(theta) E_A(rho psi|theta),
    F(V_h)=integral c conjugate(h).

It is bounded, and its Fourier modes at +1,-1 vanish by full eigenspace
compatibility. In this note Fourier coefficients are NORMALIZED:
chat_m=(1/(2pi))integral c(theta)exp(-im theta)dtheta.
Let c_H retain only odd modes |m|>=3, and define the actual phase function

    phi(theta)=sum_(m odd, |m|>=3)
               chat_m/[kappa(m^2-1)] exp(im theta).       (21.3)

Then phi is odd H2, with -(phi+phi'')=c_H/kappa. No resonant denominator
is inverted; phi has zero modes +1,-1. Put w_H=V_phi and w_T=w-w_H.
By (21.2) and density,

    Q(w_T,V_h)=0 for EVERY odd h in H1(S1),
    Q(w,w)= (2pi/kappa) sum_(m odd, |m|>=3)
                         |chat_m|^2/(m^2-1)+Q(w_T,w_T).  (21.4)

This is a complete form-orthogonal splitting, not an L2 projection and
not a claim that Q is positive on the whole shell. All resonant FREEDOM remains: adding e in E to w adds the same e to w_T.
The individual L2 resonant coefficients need not be unchanged: P_E w_T
=P_E w-P_E w_H. All transverse directions and both spectral sides remain. Formula(21.4) follows because both cross terms vanish.
The positive term is the response energy to the amplitude-phase
covariance c, rather than the norm of the original source F.

The source splitting is equally explicit:

    F_H(v)=(1/kappa)integral a(x)c_H(theta(x))conjugate(v(x))dx,
    Lw_H=-F_H, Lw_T=-(F-F_H).                          (21.5)

It does NOT preserve phase annihilation separately. The conditional
source density of F-F_H is -c_H/kappa. In particular it would be wrong
to apply the original separator property to the transverse part alone.
The whole source is still exactly F; neither part is silently removed.

Here is the complete wall consumer. On the inner wall let q be the
physical material-to-fluid derivative of U. On the outer wall let r
be that derivative, so the shell-inward derivative is -r. The actual
phase-column conormals are

    q_H=|q| phi(arg q) on Gamma_-,
    r_H=-|r| phi(arg(-r)) on Gamma_+.                  (21.6)

Their value at a zero of q or r is zero. For smooth phi these are N05's
full V_h wall terms; H2 approximation gives the same weak conormal
formula since phi converges in C1 and the complete forcing converges
in the paid energy-dual norm. Odd nodal jumps continue to cancel.

If DF=0, w is the actual nonradiating forced response and r_w=0.
Its transverse part then obeys the retained, potentially nonzero complete outer return

    r_T=|r| phi(arg(-r)) on Gamma_+,
    q_T=q_w-|q| phi(arg q) on Gamma_-.                (21.7)

There is no reason for r_T to vanish. In the general DF!=0 branch,
r_T=r_w+|r|phi(arg(-r)), with the original radiation retained.
Thus the positive high-phase term in(21.4) comes with a specific full
wall response in the transverse state. Dropping it would lose the
very boundary condition under which nonradiation is being tested.

This sharpens the next test but supplies no contradiction: an estimate
would have to control Q(w_T,w_T) or its original-plane inner return
WITH (21.5)--(21.7), all resonant coefficients, and the original source
correlation. Positivity of the first summand alone does not do that.
Neither a new arbitrary test load nor a physical counterpair is used.
Overlap is explicit: (21.1) and the phase columns are old N05 work;
the Fourier covariance is MAIN20. The contribution here is their exact
response/source/wall splitting and the retained transverse compensation.

## Transparent correction after N06 scrutiny, 2026-10-14T04:07UTC

N06 Section3 correctly identified two prose overstatements. Q-orthogonality does not imply the L2 projection of w_H onto E is zero; only resonant freedom, rather than each coefficient, passes unchanged. Also r_T in(21.7) is potentially nonzero, not proved strictly nonzero because c_H may vanish. Both are corrected above; the displayed splitting, signs and2pi/kappa factor are unchanged. The exact original version is preserved as MAIN21_ORIGINAL_BEFORE_N06_CORRECTION.md. N06 is exposed author scrutiny, not native verification.
