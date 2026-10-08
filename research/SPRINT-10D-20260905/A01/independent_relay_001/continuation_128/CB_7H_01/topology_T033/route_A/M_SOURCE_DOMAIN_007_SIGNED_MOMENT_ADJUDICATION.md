# M reconstruction of the signed whole moment

AUTHOR_RESEARCH, 2026-10-08. This is an author-side reconstruction, not a nonauthor verdict. S3/PROOF.md is the proposed carrying route; S1/009–010 remain a separate preserved, unreviewed alternative. No previous review covers either new arrow.

## Exact object and algebra

For the actual unit-plane sphere response, z=kR and q(t)=sum (2l+1)i^l Q_l P_l(t), Q_l=-ik/(z^2 h_l). Set Delta_l=(2l-1)(2l+3), T_l=|j_l/h_l|^2, W=sum (2l+1)T_l/Delta_l and V=sum (2l+1)T_l/Delta_l^2. All sums are complete.

The weight H=1/2-t^2 gives the diagonal coefficient -(2l+1)/(2Delta_l) and the degree-two coefficient 2(l+1)(l+2)/(2l+3). The adjacent Wronskian gives Im(Q_l Q_(l+1))=-k^2(T_l-T_(l+1))/z^2. Applying the recurrence to Q_l Q_(l+2) and summing by parts yields the full off-diagonal contribution -4k^2 V/z; the diagonal contribution is k^2 W'/(2z^2). Multiplication by the ACTUAL area 4pi R^2 proves integral H Im(q q_-)=2pi(W'-8zV). These signs also agree with the small-z q=k/z-ik+O(kz) check.

## Independent positive-polynomial check

Let f=z h_l and L=l(l+1). Then f''+(1-L/z^2)f=0. A=|f|^2 satisfies A'''+4(1-L/z^2)A'+4L A/z^3=0. The finite outgoing formula makes A an even inverse-power polynomial with constant term one. Coefficients obey a_(m+1)=(2m+1)[L-m(m+1)]a_m/[2(m+1)]. Hence a_m=(l+m)!/(l-m)! binom(2m,m)/4^m, positive for 0<=m<=l. Both lower bounds used by S3 follow without an imported positivity theorem.

The estimate |T_l'|<=1/(z^2|h_l|^2)<=z/sqrt(2l(l+1)) and the complete rational telescoping bound give sum_(l>=1)(2l+1)|T_l'|/Delta_l <89z/180. The negative l=0 coefficient remains -sin(2z)/3. The regular Bessel series and the top positive Hankel coefficient pay all tail differentiations and shifts on each compact positive-z interval.

## Independent small-z alternative

For 0<z<=1, the exact l=1 derivative and sin z-z cos z<=z^3/3, cos z+z sin z<=1+z^2/2 give d_1|T_1'|<=3z/20. The l>=2 weighted terms are bounded by 2z^(4l+1)/[Delta_l((2l-1)!!)^4]. Their ratio is <=1/625; their sum is <=625z/530712<z/350. Thus the whole positive derivative remainder is <107z/700. Concavity and the alternating sine series give sin(2z)>=z sin2>=286z/315>9z/10. Consequently W'<-103z/700. S3 uses a different, equally sufficient small-z split; these are alternatives, not two required dependencies.

## Remaining positive-z intervals

The exact T0=sin^2 z and T1=sin^2(z-arctan z) supply lower bounds for the positive FULL V. The complete derivative remainder above remains in each comparison. The intervals [1,pi/2], [pi/2,2], [2,9/4], [9/4,3], [3,infinity) respectively use V>=25/324, V>1/10, V>=26/225, V>=9/100, and V>41/540. The last follows from T0+T1>=1-1/sqrt(1+z^2), not independent arbitrary phases. All comparisons make W'-8zV strictly negative. The phase endpoint inequalities can be proved by arctan identities and rational pi bounds as explicitly done in S3.

The fixed exact rational script lead/exact_signed_moment_arithmetic001.py and its actual return check arithmetic only. The above analytic all-degree proof, not that script, covers every radius. No scan or finite-mode approximation occurred.

## Integration and limits

This closes the exceptional opposite-product identity in S1/006–007 at AUTHOR_CANDIDATE level. Combined with their complete actual-source coefficient bound, all-m reduction and entire quotient lemma, it excludes a nonzero compact-wall residual-generated adjoint kernel on any actual sphere. It does not by itself prove this for a deformed sphere, provide a bounded real inverse, construct a matched pair or rule out residual zero. It also does not prove total cross-section monotonicity in the radial direction. The nonconstant signed speed H is essential to this proof.

First terminal gap: maintain a paid source-specific real correction after the first lawful sphere deformation, with non-diagonal geometry and complete cumulative costs. This is separate from the now-closed sphere exception.
