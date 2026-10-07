# Physical finite-jet repair of the scalar flat-amplitude loophole

AUTHOR_RESEARCH; new proof, no inherited verdict.

At a fixed contact parameter s0, let x=s-s0 and take the entire Taylor series in x of each actual transverse coefficient P_j(s,X,Y). This takes values in C[[x]][X,Y]. The map from smooth germs to formal series commutes with differentiation and products; a zero series means flat at s0, not zero on a neighborhood.

C033 finite full boundary order ensures at least one of these coefficient series is nonzero. Select the least transverse degree n for which it is nonzero. All lower series vanish, although their smooth functions need NOT vanish near s0. In this formal ring the same lowest-degree PDE and whole-wall substitutions give P_hat_n=A_hat H_n with even n>=2 and A_hat!=0. The complete curvature calculation at degrees n+1,n+2 is valid in this differential ring, and gives

    tau_hat A_hat' + tau_hat'/2 A_hat = (n+1)d_hat A_hat,
    d=a3-b3.

Write A_hat=x^m a_hat, m>=0, a_hat(0)!=0. This finite m is FORCED by selection of a nonzero formal series, not by an assumption about the globally first smooth amplitude.

If tau has finite zero order ell>=1, write tau_hat=x^ell t_hat, t0!=0. Since a_hat is a unit,

    (n+1)d_hat = (m+ell/2)x^(ell-1)t_hat
                  + x^ell(t_hat a_hat'/a_hat+t_hat'/2).

Consequently d has EXACT order ell-1, and its leading coefficient divided by that of tau is (m+ell/2)/(n+1)>0. Both n and m are integers, n even>=2. If tau is flat at s0, formal integral-domain cancellation instead forces d to be flat there. This covers flat zero sets pointwise without deleting them.

This is an ACTUAL same-data restriction because the formal series were obtained from the common true-side physical jet and C033 nonflatness. It does not supply convergence or classify all smooth amplitudes. It also explains why the scalar example tau=x^3, d=(2+3x^2/2)/(n+1), A=exp(-1/x^2) cannot be completed to a common nonflat Helmholtz jet on both walls: whatever higher transverse coefficient first has a nonflat tangential jet would face the same incompatible d order0 rather than required order2. It is not merely the first amplitude's failure.

For simple twist zeros this agrees with the smooth local matching calculation. For higher-order zeros it is a necessary formal condition, while actual smooth gluing of all coefficient functions remains a separate obligation. The index n here may differ from the global first nonidentically zero smooth transverse degree if that global coefficient is flat at s0; no constant-order assertion is made.

Immediate geometric exclusions: a finite twist zero of order ell with d order different from ell-1; a nonpositive or non-admissible rational leading ratio; or a flat twist zero with nonflat d. These exclude the actual same-data antecedent for a pair having the specified exposed orthogonal contact germ. They do not prove arbitrary original uniqueness.
