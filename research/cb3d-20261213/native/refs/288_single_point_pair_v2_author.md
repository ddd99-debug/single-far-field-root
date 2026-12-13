# Two sound-soft walls for a finite angular distribution at one direction

## Statement

Fix \(k>0\) and \(d\in S^2\). Subject to the corrected C095 local-input section and its control-loop estimates, for every sufficiently large integer \(M\) there are strictly nested bounded materials \(A\Subset B\) and a common entire incident Helmholtz field whose angular distribution is supported at the single **propagation direction** \(d\). Its zeroth-order coefficient is exactly one and its differential order is exactly \(2M\). The two materials have connected exteriors and connected real analytic boundaries diffeomorphic to \(S^2\), all in homogeneous ordinary space. Their outgoing scattered fields agree on the whole exterior of \(B\) and have nonzero far field. At least one boundary is nonspherical. The incidence grows polynomially and differs from the prescribed plane in the original CB problem. The single-plane problem remains **OPEN / NOT_LEAN_FORMALIZED**.

For any tempered whole-space Helmholtz field \(I\) with \(\operatorname{supp}\widehat I\subset\{kd\}\), boundedness of \(I\) outside a compact set in a nonempty open spatial cone implies \(I=C e^{ikd\cdot x}\) for a constant \(C\). When the angular mass is one, \(C=1\). The same conclusions follow from a uniform bound on its mean square over expanding centered balls.

The only historical construction used is the continuous section in Git blob `e06af665f52f2aa49f4f700d5cabad77438100bb`, with seed data in `4378530e017f8df8e0ded43b02977083837fb541` and corrected full proof in `aad2488611d5e0b451474284eecbd49bc3db2687` in `history.git`. The argument is conditional on those interfaces. The first section of [the accompanying aperture audit](./resume-forward-aperture-07.md) records their provenance and exact hypotheses. The construction below uses a different class of illuminations from finite measures on a forward band.

## Proof

### Exact distributions and their spatial fields

Normalize \(k=1,d=e_3\), write \(z=x_3\), \(\rho^2=x_1^2+x_2^2\), and let \(M_\mu\) be the uniform probability measure on the latitude \(\omega_3=\mu\), with \(M_1=\delta_d\). Define

\[
 \tau_j(f)=\left.\frac{d^j}{d\mu^j}\int f\,dM_\mu\right|_{\mu=1},\qquad j=0,1,\dots .
\]

The latitude average of a smooth function extends smoothly to the pole. For example, expand in spherical harmonics. Averaging a harmonic \(Y\) of degree \(\ell\) gives \(P_\ell(\mu)Y(d)\) by rotation invariance and the Legendre equation. Every fixed derivative of the Legendre polynomial on the interval grows at most polynomially with \(\ell\), so the rapidly decreasing coefficients of a smooth function permit this differentiation. With the nonpositive spherical Laplacian,

\[
 \tau_0=\delta_d,\qquad
 \tau_j=\frac{(-1)^j}{2^j j!}
   \prod_{m=0}^{j-1}(\Delta_{S^2}+m(m+1))\delta_d.
 \tag{1}
\]

Indeed the product on degree \(\ell\) gives \(P_\ell^{(j)}(1)=(\ell+j)!/[2^j j!(\ell-j)!]\) for \(\ell\ge j\) and zero for \(\ell<j\). In normal coordinates the top derivative in (1) is a nonzero multiple of the \(j\)-th power of the two-dimensional Laplacian. Thus \(\tau_j\) has exact angular order \(2j\), has support \(\{d\}\), and annihilates constants for \(j\ge1\).

Let \(H\alpha(x)=\langle\alpha(\omega),e^{i\omega\cdot x}\rangle\). The latitude wave \(V_\mu=HM_\mu\) and its derivatives are

\[
 V_\mu(x)=e^{i\mu z}J_0(\rho\sqrt{1-\mu^2}),\qquad
 H\tau_j(x)=e^{iz}D_j(z,\rho^2),
\]

where the square root disappears in the entire power series of \(J_0\), and

\[
 D_j=j!\,[s^j]\, e^{izs}\sum_{n=0}^j
         \frac{\rho^{2n}(2s+s^2)^n}{4^n(n!)^2} .          \tag{2}
\]

