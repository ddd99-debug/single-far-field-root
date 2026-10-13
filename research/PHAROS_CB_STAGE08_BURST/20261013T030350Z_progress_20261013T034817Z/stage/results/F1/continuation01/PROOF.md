# F1 continuation01 — complete signed rows and the phase-rank question

AUTHOR CANDIDATE ONLY. No native submission or acceptance. The previous
F1/PROOF.md is preserved. The direct quota-continuation override, LIVE_STAGE
and CONTINUATION_01_TASK have actually been read; the old stop is superseded.

## 1. Exact complete rows, saved before the continuation is complete

Use precisely the exact cosine scope and notation in the preserved parent
proof and accepted fact 24e75b775030b033. Let the EXISTING analytic field be
V=sum_(d>=n) V_d(theta,X,Y), where V_d is homogeneous of transverse degree d.
Put V_d=0 for d<n. No lower coefficient of an actual field is projected away.
The full equation gives, for every d>=0,

    Delta_perp V_(d+2) = -k^2 V_d
      -kappa^2 sum_(s=0)^d (s+1)kappa^s X^s
                                    (partial_theta^2+1/4)V_(d-s).   (C1.1)

Set g_1=0 and g_2=epsilon cos(r theta). The coefficient of t^N on either
EXACT wall, without omission of repeated compositions, is

    sum_[d,a,b>=0; a+b<=d; d+3a+4b=N]
       a_i^a g_i(theta)^b/(a! b!)
       (partial_(w_i)^(a+b) V_d)(theta,v_i) = 0.                (C1.2)

Indeed Taylor expansion at t v_i contributes t^(d-a-b), while the
a factors of a_i t^4 and b factors of g_i t^5 contribute t^(4a+5b).
These formulas include all old radial/PDE, angular and wall sources.
They are finite sums at each N and apply to the one convergent field;
they assert no convergence of separately normalized formal seeds.

The scalar resonant equations obtained by complete elimination have the
form A_q''+mu(q)^2 A_q=f_q with the ENTIRE actual lower-row forcing f_q.
For any such complex A_q one has the exact local determinant equation

    partial_theta Im(conj(A_q) A_q')=Im(conj(A_q) f_q).         (C1.3)

Hence its full-period compatibility retains the forcing:

    integral_T Im(conj(A_q) f_q)=0.                            (C1.4)

These equations do not make a later row homogeneous. At the first actual
nonzero row q, f_q=0 and A_q=c_+ e^(im theta)+c_- e^(-im theta), m=mu(q).
Its determinant is exactly

    Im(conj(A_q) A_q')=m(|c_+|^2-|c_-|^2).                    (C1.5)

In particular the parent proof's reflection-conjugation condition J V=V
does NOT mean constant physical phase: it says the signed Fourier
coefficients are real, whereas the constant-phase condition requires
conjugate relations BETWEEN the two signs (up to a common scalar).
The compatible formal first row e^(im theta) is J-real and has nonzero
determinant m. This is only a finite-row logical test, not a constructed
analytic germ or a physical counterpair. Both signs stay admissible.

Further sections below will retain the full finite-radius concomitant,
all forced rows, and all endpoints when testing phase locking.
