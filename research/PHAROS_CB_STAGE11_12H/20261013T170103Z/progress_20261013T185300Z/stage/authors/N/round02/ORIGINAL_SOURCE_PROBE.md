# A direct resonant-complement test of the actual unit plane

Stage11 N, round02 follow-up to the main's 18:33UTC direction.
AUTHOR_UNVERIFIED, no review or submission. This is a separate direct
source probe beyond the tangent-adjoint question. It records one complete
attempt and its exact failure, not a new original-pair exclusion.

## 1. The executable test and all resonances

Keep the original strict nested pair, Omega, U,q,r,k,d and unit plane
p of DERIVATION Section 1. Accepted ccec61f8b1a236b2 gives the complete
shell Dirichlet eigenspace E_C=ker(Delta_D+k^2). Accepted
a47c11bc04d476f2 supplies a full Dirichlet Laplace eigenbasis and the
physical identities S_+r=p throughout D_+ and S_-q=p in D_-.

Use the L2 inner product (v,w)=integral v conjugate(w), linear in the
first argument, and let Pi be the orthogonal projection onto the ENTIRE
E_C. Define the original-source residual and reduced solution

    g=p-Pi p,
    v=sum_(lambda_j!=k^2) (g,e_j)/(k^2-lambda_j) e_j,
    Lv=g in Omega, v|both walls=0, Pi v=0,                (S1)

where -Delta_D e_j=lambda_j e_j is a complete orthonormal basis, with
all multiplicities. This sum retains the signs of both spectral sides.
It converges in the operator graph norm because the spectrum has a
positive gap from k^2 after its full finite-dimensional eigenspace is
projected out. Elliptic regularity on the smooth shell makes v smooth
up to both walls. This is a mathematical inhomogeneous test, not an
extra physical illumination.

No resonant physical mode is removed: E_C is present in Pi, and every
solution of Lv=g is v+e with e in E_C. The formulas below are unchanged
by adding such an e. The complementary convention merely selects one
test. Put q_v=partial_nu- v and r_v=partial_nu+ v.

One has g!=0. If p=Pi p in L2, equality of smooth functions in Omega
would make p have zero trace on both walls, contradicting |p|=1 there.
The exact positive source separation is

    D_p=||g||_2^2=integral_Omega p conjugate(g)>0.          (S2)

This is an elementary finite-eigenspace source separation, not the
stronger unverified N37 phase-load separation. N37 is not used.

## 2. Complete carrying boundary pairing

Green's identity between p and conjugate(v), with shell normals
-nu_- and nu_+, yields

    D_p=integral_Gamma+ p conjugate(r_v)
                      -integral_Gamma- p conjugate(q_v).  (S3)

There is no normal derivative of p term since v has zero trace.
Adding e in E_C to v changes the right side by the boundary Green
pairing of two homogeneous fields and hence by zero. This verifies
directly that (S3) retains the whole resonant ambiguity.

Set Phi_k(z)=exp(ik|z|)/(4pi|z|), define S_j using this kernel, and put

    V_g(y)=integral_Omega Phi_k(y-x)conjugate(g(x))dx.     (S4)

The full zero extension of conjugate(v) satisfies

    L conjugate(v)_0=conjugate(g)1_Omega
          +conjugate(q_v)delta_Gamma-
          -conjugate(r_v)delta_Gamma+.

Consequently, on all three regions with the continuous wall traces,

    conjugate(v)_0=S_+conjugate(r_v)
                    -S_-conjugate(q_v)-V_g.             (S5)

The volume potential in (S5) is essential. Formula (S5) can also be
proved by applying L to both sides and outgoing uniqueness to their
difference; both sides are outgoing outside a large ball, and the
compact zero extension is zero there. It invokes no material extension
of either original total field.

Substitute the actual source p=S_+r on Gamma_+ and p=S_-q on Gamma_-
into (S3), using symmetry of Phi_k (bilinear layer reciprocity):

    D_p=integral_Gamma+ r S_+conjugate(r_v)
                      -integral_Gamma- q S_-conjugate(q_v).

