# A smooth global actual-field gauge, with its residual retained

Main exposed derivation,2026-10-11T12:01UTC. UNVERIFIED; same ongoing
N12 task, no additional task or submission. All sources below are those
of the original strict-N pair and the same smooth real h in ker A.
No new geometric field or zero-free assumption on the full shell.

Put U equal to the physical shell field, v=v_h its actual outgoing
inner shape response, a=|U|^2, J=Im(conj(U)grad U), and t>0. Define

 D=a+t^2,   F_t=v conj(U)/D,
 L_U F=div(a grad F)+2i J.grad F.

Unlike v/U, F_t is smooth on the COMPLETE closed shell for each t>0,
including both walls and all interior zeros. Since U=0 on both walls,
F_t=0 there. Here t is only a gauge parameter, unrelated to the earlier
outer-wall transverse coordinate or to a shape-deformation parameter.

## 1. Exact residual without division by U

The homogeneous equations for U,v give on U!=0 the identity L_U(v/U)=0.
Let chi=a/D. Product expansion of L_U(chi v/U), followed by cancellation
of all apparent 1/U factors, gives the smooth identity on the ENTIRE shell:

 L_U F_t=R_t,
 R_t=t^2 conj(U)[v Delta a+2 grad a.grad v]/D^2
                         -2t^2 v conj(U)|grad a|^2/D^3.      (1)

Here Delta a=2|grad U|^2-2k^2 a and grad a are actual coefficients.
For a direct check set n=v conj(U). Then grad F_t=grad n/D-n grad a/D^2
and grad a+2iJ=2conj(U)grad U. Expanding a Delta F_t plus
2conj(U)grad U.grad F_t proves(1); equivalently use
grad chi=t^2 grad a/D^2 and cancel
2(n/a)[conj(U)grad U-grad a].grad a=-2v grad conj(U).grad a.
All displayed expressions are smooth for t>0, so the identity extends
through U=0 by continuity. At such a point its right side is zero, but
its nearby concentration is not zero.

For x strictly inside the shell the COMPLETE source formula is

 R_t(x)=-integral_Gamma- h(y)q(y) K_t(x,y)dS_y,
 K_t=t^2 conj(U)[P Delta a+2 grad a.grad_x P]/D^2
                            -2t^2 conj(U)P|grad a|^2/D^3.    (2)

Near the inner wall the limiting traces are those of the actual smooth
response; no pointwise differentiation of a singular boundary integral
at its diagonal is asserted. Formula(2) keeps the original hq everywhere.

## 2. Full-shell signed identity and the missing estimate

Write F_t=A_t+iB_t (these letters are real gauge components, not the
boundary control operator). Integration by parts on the full shell gives

 integral a|grad F_t|^2
   =2 integral J.(B_t grad A_t-A_t grad B_t)
                                -Re integral R_t conj(F_t). (3)

The boundary flux is exactly zero for each fixed t because F_t=0 and
a=0 on both original walls. No source, wall or nodal component has been
deleted: their regularized contribution is in R_t. Both terms on the
right remain. A limit which drops R_t because of its explicit t^2 factor
would need a genuine uniform estimate of the full source integral(2).
The quotient equation from MAIN21 alone does not provide one.

## 3. Actual boundary concentration, already on a liftable control

Consider a compact original wall patch where its material normal trace
r is nonzero. Let n>=0 point INTO the shell, so U=n r_in+O(n^2) and
|r_in|=|r|. Write v=w+O(n), with the actual w. Choose a fixed smooth
nonnegative collar weight psi. Then the normal layer x=n|r|/t gives

 F_t=(w exp(-i arg r_in)/t) x/(1+x^2)+lower terms,
 partial_n F_t=(|r|w exp(-i arg r_in)/t^2)
                                  (1-x^2)/(1+x^2)^2+lower terms.

Consequently the precise one-sided local limit is

 t integral_collar psi a|grad F_t|^2 dV
          ->(pi/8) integral_wall psi(y,0)|r(y)||w(y)|^2 dS. (4)

To justify tails, on this fixed noncritical collar a is comparable to
n^2 and all smooth coefficient derivatives are bounded. The exact
derivative formula preceding(2) bounds the dominant normal derivative
by C/(n^2+t^2), plus C/(n+t). After multiplication by a, squaring,
rescaling and multiplication by t, the first term has an integrable
majorant C x^2/(1+x^2)^2. The second contributes O(t); the mixed term
vanishes by Cauchy--Schwarz. Tangential derivatives are at most C/(n+t)
and contribute O(t) to the rescaled integral. On bounded x intervals
Taylor expansion gives the displayed limit profile uniformly. The real
metric Jacobian tends to its wall value. A fixed tail followed by the
bounded-interval limit proves(4), with no interchange on expanding
intervals lacking a majorant.

The remaining elementary integral equals pi/8:

 integral_0^infinity x^2(1-x^2)^2/(1+x^2)^4 dx
     =integral_0^(pi/2) sin^2 theta cos^2(2theta)dtheta=pi/8.

No assertion of this noncritical formula across every singular zero is
needed for the following diagnostic. For an ACTUAL common translation
v_b=ik(d.b)U-b.grad U, the outer value is w_b=-r(b.nu_+).
Choose a noncritical patch and a constant b for which b.nu_+ is nonzero
there. This gives a strictly positive right side of(4), even though all
its genuine divisor remainders vanish. The full nonnegative weighted
energy is therefore at least c/t for that SAME liftable actual control.

Thus uniform boundedness of this particular full weighted gauge energy
is false even on known matching controls. Any useful signed estimate
must combine the residual/current terms and their boundary concentration,
or subtract justified counterterms. The identity does not refute the
desired real divisor-moment annihilation. It only identifies why this
otherwise smooth global gauge does not supply it by immediate positivity.
Critical outer factors and interior zeros remain in the exact formula(1)
and cannot be dropped in a subsequent renormalized argument.
