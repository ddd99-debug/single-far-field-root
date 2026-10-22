# Main26 — paying the nonconstant source multiplier on the actual P-zero circle

2026-10-14, same Stage11. AUTHOR_UNVERIFIED. This is main's own consumer
of A07 Sections9--10, whose whole source calculation remains unaccepted.
No free wall jet, new physical pair, or additional measurement is used.
All statements below are conditional on those complete row identities.

Keep A07's actual smooth periodic data and notation. In particular
rho_j=w^j/tau, IR=wJ, IR'=rho1 R. The two lower P-zero source equations
are

    int rho2 Q5=0, Q5=Vstar S5+4L5,
    int rho2 Q7=0, Q7=S7+B6.

Define their ACTUAL based primitives

    J5(s)=int_0^s rho2 Q5,   T7(s)=int_0^s rho2 Q7.          (26.1)

They are smooth periodic and vanish at both ends of the marked interval.
No positivity or independent variability is assumed. A07 gives

    (3/2)C1=int rho2[w Ps S5+wKB-wH3-2w I R2],
    Ps=Ps0-(3/4)Vstar J.                                  (26.2)

The derivative identity used for the last formula checks directly:
A1J=R means J'=R/tau-2uJ, and tau'=-2l tau. Therefore

    [(partial_s+l+2u)^2+V0-tau^2]J
       =Vstar J+[R'+(4l+2u)R]/tau.                        (26.3)

This is a check of that generator, not independent regeneration of the
whole finite source. Here Vstar=V0-tau^2+l'+l^2 agrees with A07.

For any smooth real periodic mathematical multiplier eta, the correct
replacement of a scalar lower constraint is

    int rho2 eta Q5=-int eta' J5.                         (26.4)

Consequently the full version of A07's constant-c comparison is

 (3/2)C1=int rho2[(wPs-eta Vstar)S5+wKB-wH3-2wIR2-4eta L5]
                                                     -int eta'J5. (26.5)

Choosing a nonconstant weight is legal but does not make its weighted
source integral vanish. A proposed eta=wPs/Vstar would require an
additional nonvanishing/extension argument at the actual zeros of
Vstar; even when legitimate it retains the last derivative term in
(26.5). No such geometric hypothesis is assumed here.

There is a useful complete substitution without any division. Apply
(26.4) with eta=IR and use (26.2):

    int rho2 IR Vstar S5
          =-int rho1 R J5-4int rho2 IR L5.

Thus the ENTIRE fifth-wall coefficient becomes

 C1=(2/3)int rho3[Ps0 S5+KB-H3-2I R2]
                 +(1/2)int rho1 R J5+2int rho2 IR L5.      (26.6)

Every original term is still present. This removes the undifferentiated
J from the direct S5 weight by replacing it with its exact source
primitive pairing, not by claiming that weight constant or positive.

A07's other complete coefficient is

 C9=C9low-(3/2)int rho3 Vstar D7
                    +12int rho1 R T7+12int rho3 J B6.       (26.7)

For the TWO actual origins n<m put
D9=((n+4)^2-9)((m+4)^2-9), D1=((n+4)^2-1)((m+4)^2-1).
The first required root equation now has the fully coupled form

 0=D9 C1+D1 C9
  =(2D9/3)int rho3[Ps0 S5+KB-H3-2I R2]
    +2D9 int rho2 IR L5
    +D1[C9low-(3/2)int rho3 Vstar D7+12int rho3 J B6]
    +int rho1 R[(D9/2)J5+12D1 T7].                       (26.8)

The two primitive terms share the SAME actual weight rho1 R. Their
coefficients cannot be optimized independently, and neither primitive
is supplied as a new physical control. The second root equation
C0 D9-8C9=0 still contains all eighth/ninth wall sources as printed in
A07. The identically-zero C0=C9=C1 branch also remains.

Equations(26.5)--(26.8) pay one concrete proposed substitution and couple
the two formerly separate lower-period consumers. They yield no sign:
R, J5, T7 and the other complete source terms need not have signs from
the lower integral equations alone. The accepted full signed own-wall
current -k²Fgap has not been identified with this expression. That
identification or an independent opposite estimate is still required.
No general N/X/CB/SC conclusion or native acceptance is asserted.