In particular \(D_0=1\), \(D_1=iz+\rho^2/2\), \(D_2=-z^2+iz\rho^2+\rho^2/2+\rho^4/8\), and \(D_j(z,0)=(iz)^j\). The unique spatial term of ordinary degree \(2j\) is \(\rho^{2j}/(2^jj!)\). Every term from \(n<j\) has degree at most \(j+n<2j\). At the origin \(D_j(0,0)=0\) for all \(j\ge1\).

### Moment formula and uniform approximation

In the historical section \(X_L\) consists of the axisymmetric local fields \(g=\sum a_\ell(2\ell+1)!!j_\ell(r)P_\ell(z/r)\) with norm \(\sum |a_\ell|L^\ell\). The latitude expansion is

\[
 V_\mu=\sum_{\ell\ge0}(2\ell+1)i^\ell j_\ell(r)P_\ell(z/r)P_\ell(\mu).
\]

It defines an entire \(X_L\)-valued function of \(\mu\). On any fixed disk in the complex plane the Legendre recurrence bounds \(P_\ell\) exponentially in \(\ell\), and \((2\ell+1)!!\) dominates every exponential. The Taylor expansions of \(V_\mu\) about 1 thus converge uniformly in \(X_L\) for \(-1\le\mu\le1\). For any fixed \(R>2\) the tail after order \(M\) is at most \(\sup_{|s|=R}\|V_{1+s}\|_L(2/R)^{M+1}/(1-2/R)\).

The seed radii satisfy \(.7<a<.71\), \(b=a+2\pi\). Use \(H_\ell=j_\ell+iy_\ell\) for the outgoing spherical Hankel function, \(\lambda=(u,\chi)\in[.08,.09]\times S^1\) and \(\zeta=u+i/10\). The incident seed and perturbed input are

\[
 \begin{split}
 q_0(\lambda)&=e^{i\chi}[-iH_0(a)j_0(r)-i\zeta H_3(a)j_3(r)P_3(z/r)],\\
 q_\lambda&=(1-t)q_0(\lambda)+tV_1,\qquad 0<t<1/4.
 \end{split}
\]

Legendre orthogonality gives exactly \(q_0=\int_{-1}^1 h_\lambda(\mu)V_\mu\,d\mu\), where \(h_\lambda=e^{i\chi}[-iH_0(a)+\zeta H_3(a)P_3(\mu)]/2\). Keep the first \(M+1\) Taylor terms under this integral. The exact incident approximant is \(G_{M,\lambda}=H\sum_{j=0}^M b_j(\lambda)\tau_j\) with

\[
 \begin{split}
 b_j&=t\,\mathbf1_{j=0}+
 \frac{(1-t)e^{i\chi}}{j!}[-iH_0(a)A_j+\zeta H_3(a)B_j],\\
 A_j&=\frac{(-1)^j2^j}{j+1},\\
 B_j&=0\quad(j<3),\qquad
 B_j=\frac{(-1)^{j+3}2^j(j!)^2}{(j-3)!(j+4)!}\quad(j\ge3).
 \end{split}                                                     \tag{3}
\]

Here \(A_j,B_j\) are the half integrals of \((\mu-1)^j\) against \(1,P_3(\mu)\). Rodrigues' formula for \(P_3\) and three integrations by parts give \(B_j\) because the endpoint terms vanish. In particular \(\sup_\lambda\|G_{M,\lambda}-q_\lambda\|_L\to0\). All spherical harmonic coefficients through degree \(M\) are already exact since their dependence on \(\mu\) has degree at most \(M\).

Writing \(q_*=q_0(\lambda;0)=-i e^{i\chi}H_0(a)\), (3) gives

\[
 b_0=t+(1-t)q_*,\qquad b_1=-(1-t)q_*,\qquad |q_*|=1/a.
 \tag{4}
\]

Thus \(b_0\) is uniformly separated from zero, and \(b_1/b_0\) also has a uniform positive lower bound in modulus. For every \(j\ge30\), \(B_j/A_j=-j(j-1)(j-2)/[(j+2)(j+3)(j+4)]\) has modulus greater than \(1/2\). Moreover

\[
 |H_3(a)|\ge -y_3(a)\ge(15-6a^2)\cos(a)/a^4>34,
 \qquad |H_0(a)|=1/a<1.43 .
\]

