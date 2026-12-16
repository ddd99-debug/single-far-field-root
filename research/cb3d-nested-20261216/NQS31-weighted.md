# NQS31. Weighted projective square on the complete physical shell

Take the notation of NQS31-index. Write $\Omega_2$ for the meridian shell in $\rho>0$, $E=\rho(|Y|^2+|v|^2)$, $e=(1,0)$, $n=\nabla H/E$, $b=-2K/E$, so $|n|^2+b^2=1$. Use the outward normal of the **shell**, $\tau=(\nu_z,-\nu_\rho)$ and $\partial_\tau\nu=\kappa\nu_{\rm tangent}$ where $\nu_{\rm tangent}=\tau$. In particular on the inner wall this curvature is the negative of the material convention. Put
\[
                  Q=\frac{|\bar D\eta|^2}{(1+|\eta|^2)^2}.
\]
All area integrals in this note use $d\rho\,dz$. On a genuine match,
\[
 \boxed{\begin{split}
 2\int_{\text{walls}}\kappa\rho^2 E\,ds
   +\int_{\Omega_2}\rho^2 E
       \left(\left|\nabla\log E+\frac{2e+n}{2\rho}\right|^2+Q\right)
     = k^2\int_{\Omega_2}\rho^2 E+\frac14\int_{\Omega_2} E
                         +2\int_{\Omega_2}\rho|u_z|^2 .
 \end{split}}                                                        \tag{1}
\]
The two terms inside the bulk square require no assigned sign of $K$ or of the pressure phase, and $Q$ uses a reciprocal projective chart where needed.

At a regular wall point, $Y=\nu_\rho q$, $v=\nu_z q$. The equation on the full smooth three-dimensional wall gives $u_{\nu\nu}=-(\kappa+\nu_\rho/\rho)q$ and $\nabla^2 u(\nu,\tau)=\partial_\tau q$. Thus
\[
 \partial_\nu E=-(2\kappa+\nu_\rho/\rho)E,\qquad
            \partial_\nu H=\nu_\rho E.
\]
In the derivative of $E$, both tangential derivatives of $q$ cancel, and the $-ikq$ term in $\partial_\nu v$ contributes zero real part. Apply both formulas for $\mathcal J$ in (4) of NQS31-index with weight $\rho^2E$:
\[
 \int \rho^2 E\big[(k+b/(2\rho))^2-Q\big]
 =2\int_{\mathrm{walls}}\kappa\rho^2 E\,ds
   +\int\rho^2 E(\nabla\log E+2e/\rho)
                      \cdot(\nabla\log E+n/\rho).
\]
This follows by integrating $-\operatorname{div}(\nabla\log E+n/\rho)$ on the indented domain. The finite common zeros contribute no extra flux due to the vanishing weight. At an interior or wall common zero of order $m$ the bound $|\nabla\log E|=O(1/r)$ applies, where $r$ is distance to that zero. At axial points use the local expansions of NQS31-index, yielding $E=O(\rho r^{2m})$ and $|\nabla\log E|\le C(1/\rho+1/r)$ near an axial zero of order $m$. For regular axis pieces use $m=0$. Thus excision at these zeros and the free axis has vanishing flux, and the squares are locally integrable. Equivalently use the product $\rho^2\nabla E+\rho\nabla H$ for the flux before cutting. The projective derivatives are locally bounded by the same expansions.

Complete the dot product by subtracting $|2e-n|^2/(4\rho^2)$ from the square in (1). Since $b^2+|2e-n|^2=5-4H_\rho/E$, the resulting right side of (1) before shell cancellation is
\[
       k^2\int\rho^2 E -2k\int \rho K
                          +\tfrac54\int E-\int H_\rho.              \tag{2}
\]
For $w=u/p$ one has $K=\rho\Im(\overline{w_\rho}w_z)$ and
\[
  2\Im(\overline{w_\rho}w_z)
       =\partial_\rho\Im(\bar w w_z)-\partial_z\Im(\bar w w_\rho).
\]
Integration gives $\int\rho K=-\int\rho\Im(\bar w w_z)=k\int\rho |u|^2$. Indeed $\int\rho\Im(\bar u u_z)=0$ follows by testing the conserved current by $z$ and both wall traces vanish. The free axis carries the actual radial factors. The shell energy identity gives $\int E=2k^2\int\rho|u|^2$ and $\int H_\rho=-2\int\rho|u_z|^2$ by the definition in N17. Substitution in (2) proves (1).

The derivation inside the shell works with the same gauging factor for any actual matched incident field. In particular it cannot exclude the mixed double walls. The curvature term can have both signs and there is no proven strict comparison with a quantity from the pure spherical end.