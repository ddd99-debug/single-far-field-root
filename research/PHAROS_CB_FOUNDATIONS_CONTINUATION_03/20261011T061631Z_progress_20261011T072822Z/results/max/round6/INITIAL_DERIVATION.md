# Round 6: complete real boundary-control interface

Author: max. Execution backend: PHAROS. Status: UNVERIFIED DERIVATION.
No submission slot is held. This file is an initial calculation, not a fact.

Let the original smooth CB pair satisfy closure(D_-) compactly contained in
D_+, and suppose its prescribed coefficient-one plane-wave far fields agree.
Write U=U_-[p], q=partial_(nu_-)U on Gamma_-, r=partial_(nu_+)U on Gamma_+,
with both normals pointing from the respective material into its own fluid.
Thus U=0 on both complete walls. Put Omega=D_+ minus closure(D_-).
Let G be the outgoing Dirichlet Green function of G_-, with L G=-delta and
L=Delta+k^2. Set P(x,y)=partial_(nu_y)G(x,y), x on Gamma_+, y on Gamma_-.

For real smooth h, the unique outgoing field with inner trace -h q has

    v_h(x)=-integral_(Gamma_-) P(x,y) q(y) h(y) dS_y.

Consequently A h=Im(conjugate(r) v_h) has the real smooth kernel

    a(x,y)=-Im(conjugate(r(x)) q(y) P(x,y)).

The real L2 adjoint, for real f on the COMPLETE Gamma_+, is

    A* f(y)=-Im(q(y) partial_(nu_-) W_f(y)),
    W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

Here W_f is outgoing, zero on Gamma_-, continuous across Gamma_+, and
L W_f=-f conjugate(r) delta_(Gamma_+). Its normal jump, exterior minus
shell with the same nu_+, is -f conjugate(r). No real-frequency interior
inverse is taken.

For the FULL matching map B(h,g)=v_h|Gamma_+ + g r, the real complex-L2
pairing is Re integral B conjugate(lambda). Its adjoint is

    B*lambda=(-Re(q partial_(nu_-) W_lambda), Re(r conjugate(lambda))),
    W_lambda(z)=integral_(Gamma_+) G(z,x) conjugate(lambda(x)) dS_x.

On r!=0, the second component vanishes iff lambda=i r f for real f;
then the first component is A*f. At r=0, this parametrization need not
retain all annihilators. The C-infinity transpose must also allow complex
distributions, including distributions supported at critical zeros.

Exact matching requires v_h in r C-infinity(Gamma_+;R), with sign absorbed
in g. On r!=0 it requires A h=0 and g=-Re(conjugate(r)v_h)/|r|^2. The latter
real function must extend smoothly over the COMPLETE wall. The equation
A h=0, or even that equation plus v_h=0 at r=0, does not by itself certify
smooth divisibility. The solution graph ker B is closed in the product
Frechet space; no closedness of its projection to h is asserted.

## A forced physical annihilator, already stronger than a rank-one restatement

For f=1, W_1=conjugate(U) in Omega and W_1=0 outside closure(D_+).
Indeed this zero-extended shell field has zero inner trace, is outgoing,
and has exactly the source -conjugate(r) delta_(Gamma_+) in G_-.
Outgoing uniqueness identifies it with the displayed Green potential.
Hence A*1=-Im(q conjugate(q))=0. Equivalently Green's identity gives

    integral_(Gamma_+) conjugate(r) v_h
      =integral_(Gamma_-) conjugate(q) v_h
      =-integral_(Gamma_-) h |q|^2 in R.

Thus the real range is ALWAYS contained in the mean-zero subspace.
The original plane source does not rule out every phase-locking
annihilator: the actual matched field itself supplies one.
Full first-order matching additionally forces

    integral_(Gamma_+) g |r|^2 = integral_(Gamma_-) h |q|^2.

This is a control diagnostic at a hypothetical fixed pair, not a
contradiction to that pair and not a same-data deformation theorem.

## Rigid translations retained

For a constant real vector b, translating the actual obstacle gives
U_t(x)=exp(ik t d dot b) U(x-tb). Therefore the Eulerian derivative is
v_b=ik(d dot b)U-b dot grad U. Its inner trace is -(b dot nu_-)q,
and its outer trace is -(b dot nu_+)r. Thus the complete pair
(h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at r=0.
The common far field changes by exp(ik t(d-theta) dot b); equality is
preserved but the data are not generally fixed. The complete-wall balance
above yields integral_(Gamma_+) nu_+|r|^2=integral_(Gamma_-) nu_-|q|^2.

## Next test

Determine whether ker A* consists only of this forced mode, or what
additional modes exist; separately test whether boundary point controls
have strict real rank two. Neither follows from C054's continuation in an
OPEN FLUID source set. Its full proof and Appendix F have been read here.
The first collar defect and its complete-wall pairing are developed next.
