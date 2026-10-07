# B4 exact selected standalone statement

Fix k>0 and d in S^2. Let D_1,D_2 be distinct bounded open one-sided C-infinity obstacles in R^3, each with connected exterior G_j=R^3 minus closure(D_j). Let U_j=p_d+s_j be their actual outgoing sound-soft total fields for the SAME coefficient-one plane p_d(x)=exp(ik x dot d). Assume their full complex far fields agree. Let G_infinity be the unbounded component of G_1 intersect G_2.

After interchanging indices if necessary, the open set

    Omega = G_2 minus closure(G_infinity)

is nonempty and bounded. Its boundary need not be smooth or Lipschitz. The field U_2 has zero continuous trace on its whole boundary. Every connected component V of

    {x in Omega : U_2(x) != 0}

is a bounded connected component of the GLOBAL nonzero set {x in G_2:U_2(x)!=0}, and has all the following properties:

1. U_2 restricted to V belongs to H_0^1(V) and is a Dirichlet eigenfunction at k^2. Its real and imaginary parts are linearly independent over R, so the real Dirichlet eigenspace at k^2 has dimension at least two.
2. For J=Im(conj(U_2) grad U_2), integral_V J dx=0. The scalar J dot d takes both signs in V.
3. There is a closed piecewise smooth loop gamma in V for which (2pi)^-1 integral_gamma Im(dU_2/U_2) is a nonzero integer. No smoothness, regular-vortex, finite-perimeter or finite-component hypothesis on the zero set is needed.
4. There exists x in V with |s_2(x)|>1.

There are finitely many such V. More precisely, if a cube Q of side L contains closure(Omega) in its interior and N is their number, then

    2N <= #{n in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/L^2 <= k^2}.

The same assertions about any bounded global nonzero component hold for any one original physical total field, without assuming a second obstacle exists. The pair hypothesis guarantees at least one such component for one member of the pair.
