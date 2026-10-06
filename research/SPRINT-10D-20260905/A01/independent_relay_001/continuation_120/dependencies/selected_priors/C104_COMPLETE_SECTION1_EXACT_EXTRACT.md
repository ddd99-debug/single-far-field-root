# Complete proof of the physical monopole and general real-rate cost estimates

All definitions and quantifiers are those in STATEMENT.md. The proof below supplies the seed, full outgoing transfer, actual-state compactness, center/core reconstruction and all-degree contradictions. It does not assume differentiability of a selected solution graph. All limiting finite angular support is deduced from an assumed small complete response, never imposed on the actual walls.

## 1. Exact seed and complete radial spectrum

The elementary inequalities 3<pi<22/7 imply 0<T<5, 0<a<5/6 and 6<b<7. Indeed ab=T and b=a+2pi, so a=T/b<5/6; also b=pi+sqrt(pi^2+T)<22/7+27/7=7, using pi^2<10. The displayed T satisfies 2T^2+15T+75=20pi^2. With p_*=ab=T and s_*=a+b this gives s_*^2=(2p_*^2+35p_*+75)/5.

The bounds on pi can be checked elementarily: pi=4 integral_0^1(1+x^2)^(-1)dx exceeds four times sum_(j=0)^7(-1)^j/(2j+1)>3; the difference integrand is positive. Polynomial division gives integral_0^1 x^4(1-x)^4/(1+x^2)dx=22/7-pi>0.

For all l the recurrence z_(l+1)=(2l+1)z_l/r-z_(l-1) holds for j,y. Define polynomials

 r^(l+1)j_l=A_l sin r+B_l cos r,
 r^(l+1)y_l=-A_l cos r+B_l sin r,
 A0=1,B0=0,A1=1,B1=-r,
 A_(l+1)=(2l+1)A_l-r^2 A_(l-1),
 B_(l+1)=(2l+1)B_l-r^2 B_(l-1).

Since b-a=2pi, phi_l(b)=(b-a)Q_l/(ab)^(l+1). Reduce A_l,B_l modulo r^2-s_*r+p_* to constants plus linear terms. If these coefficients are A_l,0,A_l,1,B_l,0,B_l,1, then Q_l=A_l,1 B_l,0-B_l,1 A_l,0. Substituting the preceding relation for s_*^2 gives the exact finite identities

 Q0=0, Q1=1, Q2=9+3p_*, Q3=0,
 Q4=-4725-3150p_*-600p_*^2-32p_*^3,
 Q5=-382725-255150p_*-48195p_*^2-2457p_*^3-(9/5)p_*^4,
 Q6=-39293100-23856525p_*-3206385p_*^2
       +163863p_*^3+(189126/5)p_*^4+(5901/5)p_*^5.

These identities follow by the two displayed polynomial recurrences through l=6, so are reproducible rational algebra rather than numerical root locations. Q1,Q2 are positive, Q4,Q5 negative. The positive part of Q6 is at most 1912470p_*^2 for 0<p_*<5, strictly less than 3206385p_*^2; hence Q6<0. If a nonzero radial function at degree l>=7 vanished at a,b, integration of its radial equation would give

 0=integral_a^b [r^2|w'|^2+(l(l+1)-r^2)|w|^2]dr>0,

because b^2<49<56<=l(l+1). Consequently phi_l(b)=0 exactly for l=0,3, covering ALL l. The Wronskian j_l y_l'-j_l' y_l=r^-2 gives phi_l'(a)=-a^-2, and shows H_l(r) is nonzero for real r>0. Each radial Dirichlet solution space at fixed l is one-dimensional. Complete spherical expansion therefore gives the seed axial eigenspace span_R{phi0,phi3 P3}; the full spatial eigenspace has dimension 1+7=8.

Set E_l=H_l(b)/H_l(a). The complete round outgoing operator satisfies E0(P_l)=E_l P_l (E0 denotes the operator, E_0 its degree-zero multiplier). Direct complex division gives

 Im E_l=-phi_l(b)/|H_l(a)|^2.

It is nonzero for every l outside {0,3}. The two resonant multipliers are real, E_0=a/b, and E_3=(a/b)^4(15-6b^2)/(15-6a^2). At a resonant l the two real Bessel vectors at b,a are proportional by E_l; their Wronskian then gives phi_l'(b)=-1/(b^2 E_l). Write gamma=-a^-2, alpha=-(ab)^-1, beta=-1/(b^2E_3).

For later use the complete plane expansion p=sum_(l>=0)(2l+1)i^l j_l(r)P_l(mu) yields

 (M0p)_l=(2l+1)i^(l+1)phi_l(b)/H_l(a).                 (1)

The expansion converges with all derivatives on compact sets by the factorial Bessel series. In particular its degree7 and degree8 coefficients are nonzero by the same radial energy proof. These are necessary functionals of the complete equation, not a truncated equation.

