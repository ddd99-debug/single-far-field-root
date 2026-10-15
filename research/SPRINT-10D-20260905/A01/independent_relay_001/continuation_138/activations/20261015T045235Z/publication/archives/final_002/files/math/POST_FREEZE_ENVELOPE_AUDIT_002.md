# Bounded post-freeze audit: closed components and extended-value comparison

Status: AUTHOR_RESEARCH only. Packet 002 is frozen and has been submitted once by the coordinator to the installed native verifier at approximately 06:37Z. No verdict has yet been received. This note does not amend the submitted proof and is not an independent review.

## Exact test of closedness and purity

The zero set is the underlying reduced analytic set Z={W=Wsharp=0} in C_mu x C*_t. At every ambient point, a nonzero local defining function has a finite local root description after a generic linear coordinate change. The finite monodromy cycles give finitely many nonconstant branch disks through the point. Restricting the other defining function to each such disk either kills the entire branch or leaves only an isolated zero after shrinking. An infinite sequence of isolated intersections converging to that point would instead force the restriction identically zero, so it would be a retained branch. There can therefore be no unaccounted accumulation of isolated common zeros at a point of Z_1, and no accumulation of one-dimensional branches at an isolated point outside Z_1.

It follows locally that Z_1 is a finite union of retained analytic branches and is closed. Its small connected branch neighborhoods are relatively open neighborhoods in Z_1. The connected component containing the physical germ consequently contains all branches at each of its points, is relatively open in Z_1, and is analytic and pure one-dimensional there. It is also topologically closed in Z_1, as every connected component is. Since Z_1 is closed in the punctured ambient manifold, so is this component. None of these assertions concerns closedness after t=0 is added. Embedded scheme-theoretic points are irrelevant because the argument uses an analytic zero set, not a nonreduced analytic scheme.

The maximization step uses this ambient relative closedness, not closedness of an arbitrary parametrized image or of a chosen continuation path. Every nonzero limit over a closed base disk remains in C; the only possible missing limits have t=0. This is exactly what the compact disk proof requires.

## Explicit continuous majorants for an extended-valued envelope

For completeness, the standard continuous-majorant approximation mentioned in Section 7 has the following concrete construction. Let K be a boundary circle with its metric d, and let u:K->[-infinity,B] be upper semicontinuous, where B is finite. For integer n>=1 define

    v_n(x)=sup_(y in K) [max(u(y),-n)-n d(x,y)].

Each v_n is finite and n-Lipschitz, hence continuous. It majorizes u (take y=x), is bounded above by max(B,-1), and decreases as n increases, since both terms in brackets decrease. Its pointwise limit is u. To check the last assertion, if v_n(x) stayed above u(x)+epsilon, select nearly maximizing y_n. The common upper bound forces d(x,y_n)->0 whenever that lower level is finite. Upper semicontinuity then forces the bracket's limsup to be at most u(x), a contradiction. If u(x)=-infinity, the same argument applied to any finite proposed limiting lower level gives a contradiction, since both u(y_n) and -n tend to -infinity.

Let h_n be the Poisson harmonic extension of v_n to the disk, continuous on its closure. Section 7's dilation argument permits this exact kind of harmonic comparison, so u(center)<=h_n(center)=the circle mean of v_n. Decreasing convergence after subtracting the finite common upper bound gives

    u(center)<=circle mean of u,

with the integral allowed initially to be -infinity. This supplies the sub-mean property at every center and radius. It does not assume every fiber is nonempty or that u is finite everywhere.

## No hidden local-integrability assumption

The nonempty curve provides at least one mu_* with u(mu_*) finite. The global upper bound on u and the preceding sub-mean inequality imply, on every circle centered at mu_*, that the mean of its negative part is finite and bounded uniformly by max(B,0)-u(mu_*). Integrating these inequalities in the radius gives local integrability on every disk centered at mu_*, and these disks cover the plane. Thus the extended-valued envelope is locally integrable before its distributional Laplacian is used.

One may then obtain its nonnegative distributional Laplacian by smoothing with positive radial kernels: the sub-mean inequalities persist under smoothing, and the small-radius Taylor formula makes the smooth Laplacians nonnegative. Local L1 convergence passes this property to the distributional limit. The usual circle-mean formula follows from the smooth formula by approximation; any positive Laplacian mass in a fixed disk forces logarithmic growth of the means on larger circles. The uniform upper bound rules that out, so the Laplacian is zero. The harmonic representative agrees everywhere with u: sub-mean comparison gives u no larger than that representative, while upper semicontinuity and almost-everywhere agreement give the reverse inequality. Harmonic Liouville then gives the finite constant used in the proof.

These details confirm the extended-value harmonic-comparison step in the submitted packet rather than replacing it with a proper-projection theorem. They expose no new hypothesis. No actual counterexample or gap was found in this bounded author check. The entire target remains pending the actual independent native verdict.
