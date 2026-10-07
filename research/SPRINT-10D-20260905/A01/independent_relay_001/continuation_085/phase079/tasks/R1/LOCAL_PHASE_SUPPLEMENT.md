# Local phase proof supplement: quantitative fiber bound and layer trace

This supplements, without changing, LOCAL_PHASE_STATEMENT_v1 and LOCAL_PHASE_PROOF_v1. Author candidate, not independent verification. The fixed-C, fixed-D2 scope is unchanged.

## Quantitative real-linear version of Lemma 4

R2 independently suggested the following equivalent strengthening after R1's complete v1 proof had been written. Put b=4pi U(z)G_2(x_0,z). The real matrix with columns q and -b is

    A=[[Re q,-Re b],[Im q,-Im b]],
    det A=-Im(b conjugate(q))=-4pi B(z)!=0.

For real s,a, identify qs-ba with a vector in R^2. If M=||A^-1||_(1->1), then

    |s|+|a| <= M (|Re(qs-ba)|+|Im(qs-ba)|)
             <= 2M |qs-ba|.

Thus kappa=(2M)^-1>0 gives |qs-ba|>=kappa(|s|+|a|). From the actual unmultiplied local expansion and a finite constant K,

    |U_(2,a)(x_0+s n)-(qs-ba)|<=K(|s|+a)^2.

Consequently whenever a>0 and |s|+a<kappa/(2K),

    |U_(2,a)(x_0+s n)|>=kappa(|s|+a)/2>0.

This is a genuine LOCAL field lower bound. It does not give a far-field norm lower bound or a uniform geometry-independent constant. The real absorption proof in v1 already establishes the required zero exclusion without this supplement.

## Layer continuity used in Lemma 3

For completeness, an L^2 density in the exact sphere equation produces an H^1-local single-layer potential on both sides with matching H^(1/2) trace. For the static sphere this follows directly from its degree-l trace multiplier 1/(2l+1) and radial harmonic factors r^l inside and r^(-l-1) outside: integrating their gradients and values over a fixed collar gives a constant times a weighted coefficient sum bounded by the density L^2 norm. Smooth finite harmonic sums approximate the density, so continuity of their traces passes to the H^(1/2) limit. The Helmholtz-minus-static kernel and the regular obstacle Green part are smoother; their bounded value/first derivative kernels give the corresponding local H^1 and trace control directly. Rescaling yields the same assertion on the physical sphere of each positive radius a. Thus the exact boundary equation in v1 supplies the actual zero trace required by exterior uniqueness. No unproved classical pointwise trace is imposed on a merely L^2 trial density.
