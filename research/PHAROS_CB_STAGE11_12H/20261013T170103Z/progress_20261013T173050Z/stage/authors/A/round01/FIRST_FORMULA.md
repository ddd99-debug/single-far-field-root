# First complete formula — AUTHOR_UNVERIFIED

Execution backend: PHAROS. Stage11 author A, controlled round01.
Direct accepted inputs: 49bf9327e2f93d1d and 5c672a0e2a039ba2.
No native submission is authorized or made.

Use exactly the frame, D0 hypotheses, h_j, w, scalar transport
L_j and real harmonic arrays of accepted 49bf9327e2f93d1d.
Fix an arbitrary positive even n with P(n)=0. Retain both actual
wall coefficient lists through order nine.

First construct the accepted full z_n=h_n Z_n(C). Let E_n(C) be
the COMPLETE accepted degree n+6 scalar, with its degree n+4 sine
coefficient temporarily zero. Restore that sine coefficient by

  y_n(s)=h_(n+4)(s) [C4-(n+5)/(n+4)
                  integral_0^s w(t)^2 E_n(C;t)/tau(t) dt].

This is periodic because the accepted second period is zero at P(n)=0.
Reconstruct EVERY subsequent section using this full y_n and all its
derivatives. In the normalized real arrays set

  s_(2,2)=Z_n(C), s_(4,4)=y_n/h_n, s_(6,6)=0.

Use the accepted Q_a formula now for a=0,...,6, and the complete
accepted graph-composition sums now for 0<=j<k<=8. Construct all
arrays V_0,...,V_7 by the same transverse inverse and both ray values.
In particular V_5 must be recomputed after restoring y_n; V_6 and V_7
include all its forced descendants. Then

  G_8=-Qhat_0 V_6-Qhat_1 V_5-Qhat_2 V_4-Qhat_3 V_3
      -Qhat_4 V_2-Qhat_5 V_1-Qhat_6 V_0,

  E_n^(3)=U_(1,8)-U_(2,8)
        +G_(8,-6)^c/[14(n+1)]+G_(8,-2)^c/[10(n+3)]
        +G_(8, 2)^c/[ 6(n+5)]+G_(8, 6)^c/[ 2(n+7)].

Its raw residual is (n+8)h_n E_n^(3). The complete equation for the
remaining degree n+6 sine amplitude x_n is

  L_(n+6) x_n+(n+8)h_n E_n^(3)=0.

Its EXACT normalized period is

  O_n^(3)(C,C4)=(n+7)/(n+6) integral_0^L w^3 E_n^(3)/tau.

The proposed full difference chains give

  Delta_C O_n^(3)=eta O_(n+2)^(2),
  Delta_C4 O_n^(3)=eta O_(n+4)^(1)=0.

The first identity requires propagating Delta_C y_n=eta z_(n+2)(0),
not setting that response to zero. These are being written out in
DERIVATION.md; they are not imported as an accepted Stage10 conclusion.

If also P(n+2)=0, the finite explicitly specified scalar

  K_n=O_n^(3)(0,0)

is independent of both old constants. K_n!=0 excludes the actual
lower origin n. If the only positive even P-roots are n,n+2, this
excludes an equal-data original pair by the accepted two-origin
entrance. If there are more roots it removes only origin n.

First unpaid arrow: D0 and P(n)=P(n+2)=0 do not yet force K_n!=0.
The top ninth-wall term alone cannot pay this arrow. The full formula
above is the proposed finite test; its full proof and more general
forced elimination are in progress. No general CB exclusion is claimed.
