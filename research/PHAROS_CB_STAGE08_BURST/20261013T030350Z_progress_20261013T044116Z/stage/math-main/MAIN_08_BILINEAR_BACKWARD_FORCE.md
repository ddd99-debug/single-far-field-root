# Whole original-wall bilinear force and both source quadratures

Main personal derivation, 2026-10-13 04:34 UTC. AUTHOR/UNVERIFIED. No
novelty or acceptance claim. Fact_search for bilinear force/backward
pressure was performed; accepted edce6d1507222d53 supplies the complete
compact-source and sesquilinear force conventions. This note derives a
different, unconjugated pairing, retaining the same physical field.

Let U=p+s in the actual connected own exterior, p=exp(ikd.x), Gamma
the entire compact smooth sound-soft wall, nu material-outward, and
q=partial_nu U. Put F_b=F(-d), delta=d.nu. No new incidence is used.

## 1. Exact unconjugated force

For a real constant e, let v=partial_e U. Apply unconjugated Green to
U,v in G intersect B_R. The outward fluid normal on Gamma is -nu.
Since U=0 and v=(e.nu)q on the whole wall,

 int_Gamma(e.nu)q^2
  =-int_S_R[U partial_R v-v partial_R U].                    (M8.1)

Write W_R(f,g)=int_S_R(f partial_R g-g partial_R f). Since
v=ik(d.e)p+partial_e s, the right-side sphere form is

 W_R(U,v)=W_R(p,partial_e s)-ik(d.e)W_R(p,s)
                                      +W_R(s,partial_e s).

For any compact-source outgoing field z, Green's distributional formula
with L Phi_k=-delta gives W_R(p,z)=-F_z(-d). This also follows directly
by integrating the complete source representation; for derivatives of
s use the derivative of its compact source distribution. Thus
F_(partial_e s)(omega)=ik(e.omega)F(omega), and

 W_R(p,partial_e s)=ik(d.e)F_b,
 W_R(p,s)=-F_b.

The last form W_R(s,partial_e s) is independent of R outside the walls
and tends to zero: the equal outgoing ik leading terms cancel and the
remaining integrand is O(R^-3). The compact-source representation supplies
the differentiated asymptotics needed here. It therefore vanishes exactly.
Equation (M8.1) proves the complete vector identity

                  int_Gamma nu q^2=-2ik F_b d.              (M8.2)

The sign uses the material-outward normal. It is not the conjugated force
int nu|q|^2=-2gamma k int(d-omega)|F|^2 from edce. Both are retained.
In particular every transverse component of the bilinear force is zero,
while the longitudinal bilinear component is fixed by the BACKWARD value
of the same measured column, not by added physical data.

## 2. Complete two-quadrature pressure matrices

Set a=Re q, b=Im q, z=(a,b)^T and define finite real symmetric matrices

 B=int_Gamma delta z z^T,
 Q_+=int_(delta>0)delta z z^T,
 Q_-=int_(delta<0)(-delta) z z^T,
 A=Q_++Q_-=int_Gamma|delta| z z^T.

Then B=Q_+-Q_-, tr B=-Fwd, and, with c=-2ikF_b,

 B=(1/2)[[-Fwd+Re c, Im c],[Im c,-Fwd-Re c]],
 spec(B)={-Fwd/2+k|F_b|,-Fwd/2-k|F_b|}.                    (M8.3)

Every real phase force follows from this one measured matrix: if
w_theta=Re(exp(-i theta)U), its density is
q_theta=a cos theta+b sin theta and
int delta q_theta^2=(cos theta,sin theta) B (cos theta,sin theta)^T.
No imaginary phase information is discarded in the signed pressure.

Both Q_+ and Q_- are POSITIVE DEFINITE for the actual complete wall.
The height d.x has maximum and minimum, providing nonempty open wall
patches with delta>0 and delta<0. If a nonzero real vector h had
h^T Q_+h=0, continuity and nonnegativity would force h.z=0 throughout
the positive patch. The corresponding real phase of U then has zero
Dirichlet and Neumann data there, hence is zero throughout its connected
own exterior by the open-patch Cauchy/continuation mechanism. Its nonzero
unit-plane sine/cosine at infinity forbids this. The negative patch gives
the other case. This uses no all-points finite-jet theorem or uniform
geometry constant from the presently reviewed candidate.

Consequently eta_*=min(lambda_min Q_+,lambda_min Q_-)>0 for this
fixed original field. Since A-2eta_*I +/-B=2(Q_+/- -eta_*I)>=0,
diagonalizing B and summing its two diagonal inequalities yields

 A_d:=int|delta||q|^2=tr A
  >=| -Fwd/2+k|F_b| |+| -Fwd/2-k|F_b| |+4eta_*
  =max(Fwd,2k|F_b|)+4eta_*.                                (M8.4)

The notation Q_+/- in the preceding line means Q_+ for the plus sign
and Q_- for the minus sign. There is no assertion that A and B commute;
the diagonal argument is valid without that assumption. This is a strict
actual-source improvement of the scalar unsigned-force inequalities,
with an explicitly defined pair-dependent positive remainder.

## 3. Full translation cost and the unpaid comparison

For the legal translation pair X=d,a_scalar=0 there is no volume strain
or scalar potential. Its complete negative wall cost is

 N_translation=int delta_-|q|^2=tr Q_-=(A_d+Fwd)/2
  >=[Fwd+max(Fwd,2k|F_b|)]/2+2eta_*>Fwd.                    (M8.5)

This is consistent with the accepted complete budget and with C1's
positive fixed background. It quantifies an original source cost; it
does not pay an upper bound or select a favorable sign for a different
compact connection. Such a connection still has its entire signed
compact correction and all original wall terms.

An equal-data pair has the same B, Fwd and F_b on both walls but different
positive Q_+,Q_- and eta_* in general. Two same measured signed matrices
plus two positive unsigned costs are compatible at the level derived
here. No equality of the densities, no absence of hidden fluid, and no
N/X/CB/SC uniqueness follows. G2 may use this complete quadrature matrix
as an additional constraint in its actual cubic-pressure moment analysis;
C2 may use it only with the full differential/source compatibility paid.
