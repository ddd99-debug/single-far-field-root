# Initial three-weight design: preserved independent finding

Recorded on 2026-09-08 UTC from the root's initial construction message.
This record is separate from the subsequent four-weight construction.
No native request was made by this reviewer and no frozen author source
was changed. The initial proposal was an operator model, not a physical
obstacle construction.

Write d=(0,0,1), x=omega_1, y=omega_2, t=omega_3, c=1/(4pi),
C=cos(theta), S=sin(theta), z=exp(i theta)-1, 0<theta<pi/4.
Let P_0 g=c integral g, H=I+z P_0, and

    P g=g+c[(C-1) integral g+iS integral t g].

For A=exp(Delta_(S^2)), s=q-k and small positive epsilon, the initial
design was

    w_1=x+s t, w_2=y, w_3=s,
    K_0(q)=epsilon/(1+s^2) sum_(j=1)^3 M_(w_j) A M_(w_j),
    K(q)=P^(-dagger)K_0(q)P^(-1),
    S_1=H^2, S_2(q)=H exp(iK(q)) H.

The reviewer checked the stated weak properties: unitary real-frequency
families, analytic smoothing perturbations of the identity, reciprocity
for Jg(omega)=conj(g(-omega)), and a unique matching Dirac column
(q,e)=(k,d). The distribution null space follows from the positive
weighted harmonic quadratic form, and is span{delta_d,delta_(-d)} for
K_0(k), and zero at other real q. P makes only delta_d a matching
Dirac direction of S_1 and S_2. The common column is nonzero.

There is, however, a joint first-order limitation. For a tangent vector
v=(v_x,v_y,0) at d define the distribution

    delta'_v(phi)=d/dh phi(e(h))|_(h=0), e'(0)=v.

Then x delta'_v=v_x delta_d and y delta'_v=v_y delta_d. Also
H delta'_v=P delta'_v=delta'_v because the derivative of t at d and
the mass derivative both vanish. Direct differentiation gives

    K_0'(k)delta_d=epsilon x A delta_d,
    K_0(k)delta'_v=epsilon(v_x x+v_y y)A delta_d.

Let Phi(K)=(exp(iK)-I)/K, with Phi(0)=i. For ||K||<1 this is a
bounded invertible operator on L^2. At the matching column the joint
derivative in frequency speed alpha and tangent direction v is a
fixed invertible output factor applied to

    epsilon[(alpha+v_x)x+v_y y]A delta_d.

Thus the nonzero joint direction (alpha,v_x,v_y)=(1,-1,0) has zero
first derivative. One explicit path is q=k+h and
e(h)=(-h,0,sqrt(1-h^2)). Fixed-direction frequency derivatives and
nonzero fixed-frequency tangent derivatives remain individually
nonzero, and exact matching remains isolated; the failure concerns
this stronger joint first-order requirement.

The root subsequently identified a physical generalized-eigenvector
compatibility argument excluding a joint zero derivative with
alpha!=0 for a hypothetical actual obstacle pair. The root therefore
strengthened the design to four weights. The finding above is an
actual limitation of the initial design relative to that stronger
test, not a native-verifier rejection or a counterexample to physical
obstacle uniqueness.
