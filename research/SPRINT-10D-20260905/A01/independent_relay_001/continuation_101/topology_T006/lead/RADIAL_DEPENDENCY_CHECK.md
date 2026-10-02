# Complete fixed-radius radial estimate used in the restricted tests

This is a reconstruction of the exact estimate in C095 v003 analytic_foundations.tex, lemma an:radial-asymptotics, whose complete proof was read. It is a reused dependency, not a new C101 theorem. The independent boundary packet can check the argument here without treating a DLMF page or historical verdict as a proof.

For integer l>=0, the radial Helmholtz equation is r^2 v''+2r v'+(r^2-l(l+1))v=0. Its regular and irregular solutions in the normalization j0=sin r/r, y0=-cos r/r have convergent series

    j_l(r)=r^l/(2l+1)!! sum_(m>=0)
             (-r^2/2)^m/[m! product_(h=1)^m(2l+2h+1)],

    y_l(r)=-(2l-1)!! r^(-l-1) sum_(m>=0)
             (-r^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].

Empty products are one and (-1)!!=1. Substituting either Frobenius series gives the displayed coefficient recurrence. The l=0 formulas and the three-term degree recurrence fix the normalizations and identify these actual spherical Bessel solutions; no unchosen homogeneous regular term is added to y_l.

On |r|<=R, the ratio of successive absolute terms in the regular sum is at most R^2/[2(2l+3)]. For the irregular sum, l>=1 and every m>=1 obey m|2l-2m+1|>=l; hence its successive ratio is at most R^2/(2l). For sufficiently large l these are <1, and the sum after the initial term is at most r_l/(1-r_l)=O(1/l). Derivatives of a fixed order are controlled on a larger compact set by Cauchy's estimate. For the first logarithmic derivative one may directly use sum m r_l^m=O(1/l). Consequently, uniformly on a fixed compact set avoiding zero,

    j_l(r)=r^l/(2l+1)!! [1+O(1/l)],
    y_l(r)=-(2l-1)!! r^(-l-1)[1+O(1/l)],
    H_l'(r)/H_l(r)=-(l+1)/r+O(1/l), H_l=j_l+i y_l.

The j_l/y_l ratio is factorially small there. For fixed positive a<b it follows that Re[H_l(b)/H_l(a)] is asymptotic to (a/b)^(l+1), its imaginary part is lower order than that, and the full ratio is O((a/b)^(l+1)). The same regular series bounds the plane mismatch coefficients by C sqrt(l+1) b^l/(2l+1)!! in orthonormal spherical normalization.

The Wronskian j_l y_l'-j_l' y_l=r^-2 follows from the radial equation and the l=0 normalization/degree recurrence. It excludes H_l(r)=0 for real r>0. Low degrees remain explicit finite formulas; no asymptotic estimate is used to certify them. These results suffice for the fixed-radius tails, forward combined-field eigenvalue limit and analytic-dual comparisons in the restricted B/C tests. They do not give uniform estimates on arbitrary unknown moving geometries.

Public DLMF formula identifiers are corroborating provenance only for these reconstructed facts. Full downloaded pages and papers remain LOCAL_ONLY.
