# M007: actual finite A2 endpoint and the old radial-energy screen

AUTHOR source-domain check of A2/012, not a new main theorem. Normalize k=1,L=4. The exact endpoint is inner a0=1,b0=4/3 and outer a1=2,b1=2/3, common z0,tau. In toroidal coordinates around the INNER corrugated centerline, the shell has 1<r<R(chi,phi), with R<=a1+|b1-b0|=8/3. Its physical volume factor is j=r(4+r cos chi), and the exact Euclidean energy is
int j [|u_r|^2+r^-2|u_chi|^2+rho^-2|u_phi-c0'(phi)(sin chi u_r+cos chi u_chi/r)|^2].
The last two terms are nonnegative. For each fixed chi,phi put v=sqrt(j)u. Dirichlet endpoints give
int j |u_r|² = int [|v_r|² - 4/(r²(4+r cos chi)²)|v|²].
This follows directly from j''/(2j)-j'^2/(4j²)=-4/(r²(4+r cos chi)²). On1<=r<=8/3, r(4+r cos chi)>=r(4-r)>=3. The negative potential is at least -4/9. Every radial interval has length at most5/3, so the one-dimensional Dirichlet bound gives
lambda1(shell)>=9pi²/25-4/9 > 629/225 >1.
All angular modes and the exact corrugation cross term are retained; dropping a positive square is legal. Under equal actual p far fields strict nesting supplies the genuine nonzero shell Dirichlet field, so this exact endpoint cannot match by the OLD thin-comparison/shell screen. This is a scoped prior-applicability calculation, not a general torus exclusion and not a response upper bound.

A2's finite gauge/source correlation remains a valid attempted formula on this geometry, but this endpoint is not a surviving root candidate. No claim is made that arbitrary larger gaps are excluded. The same general finite defect has not been bounded usefully on a nonscreened region. Ordinary radial monotonicity/counts remain preparation, not original-p full matching.

