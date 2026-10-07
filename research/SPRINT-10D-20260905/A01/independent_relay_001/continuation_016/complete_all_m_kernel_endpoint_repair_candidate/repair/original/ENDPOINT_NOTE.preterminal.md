# Preserved strict-inequality endpoint observation

While reading the public M105 proof in full for this interface audit, equation(11) was observed to write, on all j>=m>=0,

    kappa_j^(m)<=j(j-1)/[2(2j+1)]<j/4.

At (j,m)=(0,0) the last strict inequality is 0<0. This is a literal endpoint error in that written inequality. The original submitted public proof has not been changed, and no conclusion has been sent to a live verifier. Root was notified. This note is an author-side observation and a complete proposed correction, not a fresh-verifier outcome.

The correct global statement is

    0<=kappa_j^(m)<=j(j-1)/[2(2j+1)]<=j/4
            for all integers j>=m>=0,

with the final comparison strict for every j>=1, and equality at j=m=0. To prove it, put h=j-m in {0,...,j}. The integer product h(h-1) is nonnegative, including h=0,1, and at most j(j-1). Also m+1>=1. Divide by the positive denominator2(m+1)(2j+1), obtaining the middle upper bound. Finally

    j/4-j(j-1)/[2(2j+1)]=3j/[4(2j+1)],

which is nonnegative and is positive exactly when j>=1. This proves the entire corrected claim, including both zero-numerator cases.

The actual analytic tail application of that bound in M105 begins at j>=128, where the original strict comparison is valid. The head matrices use the exact kappa values. The m-monotonicity identity and the low boundary equalities kappa_m=kappa_(m+1)=0 are unaffected. Thus this endpoint wording does not create a mismatch between the selected-field, second-source or QTAIL definitions used in the present conditional composition. It still remains a recorded issue of the submitted text for the separate review process; this note does not assert the original package passed.