The bound follows from the elementary formula \(a^4y_3(a)=-(15-6a^2)\cos a+(a^3-15a)\sin a\) and \(\cos a\ge1-a^2/2\). Since \(|\zeta|\ge.1\), the two terms in brackets in (3) cannot cancel for \(j\ge30\). Every sufficiently long truncation has \(b_M\ne0\) throughout the parameter cylinder, including at a control zero.

### Closing both walls and normalizing the incidence

For inputs in a fixed \(X_L\) neighborhood of the seed family, the corrected C095 section supplies continuously varying real walls, a vector \(c\in\mathbb R^2\), two entire control fields \(Q_1,Q_2\), and a physical outgoing solution \(w\) on the full exterior of the inner material. The traces of \(g+c_1Q_1+c_2Q_2+w\) vanish on both complete walls. At \(g=q_0\) the selected walls and \(w\) are the spherical seed and its outgoing correction. For \(g=q_\lambda\) and a sufficiently small fixed \(t>0\), the control loops at the endpoints of the \(u\)-interval avoid zero and have winding \(+1,-1\), respectively. There is a positive uniform boundary margin under \(X_L\)-small perturbations.

Choose such a \(t\). For all sufficiently large \(M\), the entire family \(G_{M,\lambda}\) lies in the section, and the straight input homotopy from \(q_\lambda\) to \(G_{M,\lambda}\) preserves both boundary windings. If the new control vector never vanished inside the cylinder, it would give a homotopy between loops of different windings in \(\mathbb R^2\setminus\{0\}\). At a resulting \(\lambda_M\), divide the entire input and the physical scattered field by \(b_0(\lambda_M)\). The resulting angular distribution and actual spatial illumination are exactly

\[
 \alpha_M=\delta_d+\sum_{j=1}^M\frac{b_j}{b_0}\tau_j,
 \qquad I_M=e^{iz}\left(1+\sum_{j=1}^M\frac{b_j}{b_0}D_j(z,\rho^2)\right).
 \tag{5}
\]

Before division, the angular distribution \(\beta_M=\sum_{j=0}^M b_j\tau_j\) has mass \(\langle\beta_M,1\rangle=b_0\), since every positive-order \(\tau_j\) annihilates constants. Its spatial polynomial factor \(\sum_{j=0}^M b_jD_j(z,\rho^2)\) has constant term \(b_0\), since \(D_j(0,0)=0\) for \(j\ge1\). By (4), \(b_0-1=(1-t)(q_*-1)\ne0\), because \(|q_*|=1/a>1\). Dividing both fields by \(b_0\) sets the mass of \(\alpha_M\) and the constant term of the polynomial in (5) **both equal to one**. The restriction of the inner scattered field to the exterior of the outer wall is the unique outgoing correction for \(I_M\) there. At the seed the degree-zero outgoing coefficient is \(i e^{i\chi}j_0(a)\ne0\). By uniform continuity near the compact seed family, the Cauchy data on the fixed enclosing sphere retain a nonzero degree-zero coefficient for all sufficiently small \(t\) and sufficiently large \(M\). This follows also by taking the spherical mean on that sphere and dividing by its nonzero radial factor \(H_0\). Division by \(b_0\ne0\) preserves the nonvanishing of that outgoing coefficient. These are equal, nonzero full far fields.

Both walls cannot be round spheres. For a ball of radius \(R\) about \(c\), translating a point angular distribution multiplies it by the nonvanishing smooth factor \(e^{i\omega\cdot c}\). Its spherical harmonic coefficients are at most polynomial in degree, and infinitely many degrees occur. Indeed, finite harmonic sums are smooth functions on \(S^2\) and cannot have singleton support. In each degree the scattered radial factor is \(-j_\ell(R)H_\ell(|x-c|)/H_\ell(R)\) times the incident regular-mode amplitude. The series extends analytically throughout \(\mathbb R^3\setminus\{c\}\). Indeed the fixed-argument large-degree estimates \(j_\ell(s)\sim s^\ell/(2\ell+1)!!\) and \(y_\ell(s)\sim-(2\ell-1)!!/s^{\ell+1}\) give superfactorial convergence on each closed positive radial annulus, including after each fixed number of derivatives. The limiting solution is real analytic by interior elliptic regularity. With different centers the common exterior field would extend through both centers by unique continuation, giving an entire outgoing solution and therefore zero. With the same center, matching in each active degree would require \(j_\ell(a')/H_\ell(a')=j_\ell(b')/H_\ell(b')\) for the candidate radii \(a'<b'\). For large \(\ell\) the ratio of the two sides in modulus is asymptotic to \((a'/b')^{2\ell+1}\), incompatible with infinitely many active degrees. This proves that at least one wall is nonspherical.

