# Beyond the repaired second jet: actual attempted continuation

Update after this attack was first recorded: P3.md now proves the full higher-order flux identity and constructs one compatible all-order formal sequence. Attempt 1's initially open induction is resolved there. The global entire-incidence convergence question and the exact singularity countertest below remain open and valid, respectively. This file retains the actual earlier attack order rather than replacing it with a retrospective narrative.

The infinite entire q2 construction in P2 repairs both wall equations, both source reproductions and the full outgoing far-field second derivatives. It changes the second incident derivative by a specified entire Helmholtz field and retains q_1=p. It does not make the far-field difference zero at any nonzero parameter.

## Attempt 1: recursively correct the entire incident Taylor coefficients

At each finite order, the coefficient of the new real wall displacement multiplies the base normal kappa_R Psi. Its l=1 shell compatibility map is the five-real-dimensional map

    eta -> integral theta Psi eta,

whose image in C³ is Im c_x=Re c_y. The missing real component is the flux relation obtained by differentiating the exact real Helmholtz Green identity. At second order P2 proves this compatibility and solves it explicitly. At higher orders the required algebra also contains derivatives of the lower shape and source jets; it must be derived, not assumed automatically zero from second order. No higher-order induction is claimed here.

Even a correct finite-order induction would not prove the necessary convergence in a space of globally entire incidences. Products at order n increase angular exponential type; a bound C_n B_n^l/l! on each separate jet, with B_n growing with n, is insufficient for a uniform nonzero parameter interval. A local analytic-boundary implicit function theorem supplies neither this entire-incidence bound nor outgoing continuation to spatial infinity.

## Exact hostile test of that convergence implication

Let d be the original unit direction and, for real t>0, define away from x=-d/t

    E(t,x)=exp(i[sqrt(1+2t d.dot.x+t² x.dot.x)-1]/t)
                       /sqrt(1+2t d.dot.x+t² x.dot.x),
    E(0,x)=exp(i d.dot.x).

For each fixed compact set in x, the square root branch equal to one at t=0 makes E analytic in t near zero. Each Taylor coefficient is a polynomial in x times exp(i d.dot.x), hence is entire on C³. For t>0,

    E(t,x)=exp(-i/t) exp(i|x+d/t|)/(t|x+d/t|).

It solves (Delta+1)E=0 away from its actual point source. Differentiating near t=0 shows that EVERY Taylor coefficient solves the homogeneous Helmholtz equation globally, by analyticity in x. Nevertheless for EVERY t>0 the sum has a nonremovable real singularity at x=-d/t. Its leading modulus is 1/(t|x+d/t|). Thus even convergent compact-local parameter series with globally entire Helmholtz Taylor coefficients do not ensure globally entire incidence at a nonzero parameter.

This is an exact countertest of a proposed analytic implication, not a sound-soft obstacle pair: it supplies no two zero walls and is not substituted for the original plane. It identifies a concrete danger in the current repair: an incident singularity can enter from spatial infinity while remaining invisible at every fixed finite jet at t=0. The failure is separate from the original outgoing scattered field, whose permitted singularities must stay inside the obstacles.

## Attempt 2: an isospectral shell implicit function argument

The base annular eigenspace has real dimension three. A finite-dimensional spectral reduction of a smoothly deformed shell produces a real symmetric 3 by 3 matrix. Five independent real quadratic wall controls can adjust its xx,xy,yy,xz,yz entries, leaving the zz eigenvalue free. This suggests a shell eigenfunction construction with two exact zero walls and an eigenvalue of multiplicity at least two. The moment rank needed at first order is the same explicit rank-five map above.

That shell construction does not provide the required global entire-plus-outgoing decomposition. An eigenfunction analytic up to an analytic outer wall can continue only locally without additional estimates; it may develop an exterior singularity, exactly the kind of issue exhibited by E. I therefore do not accept an isospectral shell IFT as a physical counterpair or as a proof of convergence of P2's entire incident correction. This is a substantive failed bridge, not a restriction imposed on the original obstacles.

The next executable mathematical issue is a global estimate on the regular spherical coefficients of a corrected nonlinear field, uniform on one nonzero parameter interval and on every spatial compact, together with both complete real zero walls. Alternatively a method can construct one exact coefficient-one-plane pair directly. Neither estimate nor exact pair has been obtained in this phase.
