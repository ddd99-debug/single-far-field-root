# NHR57-6. Retaining a prescribed nonzero physical sine and its outgoing seed in the local obstruction

This variation of NHR57-5 shows why a comparison that inspects the sine and the order of the cosine separately is inadequate. The correction will still violate the single outgoing source requirement. For clarity, the short asymptotic phase in (4) of NHR57-5 means the phase of **minus the plane**, i.e. the plane phase plus $\pi$ modulo $2\pi$.

Fix $0<\delta<r$ and an actual axial point source at physical longitudinal coordinate $-\delta$. With the rotation of N466 write
\[
  d^2=-(x+i\delta)(v+i\delta),\qquad
  J_\sigma(x,v)=\sqrt{v-x}\frac{e^{\sigma ik d}}{d}.
\]
The initial determination on the positive imaginary ray in both variables has $d>0$. The positive entry is the true outgoing point solution up to normalization and the negative is its physical conjugate. Indeed $d^2=\rho^2+(z+\delta)^2$ on the physical slice. Therefore these weighted entries solve exactly the same mixed equation. Their reflection law on the sector is that of NHR57-5. Their cosine and sine pieces have the physical exterior monodromies, and the sine is nonzero. Uniformly on the sector times $|v|>1$ their moduli are $\le C\exp(C\sqrt{|v|})$ on both sheets, since $|x|\ll\delta$ by enlarging $S_0$. Along the actual model graph,
\[
    d=\sqrt{(\delta+r e^{-s})(\delta+\alpha s^2)}
           =\sqrt{\delta\alpha}\,s+O(|s|^{-1}+|s|e^{-\Re s})
\]
uniformly in the strip, so both $J_\sigma(x,v(s))$ are bounded.

Use the same $\mathcal L,\mathcal E$ and now solve the exact short equations
\[
          B_\sigma=-P_\sigma(x,v(s))-J_\sigma(x,v(s))
                              +\mathcal L B_\sigma.
\]
The contraction is unchanged. The new weighted nonplane
\[
                   \widetilde G_\sigma=J_\sigma+\mathcal E B_\sigma
\]
has the genuine sine of the prescribed seed, respects conjugation, the exterior order bound and the full operator, and satisfies $\widetilde G_\sigma(x,v(s))=-P_\sigma(x,v(s))$. The short value is
\[
         \widetilde G_\sigma(x,b)=-P_\sigma(x,v(s))+O(1)
\]
uniformly in the strip. Thus the quadratic angular obstruction, the separated short oscillations and the essential cone loss of NHR57-5 are retained.

All the freedom used is the single-valued weighted homogeneous cosine $\mathcal E B_\sigma$, with zero unweighted sine on the other determination. It is nonzero by the last estimate and boundedness of the seed along the real radial graph. An actual outgoing field with this same seed sine would coincide at infinity with the outgoing seed by the plane-wave representation of the sine, and hence on the common exterior by Rellich and then on every common continuation. This is not the constructed solution. In particular this is not a genuine counterexample or a new choice of legal incident wave. The obstruction isolates the common-source requirement, even if one is given a nonzero sine of a true outgoing wave including its entire high profile.