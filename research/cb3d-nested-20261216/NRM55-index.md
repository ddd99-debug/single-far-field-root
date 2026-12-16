# NRM55-7. Finite exterior index and the actual height price of a forced return

Use the full exterior of $B$ in an actual match, $H=U-p$ and $j=\Im(\bar H\nabla H)$. In the open positive-radius meridian let $\mathcal C$ consist of the connected residual zero components which are compact and avoid the axis. For each such component $C$ let $d_C$ be its local complex degree, measured by positively oriented boundary curves of a small isolating neighborhood of that component and summed over all of that neighborhood's boundaries. Define
\[
                           M_B=\sum_{C\in\mathcal C}|d_C|.
\]
This is finite. It allows nonisolated common arcs, not only simple zeros. It is the degree of the whole isolated zero component that matters.

Suppose the third case of NRM55-5 holds. Put
\[
               z_+=\inf\{z(X):X\in\partial B,\ j\cdot\nu_B(X)>0\}.
\]
The set in this definition is nonempty by the actual outgoing flux. Then
\[
                       0<k(z_+-b_*)\le 2\pi M_B .                    \tag{1}
\]
Every low return from NRM55-5 is confined to a **fixed bounded region** independent of how close its arrival is to the lowest set, and it has integer $1\le\ell\le M_B$. For a sufficiently small open meridian interval $I$ in the arrival band, write $\mathcal T(I)$ for the three-dimensional tube swept by the preceding exterior return arcs and their rotations. One has
\[
        \int_{\mathcal T(I)} j\cdot\nabla\arg(\bar p H)\,d^3X
          =2\pi\int_{I^{\rm rot}}\ell\,|j\cdot\nu_B|\,dS
          \ge 2\pi\int_{I^{\rm rot}} |j\cdot\nu_B|\,dS>0 .           \tag{2}
\]
All quantities in (1) and (2) belong to the one physical exterior and the prescribed plane. If the shell misses a nonzero direction of $w-1$, (1) and (2) are compulsory by NRM55-5.

Indeed the zero set stays off the wall and is compact by NRM55-1, with the bounded-sheet input of R533. The local graph proof there gives finitely many components, including isolated zeros. Each compact component in the positive-radius meridian has a bounded isolating neighborhood contained in the meridian fluid, disjoint from the axis and all other zeros, with boundary missing the zeros. One may use small regular neighborhoods or a sufficiently fine finite union of squares. The winding integral is well defined and independent of the choice by the closed phase differential away from zero.

Choose a single high phase surface $\Lambda_T$ of NRM55-4 enclosing $B$. The current points strictly out of it everywhere. Therefore no orbit from $B$ back to $B$ can meet this surface, since any outward crossing could not subsequently be undone. This is an actual outgoing barrier even at angular directions of zero leading radiation.

For a regular low return with positive-radius endpoints the stream arc is embedded and misses the wall except at its ends. Close it along the generating wall without going through a pole, possible both for a meridian circle and for the subarc between two ordinary points on a meridian with endpoints. The resulting Jordan loop is entirely in positive radius. The extension by $-p$ through $B$ is continuous and nonzero there. Its winding is the signed sum of degrees of the enclosed exterior components, with an overall sign accounting for orientation. Every enclosed zero component is completely enclosed by connectedness and avoidance of the loop, and cannot meet the axis. This follows by excision for the planar degree or integration of the angular differential off the isolating neighborhoods, approximating the continuous field uniformly off zero if desired. Thus $\ell\le M_B$ by (2) of NRM55-5. The height estimate follows from the same inequality by letting the arrival heights decrease to $b_*$. Its strict lower bound follows from the strict inward sign on a whole lowest neighborhood.

Finally restrict to a regular band as constructed there. With $S$ the local stream label of NRM55-5 and $d\ell_{\rm arc}$ arclength on a trajectory, use $|\nabla S|=\rho |j|$ and the azimuthal factor $2\pi$. Coarea gives the tube integral as $2\pi$ times the integral in label of the phase increase of $\arg(\bar p H)$ along that trajectory. This increase is exactly $2\pi\ell$ since the two endpoints have value $-1$ after demodulation. On the arrival wall the flux element is $2\pi|dS|$ after rotation. This proves (2).

The necessary index concerns residual zeros linked by the actual returns. No upper bound independent of the body for $M_B$ or one-sided exclusion of the whole low return band has been proved.