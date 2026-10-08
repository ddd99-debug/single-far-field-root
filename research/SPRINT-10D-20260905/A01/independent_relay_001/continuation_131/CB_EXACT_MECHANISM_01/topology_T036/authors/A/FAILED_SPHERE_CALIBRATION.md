# A001 completed calibration — actual reflected sphere splice

This completes FIRST_CHECK_001 only; the proposed sphere-interior follow-up was abandoned at M's instruction. It is not the main contribution.

Set d=e3, R0=1/k, a=R0/2, c=a e1, D0=B_(R0)(c). The actual U0 is expressed in centred coordinates r=|x-c|, t=x3/r by the complete separated series

    U0(x)=sum_(l>=0) (2l+1)i^l [j_l(kr)-j_l(kR0)h_l^(1)(kr)/h_l^(1)(kR0)]P_l(t).

The formula follows by expanding exp(ik x3) into its regular spherical modes, imposing zero value mode-by-mode on r=R0, and retaining the outgoing radial solution h_l^(1) for the scattered part. The real-axis Wronskian of j_l,y_l equals1/z^2, so h_l^(1)(kR0) never vanishes. The factorial large-l radial coefficients make the series and its local derivatives converge in the true exterior. This is the full series, not an angular truncation.

From h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2), the centred FF4 output is

    f_R0(t)=(4pi i/k) sum_(l>=0) (2l+1) j_l(kR0)/h_l^(1)(kR0) P_l(t).

Its l=0 coefficient is nonzero because kR0=1 and j_0(1)=sin1 is nonzero. Translating the actual sphere perpendicular to d gives

    F_D0(theta)=exp(-ika theta1)f_R0(theta3),
    F_SD0(theta)=exp(ika theta1)f_R0(theta3).

These cannot be identical. For any fixed -1<t<1, theta1 ranges over an interval containing nonzero values where sin(ka theta1) is nonzero. Equality would force f_R0(t)=0 for every t, contradicting its nonzero l=0 coefficient. This retains the entire output, with no floating calculation.

The explicit fold V=U0 for x1>0 and V=U0(Sx) for x1<0 is defined on the true exterior of D0 union SD0. The source in each cell is p. On the true-fluid seam x1=0 outside the intersection circle, its value jump vanishes and its fixed-normal derivative jump is2partial_1 U0. If that derivative were zero on the whole seam, Cauchy uniqueness would give U0=U0(Sx) in the connected common exterior and hence the impossible full-output equality above. The fold therefore retains a nonzero sheet source.

The material union also has a non-smooth cap intersection circle: the two sphere normals (with x1-components of opposite sign) differ there since a>0. No smoothing is authorized by the formula. Its negative-side unbounded cell also carries the reflected full output, violating exterior row(1,0). Thus source-row preservation and a value match do not make this actual construction valid.

No assertion about any interior zero wall, altered radius, or global uniqueness follows. The original sphere is SC; the failed folded union is not a lawful C-infinity target. This is a saved explicit failed candidate, not a controlled approximate pair.