On Gamma_+, (S5) gives S_+conjugate(r_v)=S_-conjugate(q_v)+V_g.
The remaining cross-surface term is

    integral_Gamma+ r S_-conjugate(q_v)
       =integral_Gamma- conjugate(q_v) S_+r
       =integral_Gamma- conjugate(q_v) S_-q
       =integral_Gamma- q S_-conjugate(q_v),

where the middle equality is the SAME original pair's whole inner
source identity. Thus the exact residual is

    D_p=integral_Gamma+ r(y)V_g(y)dS_y
       =integral_Omega S_+r(x)conjugate(g(x))dx
       =integral_Omega p(x)conjugate(g(x))dx.             (S6)

All single-layer self and cross terms are retained until their actual
reciprocity cancellation. The surviving volume term equals the positive
gap itself. A claimed cancellation of the complete conormal pairing
would incorrectly omit V_g from the inhomogeneous representation (S5).

## 3. An exact angular coefficient beyond the adjoint's backward zero

The outgoing volume field V_g has FF4 far field

    A_g(theta)=integral_Omega exp(-ik theta.x)conjugate(g(x))dx,
    A_g(-d)=D_p>0.                                      (S7)

Thus this direct source test has a forced nonzero backward coefficient,
unlike the adjoint potentials in ccec. The forcing is the actual
unit-plane projection, not an arbitrary smooth density. It is a
mathematical field with LV_g=-conjugate(g) in Omega, and therefore
cannot be inserted into a homogeneous outgoing-control identity there.

The full radiation split of (S6) can be made explicit. Put

    c_k=k/(16pi^2),
    C_k(z)=cos(k|z|)/(4pi|z|), H_k(z)=sin(k|z|)/(4pi|z|),
    I_C=integral_Gamma+ r(y) integral_Omega
                                  C_k(y-x)conjugate(g(x))dx dS_y,
    I_ang=integral_S2 F(-theta) A_g(theta)dS_theta.

Here F(theta)=-integral_Gamma+ exp(-ik theta.y)r(y)dS_y is the
ORIGINAL common full far field. The elementary complete sphere
identity H_k(y-x)=c_k integral_S2 exp(ik theta.(y-x))dS_theta gives

    integral_Gamma+ r V_g=I_C-i c_k I_ang,
    D_p=Re I_C+c_k Im I_ang,
    0=Im I_C-c_k Re I_ang.                               (S8)

There is no finite angular truncation. I_ang is a bilinear cross
pairing of two different fields; it is not ||A_g||^2 or ||F||^2.
Its absolute bound c_k||F||_2||A_g||_2 is in the same direction and
supplies no contradiction to D_p>0. The real-kernel term I_C retains
both the actual complex conormal r and the full projected source g.

## 4. Result of the direct attempt and a concrete next criterion

This probe is executable from the original geometry and actual p:
form its full shell spectral projection, solve exactly (S1), and keep
the complete conormal and volume response. It obtains a positive gap
and the nonzero angular value (S7) without using any adjoint range
endpoint or symmetry hypothesis.

It does NOT currently advance the source contradiction: (S6) is an
identity returning the same positive gap. A sufficient next statement
would be an independently justified estimate

    Re integral_Gamma+ r V_g <= c D_p for some c<1         (S9)

on the same original source and exact g. Equivalently, (S8) gives the
two explicit terms that such an estimate must control. No such bound
follows from the reduced-resolvent norm, a positive projection gap,
or radiation positivity. Without a new physical inequality, treating
(S9) as another version of the endpoint would be circular.

The executable first test is therefore COMPLETE and NEGATIVE as an
automatic consumer: the full inhomogeneous layer formula forces the
missing source term to equal D_p. Do not repeat (S1)--(S6) as a new
proof. A future attack would need a genuine mechanism for (S9), or a
different source test whose complete response has an independently
controlled sign. No such mechanism is certified in this round.

This audit is consistent with the source-cost warnings of accepted
4cd51a75ed22d09d (statement read as an overlap check); its different
modulation theorem is not a premise here. Main's 18:40UTC finite-plane
rank/shell-count advice was also read as exposed UNVERIFIED direction.
For the general nonsymmetric single-plane case its stated m>=2 limit
does not supply (S9). No extra incidence or symmetry is inferred.

General N/CB remains OPEN. This is an additional recorded direct-source
attempt, not a second fact candidate or a claim that the original
matching pair can exist.
