# Addendum to the unchanged frozen family: explicit reach

This supplements GEOMETRY.md without changing its geometry or bounds. AUTHOR_PROOF, pending independent review.

For a unit-speed great circle omega(s), put F_l(s)=omega1(s)P_l(omega3(s)). Since each coordinate has derivative of modulus at most1 and second derivative -omega_i,

|F_l''| <= 1+3l(l+1)/2+(l-1)l(l+1)(l+2)/8.

For l=0,1,2,3 these bounds are1,4,13,34. Dividing by the budget weights1,2,4,7 gives ratios at most34/7<5. Therefore the nonzonal addition allowed by sum_l(1+l(l+1)/2)|zeta_l|<=1/100 has great-circle second derivative at most1/20. The Bernstein part has second derivative at most64. Consequently every member of the full frozen family satisfies

r>=579/100, |r'|<=801/100, |r''|<=1281/20.

For X(s)=c+r(s)omega(s),

|X''| <= |r''|+2|r'|+r <=64.05+16.02+7.81=87.88<88.

For two spherical parameters separated by shortest great-circle length s<=pi, positivity of the radii gives

|X(omega)-X(eta)|>=2r_min sin(s/2)>=2r_min s/pi.

The initial tangent vector is perpendicular to the surface unit normal nu at X(omega). Integrating X'' twice therefore gives

|nu dot (X(eta)-X(omega))|<44s².

Thus the ratio |X(eta)-X(omega)|² / (2|nu dot (X(eta)-X(omega))|) is greater than4r_min²/(88pi²)>4(579/100)²/880>3/20, using pi²<10. If a point at distance less than3/20 from the surface had two nearest points x,y, first-order stationarity gives z-x parallel to nu_x and equal-distance subtraction gives |x-y|²=2(z-x) dot(y-x), contradicting that ratio. The compact embedded surface always has a nearest point, hence its reach is greater than3/20 (at least a slightly larger explicit constant).

This proves the same uniform reach margin for the full nonzonal extension, not just its active zonal slice. All physical distances divide by fixed k. No PDE or residual conclusion follows from reach alone.
