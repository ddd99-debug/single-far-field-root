# M001: selected certification chain and radial algebra
AUTHOR_RESEARCH. 2026-10-08T05:58Z. Same fixed J034/v1; no sign yet.

Write S_n=sum_l u_l P_l, s_n=S_n(1), c=2. Let A_l=(l+1)(l+2)/((2l+1)(2l+3)), C_l=l(l-1)/((2l+1)(2l-1)), D_l=(l+1)^2/((2l+1)(2l+3))+l^2/((2l+1)(2l-1)). The angular coefficient equation is
(c² A_(l-2))u_(l-2)+(l(l+1)+c²D_l-lambda)u_l+c² C_(l+2)u_(l+2)=0.
For z_l=j_l or h_l^(1), f_l(x)=i^l z_l(x), its second derivative is -C_l f_(l-2)-D_l f_l-A_l f_(l+2). Consequently L_rad[f_l(c xi)]=(l(l+1)-lambda+c²D_l)f_l+c²C_l f_(l-2)+c²A_l f_(l+2). Summing matches the angular equation exactly.
Thus the candidate H=(ic/s_n)sum_l u_l i^l h_l^(1)(c xi) has the correct ODE IF full convergence/differentiation holds. Each summand leading coefficient is -i u_l e^(icxi)/(c xi), so the stated normalization follows IF infinity interchange holds. These IFs are currently unpaid and are M's immediate proof task.

Useful infinite angular tail: in the orthonormal basis alpha_l, off_l=c² beta_(l+1)beta_(l+2). For l above lambda, the compressed tail operator T_l has T_l>=l(l+1)I since compressed c²mu² is positive. Resolvent diagonal gives alpha_l=-off_(l-2) alpha_(l-2)<e_l,(T_l-lambda)^-1 e_l>, hence ratio is negative and |alpha_l/alpha_(l-2)|<=off_(l-2)/(l(l+1)-lambda). In unnormalized coefficients |u_l/u_(l-2)|<=c² A_(l-2)/(l(l+1)-lambda). This provides explicit factorial angular decay; it is not a finite-tail zero assumption.

Potential high-n denominator route (UNPROVED here): for l>=n beyond lower modes, i^l u_l have one common phase because real u_l alternate. For x<=6 and sufficiently high l, y_l(x)<0, hence that outgoing imaginary radial tail has aligned sign. Bound all lower l<n contamination against u_n y_n; if paid this yields an explicit lower denominator and can combine with regular j bounds. Need a uniform all-n proof, not sample signs.

Known old T025 existence/DtN constants remain unquantified; not accepted as current coefficient error constants. One scheme selected: exact angular Jacobi enclosures, exact Bessel values with rational sin/cos enclosures, explicit radial and n tails. No geometry scan or fallback arbitrary source.

