# D1 continuation02 — fixed-source resolvent derivative and spectral residue

AUTHOR / UNVERIFIED working derivation. Same Stage08, original D1 helper
home and quota override. No native submission, descendants, mathematical
computation, or new physical incident data. Earlier bodies are preserved.

## First actual formulas

Fix one original own exterior G_j and its actual filled source
f_j=1_(O_j) U_j, extended by zero into G_j minus O_j. Write
M_j=||f_j||^2 and a=k^2. The source and its coefficient-one plane
p=exp(ik d.x) remain FIXED as the mathematical parameter varies.
Let A_j be the nonnegative self-adjoint Dirichlet Laplacian on the whole
G_j. For z outside [0,infinity), set

    Z_j(z)=(A_j-z)^(-1) f_j,
    Sigma_j(z)=(f_j,Z_j(z))
              =integral_[0,infinity) dmu_j(t)/(t-z).

The inner product is conjugate-linear in the first entry. The complete
filled-shell eigencondition gives f_j in H_0^1(G_j) and the two exact
moments

    integral dmu_j=M_j,
    integral t dmu_j=||grad f_j||^2=a M_j.

For wave parameter kappa=i tau, tau>0, put s=tau^2. Then

    Sigma_j(-s)>M_j/(a+s),
    Sigma_j'(-s)=||Z_j(-s)||^2> M_j/(a+s)^2

when M_j>0. The exact first comparison residue is

    Sigma_j(-s)-M_j/(a+s)
      =1/(a+s)^2 integral (t-a)^2/(t+s) dmu_j(t).       (I)

In the upper ENERGY half-plane the derivative is instead

    Sigma_j'(z)=(Z_j(conjugate(z)),Z_j(z)),
    Im Sigma_j(z)/(Im z)=||Z_j(z)||^2.                 (II)

Thus the derivative is not the positive norm in (II) off the negative
real energy axis. At the original real frequency the outgoing limit has

    Im Sigma_j(a+i0)=k/(16 pi^2) ||B_j||^2,
    M_j=B_j(d)-i k/(8 pi^2) integral B_j conjugate(F_j).(III)

B_j is the far field of the NEW forced test at k; (III) retains the
original unit-plane term. Equality of F_1 and F_2 does not identify B_1
and B_2. The full derivation, real-axis residue, and resonance audit are
being developed below. Every new assertion remains author-unverified.
