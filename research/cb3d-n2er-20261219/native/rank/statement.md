Fix $k>0$ and a unit direction d. Choose axial coordinates with $d=e_z$ and unchanged plane $e^{ikz}$. Use smooth bounded connected nonempty coaxial rotational materials $\overline A\subset B$ in three dimensions, meeting the axis in open material, with compact connected embedded one-sided complete boundaries and connected own exteriors. On $\Omega=B\setminus\overline A$ assume the axial Dirichlet spectrum satisfies $\lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4$. For a mode with material-normal pressure r at $\Sigma=\partial B$ the far transform is $-(4\pi)^{-1}\int_\Sigma e^{-ik\omega\cdot x}r(x)\,dS_x$, equivalently at $\Gamma=\partial A$. Require that this map on the real doublet has real rank one. Assume the following regularity of the starting point:

* A real axial Dirichlet eigenfunction W in B at $k^2$ vanishes also on $\Gamma$ and spans the silent line on restriction. Its pressure on $\Gamma$ has only simple zeros in the open meridian and none at either pole.
* On the open outer meridian there is a point at which W has zero normal derivative and an independent real shell mode has nonzero normal derivative.

Take an orthonormal real shell basis $\phi_1=W|_\Omega,\phi_2=S$ after normalization, $r_i=\partial_{\nu_B}\phi_i$, $(a,b)=\nu_B$ in $(\rho,z)$ components, $\tau=(-b,a)$, $H=\operatorname{div}_\Sigma\nu_B$. Set
\[
    (D_B^r)_{ij}=\int_\Sigma a r_i
           \{\Lambda_{B,1}(a r_j)+H a r_j+b\partial_\tau r_j\}\,dS .
\]
The outgoing exterior Dirichlet map sends $e^{i\varphi}h$ to its material-normal derivative with that angular factor removed. Take as input the transverse fixed-A variation (D2) and smooth first-variation pairing in the companion outer-wall proof as specified in Lemma 2.

Then there is a smooth one-parameter family through this pair preserving the exact doublet position and **real rank one**, with at least half the initial wall separation, such that for all sufficiently small nonzero t there is no common horizontal reflection and
\[
                       s_{\min}(D_B^r(t))\ge c |t|^2
\]
with $c>0$ in a smooth moving frame. Thus the pairs do not match for the sole coefficient-one plane $e^{ikz}$, with full Dirichlet data, outgoing Sommerfeld corrections and equality tested on the complete complex far field. If the starting walls are real analytic the resulting walls may both be taken real analytic in space. Neither optical calibration nor global entire extension of the continued B eigenfunction is asserted.

For a concrete realization of the assumptions use the symmetric examples at crossings from frozen commit b0241b785e8002340fd677fca24438bf403a7f4b, research/cb3d-n2of-20261218/review-opticalv2/manuscript.md, Lemmas 1–3, together with the purely spectral boundary-zero assertion in research/cb3d-n2sv-20261217/review-boundary/manuscript.md, Lemmas 9–11, as detailed below. The theorem does not assume a matched starting pair or assert a new physical exclusion of the already excluded symmetric starting examples.