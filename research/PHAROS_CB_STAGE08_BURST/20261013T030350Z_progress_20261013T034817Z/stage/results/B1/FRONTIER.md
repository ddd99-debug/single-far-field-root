# B1 frontier — first saved before 03:15:50; updated at the 03:30:50 checkpoint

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

The complete candidate is now saved in PROOF.md. The nominal order-q coefficient cancels when q is even; the universal order bound is q-1. In the explicit angular-integral normalization of PROOF (2.7), put (n+1)_a=(n+1)...(n+a). The principal coefficients are

    q=2r: c_(q-1)=(-1)^(r-1)n(n+q)tau/[4^(r-1)(n+1)_(q-1)],
    q=2r+1: c_(q-1)=(-1)^(r+1)n(n+q)G_alpha/[2*4^r(n+1)_(q-1)],
    G_alpha=epsilon sin(alpha)kappa1+(1-epsilon cos(alpha))kappa2
                       +2(epsilon f_2,2-f_1,2), epsilon=(-1)^p.

Both formulas have complete finite-sum derivations in section 3. Section 2 supplies every lower coefficient as a finite noncommuting operator sum, retaining all curvature/twist derivatives and both full wall substitutions. The order can drop where the displayed coefficient vanishes; no singular point is discarded. These formulas remain UNVERIFIED candidates.

For a regular scalar equation L_n=sum_(a=0)^r c_a(s)partial_s^a with c_r nowhere zero, the actual transport is Y'=B_n(s)Y, Y=(A,...,A^(r-1)); closed-loop necessity is (M_n-I)Y(0)=0 with M_n'=B_n M_n, M_n(0)=I. Its determinant is exp(-integral c_(r-1)/c_r). Singular c_r requires smooth matching, not division or omission of points.

Two-phase consumer: either a single n has two linearly independent periodic amplitudes, or two distinct leading degrees have nonzero periodic amplitudes after a constant real phase cancellation. A one-dimensional amplitude kernel at one degree alone does not lock the full field's phase. A uniform bound sum_(n in q*N) dim ker_per(L_n)<=1 would exclude the original pair.

First unpaid arrow: prove such a restrictive dimension/spectral condition from arbitrary actual wall geometry and the complete original incident response. Existing geometry gives no such bound. Normal-frame holonomy alone is a coordinate transition and cannot pay it.

C044 S and N have been read in full. C075's statement, general recurrence, orthogonal calculation and entire carried C033 proof have been read; circular unrelated modules remain outside the read scope. Pinned fact_search works without an explicit project argument; passing the absolute project path returned an error. Accepted e134fee5ad2d6fa8 is the existing orthogonal subclass, not a general-angle bridge. B2 and R2 drafts were read at 03:19:04 UTC and exposure is recorded in SOURCE_LEDGER.md. Their agreement is not verification. No computation.

The physical source interface now explicitly retains the first new resonant-amplitude current term n*q*(n+q) Im(conj(A)B)t^(2n+q-3)dt. Thus locking A alone does not force the full source current flat. Direct user cutoff 03:33:50.871359 UTC remains in force for this helper despite a file-carried claimed cancellation; no new stage or continuation is started.
