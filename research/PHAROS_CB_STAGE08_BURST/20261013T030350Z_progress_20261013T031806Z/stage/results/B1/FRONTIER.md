# B1 frontier — 2026-10-13, before the 03:15:50 deadline

Scope: an arbitrary exposed smooth CLOSED transverse curve of the actual original same-plane pair, constant sector angle alpha=p*pi/q, gcd(p,q)=1, 0<p<q, and arbitrary first normal order n in q*N. Both real phase projections are retained. Advice/candidate only; no native submission.

First actual formula is saved in PROOF.md. In the periodic frame attached to the two walls, put rho=kappa1 X+kappa2 Y, J=-Y partial_X+X partial_Y, D=partial_s-tau J and beta=D rho. Then

    Delta=Delta_perp-(1-rho)^(-1) kappa.grad
          +(1-rho)^(-2) D^2 +(1-rho)^(-3) beta D.

For j>n its exact normal-degree source is the finite expression

    F[j-2] = sum_(l=n)^(j-1) rho^(j-l-1) kappa.grad P_l
      -sum_(l=n)^(j-2) (j-l-1)rho^(j-l-2)D^2 P_l
      -sum_(l=n)^(j-3) binom(j-l-1,2)rho^(j-l-3) beta D P_l
      -k^2 P_(j-2).

Together with both FULL graph substitutions, this computes the first resonant real scalar differential operator L_n A=0 at j=n+q. It is the C075 mechanism, not a new accepted fact. I am expanding it as a finite sum of operator compositions so no unspecified lower-state residual is hidden.

New candidate refinement being checked: the nominal order-q coefficient cancels when q is even; the universal order bound is therefore q-1. All highest-order tangential terms at even q come from repeated radial inversions and have zero resonant boundary defect. This does not make the remaining coefficient nonzero.

For a regular scalar equation L_n=sum_(a=0)^r c_a(s)partial_s^a with c_r nowhere zero, the actual transport is Y'=B_n(s)Y, Y=(A,...,A^(r-1)); closed-loop necessity is (M_n-I)Y(0)=0 with M_n'=B_n M_n, M_n(0)=I. Its determinant is exp(-integral c_(r-1)/c_r). Singular c_r requires smooth matching, not division or omission of points.

Two-phase consumer: either a single n has two linearly independent periodic amplitudes, or two distinct leading degrees have nonzero periodic amplitudes after a constant real phase cancellation. A one-dimensional amplitude kernel at one degree alone does not lock the full field's phase. A uniform bound sum_(n in q*N) dim ker_per(L_n)<=1 would exclude the original pair.

First unpaid arrow: prove such a restrictive dimension/spectral condition from arbitrary actual wall geometry and the complete original incident response. Existing geometry gives no such bound. Normal-frame holonomy alone is a coordinate transition and cannot pay it.

C044 S and N have been read in full. C075 statement and its general recurrence/zero-matching modules have been read; remaining carrying modules are being read. Pinned fact_search works without an explicit project argument; passing the absolute project path returned an error. Accepted e134fee5ad2d6fa8 is the existing orthogonal subclass, not a general-angle bridge. No computation or sibling exposure so far.