The same walls can be kept in a neighborhood where their physical far fields for the **pure** plane differ. For the original concentric seed balls the degree-one mismatch is nonzero because \(j_1(b)y_1(a)-j_1(a)y_1(b)=(b-a)/(a^2b^2)\). Continuity of the Dirichlet scattering problem under \(C^2\) perturbations gives a positive gap on a sufficiently small neighborhood. Continuity of the section, the choice of \(t\), and the Taylor approximation keep both actual walls there. This observation independently checks why a formal deletion of the derivative terms in (5) changes the experiment.

### Bounded fields with one propagation direction

The order-\(2M\) part of (5) has spatial coefficient \((b_M/b_0)\rho^{2M}/(2^M M!)\), which is nonzero. Along the positive axial ray the polynomial has degree \(M\) with leading coefficient \((b_M/b_0)i^M\). An outgoing field is \(O(r^{-1})\), so it cannot cancel this growth at infinity. The angular input vanishes on every neighborhood disjoint from \(d\), in particular on a neighborhood of the opposite **propagation direction** \(-d\). For large-sphere incoming radial data, the observation angle corresponding to momentum \(kd\) is the antipodal point \(-d\), as it is for the unit plane. Angular support alone does not fix amplitude, angular differential order, or spatial boundedness.

Let \(I\) be any tempered whole-space solution of \((\Delta+k^2)I=0\) with propagation support contained in \(\{d\}\). The Helmholtz equation gives \((|\xi|^2-k^2)\widehat I=0\), so in Cartesian Fourier variables \(\operatorname{supp}\widehat I\subset\{kd\}\). Every distribution supported at a point depends only on a finite Taylor jet there. Indeed it has order some \(m\) on a fixed compact neighborhood. If all derivatives through order \(m\) of a test function vanish at the point, multiply it by a cutoff equal to one in the ball of radius \(\epsilon\) and supported in the ball of radius \(2\epsilon\). This multiplication preserves its action. Taylor's formula and the cutoff derivative bounds make every sup norm up to order \(m\) of this product tend to zero. Its action therefore vanishes. Fourier inversion of the resulting finite combination of point-mass derivatives gives \(I(x)=e^{ikd\cdot x}P(x)\) with \(P\) a polynomial. A globally bounded whole-space Helmholtz field is tempered automatically.

Now assume \(I\) is bounded outside a compact set in any fixed nonempty open spatial cone. Its modulus is \(|P|\). If \(\deg P=m\ge1\), the nonzero highest homogeneous part \(P_m\) is nonzero in some unit direction \(\theta\) of that cone. On that ray \(|P(r\theta)|\sim r^m|P_m(\theta)|\), a contradiction. Thus \(I=Cp\), with \(C=P(0)=I(0)\). A uniform bound on the centered ball mean squares gives exactly the same conclusion: for \(m\ge1\) the change of variables \(x=Ry\) gives
\[
 \lim_{R\to\infty}\frac{R^{-2m}}{|B_R|}\int_{B_R}|I(x)|^2\,dx
 =\frac1{|B_1|}\int_{B_1}|P_m(y)|^2\,dy>0 .
\]
If \(I=H_k\alpha\), then \(C=I(0)=\langle\alpha,1\rangle\). Consequently unit angular mass gives \(I=p\) and \(I-p=0\). For arbitrary mass the conclusion is \(I=Cp\) and \(I-p=(C-1)p\). These statements apply also if the assumed open-cone bound is imposed on \(I-p\), since \(p\) has unit modulus.

The Taylor truncations in the construction converge in the local \(X_L\) norm to fields with a genuine continuous angular part, while their individual angular distributions have singleton support. Their growth is given explicitly in (2) and (5).

For the prescribed \(k,d\), take an orthogonal map \(Oe_3=d\) and replace \(x\) by \(kO^Tx\). Both shapes undergo the corresponding rotation and dilation, the plane becomes \(e^{ikd\cdot x}\), and all the boundary, radiation, common-field, and support conclusions persist.
