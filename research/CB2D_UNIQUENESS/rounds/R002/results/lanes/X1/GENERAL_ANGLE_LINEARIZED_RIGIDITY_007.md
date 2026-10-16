# General orders and angle in the straight-wall flat linearized lemma

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Author derivation pending independent review. This extends the reference-pair lemma in LINEARIZED_FOUR_RAY_RIGIDITY_006.md; it is still linearized and local.

## Statement

Let k>0, c=k^2/4, 0<alpha<pi, and integers 1<=m<n satisfy m alpha and n alpha in pi Z. Let

    S_R={0<|z|<R, alpha-pi<arg z<pi},
    u_0=Im(z^m) A_m(|z|^2),
    v_0=Im(z^n) A_n(|z|^2),
    A_l(t)=sum_{j>=0}(-ct)^j l!/[j!(l+j)!].

Let a,b be real Helmholtz solutions, smooth and flat with all derivatives at the vertex on the closed sector. Suppose that on both COMPLETE lines of angles 0 and alpha,

    b(z)=(n/m) z^(n-m) A_n(|z|^2)/A_m(|z|^2) a(z).     (1)

The coefficient is real on these lines. Then a=b=0. Relation (1) is the linearized simultaneous zero-wall condition for the two displayed Bessel modes. In particular, the argument is not restricted to alpha=pi/2 or orders two and four.

## Dependencies

Use the proved radial transmutation, flat inverse, and flat Schwarz-extension arguments of draft 006. The sector contains the upper half-disc bounded by the first complete line and the rotated half-disc bounded by the second complete line. Hence the two reflection steps are legal for this reference geometry. No physical fields on hidden components are identified.

## Proof

Write a=Im T f and b=Im T g with holomorphic flat f,g. Set h=n-m, b_0=n/m, and sigma=exp(-2i alpha). Since alpha is strictly between 0 and pi, sigma!=1. On each line bar z equals either z or sigma z. The same full-diameter reflection proof gives

    T_1 g=R_1 T_1 f,       T_sigma g=R_sigma T_sigma f,
    T_tau=sum_{j>=0}(-c tau)^j z^j I^j/j!,
    R_tau=b_0 z^h A_n(tau z^2)/A_m(tau z^2).

Put

    delta=1/(m+1)-1/(n+1)=h/[(m+1)(n+1)]>0.

Then

    T_tau=I-c tau P+O(c^2; gain 4),  P=z I,
    R_tau=b_0 z^h(1+c tau delta z^2)+O(c^2; gain h+4).

Eliminating g yields

    0=(1-sigma)c K_h f+E f,
    K_h f=P(b_0 z^h f)-b_0 z^h P f+b_0 delta z^(h+2)f,
    ||E f||_(N+h+4,r)<=C_N c^2 ||f||_(N,r).

Here all estimates are for fixed c and sufficiently small radius, with the norm defined in draft 006. The leading operator is

    K_h f/[b_0 z^(h+2)]
      =delta f(z)-integral_0^1(1-t^h)f(tz)dt.

The integral operator has weighted norm at most

    integral_0^1(1-t^h)t^N dt=h/[(N+1)(N+h+1)].

Choose any integer N>m. Then

    delta-h/[(N+1)(N+h+1)]>0.

After dividing the eliminated equation by (1-sigma)c b_0 z^(h+2), the remainder is bounded by C c r^2 ||f||_(N,r), with a finite factor 1/|1-sigma|. Shrinking r makes this smaller than the displayed positive gap. Thus f=0, then g=0, and a=b=0.

## Scope and first unpaid step

This covers every rational-angle pair of finite orders compatible with two straight common nodal lines, but only flat first variations about the displayed separated Bessel modes. It does not establish a nonlinear family parameter, an analytic reference germ for an arbitrary actual switch, or a change of coordinates preserving the constant-coefficient Helmholtz equation. Those steps cannot be inferred from this lemma.

The first unpaid nonlinear step remains: obtain the two coupled compatibility equations for the actual complete curved-wall germs, with a remainder controlled in a flat weighted norm. For a curved domain the radial transmutation paths themselves must also be justified; one may not silently integrate through the omitted material sector.

## Reproducibility

Expand A_n/A_m through the first c term. Check the normal-derivative ratio on both full lines, using exp(i m alpha), exp(i n alpha) in {+1,-1}. The single integral evaluation in the proof supplies the positive gap for N>m. Draft 006 provides all inverse-transform and reflection details.
