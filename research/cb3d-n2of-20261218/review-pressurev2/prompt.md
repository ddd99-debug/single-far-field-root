Run_id: 20261218T101756Z_33fce0755425. Statement: On a strict coaxial shell with smooth compact embedded walls, with a two-dimensional axial real Dirichlet eigenspace as in P1, suppose $u=\Phi c$ is the restriction of the inner physical total $e^{ikz}+u^s$ and the complete complex far fields agree. Use the same origin for $Z$ and the amplitude $u^s\sim e^{ikr}f(\mu)/r$, $\mu=\omega_z$, $w=1-\mu^2$. Assume $C=[\Re c,\Im c]$ invertible. Then each pressure matrix H of (P3) satisfies $C^t H C=\sigma I_2$, where in the same order the scalars are
\[
 \begin{array}{ll}
 -\dfrac{k}{4}\int_{-1}^1\mu w|f|^2\,d\mu,&
 \dfrac{k}{4}\int_{-1}^1\mu w^2\Im(\bar f f')\,d\mu,\\[4pt]
 -\dfrac{k}{2}\int_{-1}^1\mu w^2|f|^2\,d\mu,&
 -k\int_{-1}^1\mu w^3\Im(\bar f f')\,d\mu .
 \end{array}                                                     \tag{P5}
\]
A nonzero singular form, an indefinite form, or two nonproportional nonzero forms exclude this candidate. The mixed angular integrals depend on phase data beyond intensity as functionals on analytic amplitudes. There is no assertion that every shell fails these tests. No conclusion about the joint sign of the lower-order terms is part of the statement.. Proof:
# Lemma P1. Reduction of the ordered operators

## statement
Use smooth real axisymmetric Helmholtz solutions on the strict coaxial shell of the question, with zero traces on both walls. Let $\Phi=(\phi_1,\phi_2)$ be an ordered basis of their two-dimensional space. The normal $\nu$ on each wall points out of its **material**. Write
\[
 B(v,w)=\frac1{4\pi}\int_{\partial D}(v\partial_\nu w-w\partial_\nu v)\,dS,
 \qquad H(P,Q)[\phi]=B(P\phi,Q\phi)
\]
where brackets mean the real quadratic form on $\phi\in\mathrm{span}_{\mathbb R}\Phi$. Its matrix is obtained by symmetric polarization, retaining both real indices. Use
\[
 E=\partial_z/k,\quad T=1+E^2,\quad
 Y=\partial_1/k,\quad Z=z\partial_1-x_1\partial_z,\quad
 U=[A_0,E],\quad A_0=-\sum_{a<b}(x_a\partial_b-x_b\partial_a)^2,
 \qquad D_*=U+2E.
\]
On axial solutions $D_*=-2(kzT+\rho\partial_\rho E)$. All displayed fluxes are wall independent. On this space,
\[
 \begin{aligned}
 H(Y,EY)&=\tfrac12 H(1,ET),&
 H(T,ET)&=H(1,ET^2),\\
 H(Y,EZT)&=-\tfrac14 H(T,ED_*),&
 H(T,EUT)&=-4H(YT,EZT).                                     \tag{P1}
 \end{aligned}
\]
For even $m\ge2$, $H(T,E^mUT)=-mH(1,E^{m-1}T^3)$, while $H(T,UT)=0$. For odd $m$ the operator between the two undifferentiated arguments after antisymmetrizing by transposition is $T(E^mU+mE^{m-1}T)T$. Also $H(T,E^mT)=0$ for even $m$.

## proof
Translations and rotations commute with Helmholtz. Green's formula in the shell, with shell normal $-\nu_A$ and $+\nu_B$, gives wall independence. Evaluate first on a smooth closed surface in the shell parallel to the inner wall at small positive distance. For a generator $X$ of rigid motions, simultaneously moving the arguments by its flow leaves the flux unchanged. Indeed this is flux on the moved surface, and the two surfaces are homologous through the shell, where the current is divergence free. Differentiating gives $B(Xv,w)=-B(v,Xw)$. This applies also to derivatives of solutions, and passes to either wall. Hence the formal transpose reverses products and negates generators. In $B(\phi,S\phi)$ only $(S-S^t)/2$ contributes.

Put $Y_j=\partial_j/k$, $Z_j=z\partial_j-x_j\partial_z$ for $j=1,2$. Then $[Z_j,E]=-Y_j$, $[Z_j,Y_j]=E$ and
\[
 U=\sum_j(Z_jY_j+Y_jZ_j),\quad U^t=U,\quad
 [U,E]=-2\sum_jY_j^2=2T,\quad [U,T]=4ET
\]
on solutions. Also $D_*=2\sum Z_jY_j$, giving the axial expression. In pairing against axial fields the azimuthal averages of $Y^2$ and $YZ$ on axial inputs are $-T/2$ and $(U-2E)/4$, by averaging the two coordinate directions. Transfer the first factor in each flux. The second line of (P1) follows since
$TE(U+2E)=E(U-2E)T$ and $TE^2T$ is self-transpose. The first line follows immediately by the same transfer. Finally the skew part of $TE^mUT$ is $T(E^mU-(-1)^mUE^m)T/2$, yielding the parity assertions. No exterior interpretation of arbitrary shell modes is needed.

# Lemma P2. Full pressure integrands

## statement
Write $\nu=(a,b)$, $\tau=(-b,a)$ on the open meridian, with $\partial_l=\partial_\tau$ denoted by a dot, $\dot\nu=\lambda\tau$, $\kappa=\lambda+a/\rho$. The following finite formulas use only $q=\partial_\nu\phi$, its tangential derivatives, and geometry. They include every lower order term through the indicated operations. For an axial field F let $J_F=(h,r)$ consist of its trace and material normal derivative, and for a field with azimuthal factor $\cos\varphi$ let $J_F$ refer to its two coefficients after removing that factor. Start with $J_\phi=(0,q)$ and use these linear operators on pairs, always on axial inputs for the derivative rules:
\[
 \begin{split}
 N&=-\kappa r-\ddot h+(b/\rho)\dot h-k^2h,\qquad X=\dot r-\lambda\dot h,\\
 \mathsf E J&=k^{-1}(b r+a\dot h,\ bN+aX),\\
 \mathsf Y J&=k^{-1}(a r-b\dot h,\ aN-bX),\qquad
 \mathsf T=1+\mathsf E^2,\\
 \mathsf D J&=-2k\{z\mathsf T J+\rho\mathsf Y\mathsf E J
       +(0,b(\mathsf T J)_1+a(\mathsf Y\mathsf E J)_1)\},
 \qquad \mathsf U=\mathsf D-2\mathsf E .                         \tag{P2}
 \end{split}
\]
Here subscript 1 refers to the trace. In $\mathsf D$ the radial derivative uses the coefficient of $\cos\varphi$ only, giving an axial output.
For $J=(h,r)$ and $K=(g,s)$ define
\[
 \mathcal S_m(J,K)= b\{\dot h\dot g+(m^2/\rho^2-k^2)hg-rs\}
              -a\{r\dot g+s\dot h\}.
\]
Define $I_m(J,K)=\int_\Gamma \rho\,\mathcal S_m(J,K)\,dl$. With $J=J_\phi$, the four quadratic forms are
\[
 \begin{array}{ll}
 H(Y,EY)= I_1(\mathsf YJ,\mathsf YJ)/(4k),&
 H(Y,EZT)=-I_0(\mathsf TJ,\mathsf DJ)/(8k),\\
 H(T,ET)= I_0(\mathsf TJ,\mathsf TJ)/(2k),&
 H(T,EUT)= I_0(\mathsf TJ,\mathsf U\mathsf TJ)/(2k).              \tag{P3}
 \end{array}
\]
In particular $J_{Y\phi}=k^{-1}(aq,-a\kappa q-b\dot q)$.

For clarity, at a fixed open point choose $\alpha$ with $a+ib=e^{i\alpha}$. The highest total derivative terms in the four $\mathcal S_m$ above, in reading order before the outside factors, are
\[
 \begin{array}{ll}
 k^{-2}\sin(3\alpha)\dot q^2,&
 2k^{-3}(z\sin(5\alpha)+\rho\cos(5\alpha))\ddot q^2,\\
 -k^{-4}\sin(5\alpha)\ddot q^2,&
 2k^{-5}(z\sin(7\alpha)+\rho\cos(7\alpha))\ddot q\,q^{(4)} .
 \end{array}                                                     \tag{P4}
\]
All remainders are specified by (P2) and the following equivalent explicit prescription. For either input pair L set $v_L=\dot L_1+iL_2$, write $v_L=v_L^0+\delta_L$, and take
\[
 v^0_{\mathsf YJ}=k^{-1}e^{-i\alpha}\dot q,\quad
 v^0_{\mathsf TJ}=ik^{-2}e^{-2i\alpha}\ddot q,\quad
 v^0_{\mathsf DJ}=-2ik^{-1}(z-i\rho)e^{-2i\alpha}\ddot q,\quad
 v^0_{\mathsf U\mathsf TJ}=-2ik^{-3}(z-i\rho)e^{-4i\alpha}q^{(4)}.
\]
To each principal term add exactly
\[
 \Re\{(b+ia)(v_L^0\delta_K+\delta_L v_K^0+\delta_L\delta_K)\}
 +b(m^2/\rho^2-k^2)L_1K_1
\]
for its input pairs L and K. These formulas take place before any tangential integrations by parts.

## proof
At the wall, $\nabla^2 F(\nu,\nu)=N$ by the boundary expression for the Laplacian and $\dot\rho=-b$. Also $\nabla^2 F(\nu,\tau)=X$ by differentiating r. The decompositions of the axial and radial vectors are $b\nu+a\tau$ and $a\nu-b\tau$. These identities give $\mathsf E,\mathsf Y$. The remaining rules are products using P1, including the normal derivatives of $z,\rho$.

For any smooth real Helmholtz solution v near the integration surface,
\[
 4\pi k B(v,Ev)=\int_{\partial D}
  \{b(|\nabla_\Gamma h|^2-k^2h^2-r^2)-2r\nabla_\Gamma z\cdot\nabla_\Gamma h\}\,dS .
\]
Indeed the surface flux vector $v\nabla v_z-v_z\nabla v$ differs from
$e_z(|\nabla v|^2-k^2v^2)-2v_z\nabla v$ by the divergence in index j of the antisymmetric tensor $\delta_{jz}v\partial_i v-\delta_{iz}v\partial_jv$. Its integral against the normal vanishes on a closed surface by Stokes, even with only a collar of definition. Take the interior parallel surface limit if necessary. By transposition $B(v,Ew)=B(w,Ev)$, so ordinary polarization supplies the mixed formula. For order zero the azimuthal integration gives $2\pi$. For order one it gives $\pi$ for either squared sine or squared cosine, with the extra $hg/\rho^2$ from the azimuthal derivatives. This proves (P3) using (P1). Smooth axial functions at the poles are even in transverse distance in local graph coordinates. Order-one coefficients vanish at least linearly there. Thus the apparent singular factors in the surface formulas give their regular limits as required for integration.

For the derivative count start from $v_J=iq$. Under $\mathsf E$ the top part of $v$ maps to $e^{-i\alpha}\dot v/k$, and under $\mathsf Y$ to $-ie^{-i\alpha}\dot v/k$, by (P2) with coefficients frozen for the highest order. Traces are one derivative lower. This gives the four $v^0$ and (P4) by expanding $\Re((b+ia)v_Lv_K)$. The remainder prescription is the exact product expansion, including the trace terms.

# Theorem. Four ordered low order pressure tests including rotation

## statement
On a strict coaxial shell with smooth compact embedded walls, with a two-dimensional axial real Dirichlet eigenspace as in P1, suppose $u=\Phi c$ is the restriction of the inner physical total $e^{ikz}+u^s$ and the complete complex far fields agree. Use the same origin for $Z$ and the amplitude $u^s\sim e^{ikr}f(\mu)/r$, $\mu=\omega_z$, $w=1-\mu^2$. Assume $C=[\Re c,\Im c]$ invertible. Then each pressure matrix H of (P3) satisfies $C^t H C=\sigma I_2$, where in the same order the scalars are
\[
 \begin{array}{ll}
 -\dfrac{k}{4}\int_{-1}^1\mu w|f|^2\,d\mu,&
 \dfrac{k}{4}\int_{-1}^1\mu w^2\Im(\bar f f')\,d\mu,\\[4pt]
 -\dfrac{k}{2}\int_{-1}^1\mu w^2|f|^2\,d\mu,&
 -k\int_{-1}^1\mu w^3\Im(\bar f f')\,d\mu .
 \end{array}                                                     \tag{P5}
\]
A nonzero singular form, an indefinite form, or two nonproportional nonzero forms exclude this candidate. The mixed angular integrals depend on phase data beyond intensity as functionals on analytic amplitudes. There is no assertion that every shell fails these tests. No conclusion about the joint sign of the lower-order terms is part of the statement.

## proof
Each original P and Q in the four pairs kills the plane because $Yp=Tp=0$. All $Pu,Qu$ continue as outgoing fields. The outgoing symbols are $Y\mapsto i\omega_1$, $Z\mapsto-\omega_1\partial_\mu$ on axial inputs, $E\mapsto i\mu$, $T\mapsto w$, $U\mapsto i(2\mu-2w\partial_\mu)$. The latter follows from P1 by applying the rotation generators to the first-order amplitudes $i\omega_j f$ and using $Z_j\omega_j=\mu$, $Z_j\mu=-\omega_j$ on the sphere. The leading terms can be differentiated to each fixed order by expanding the exterior Green kernel of a fixed enclosing sphere after removing $e^{ikr}/r$. Its remainder is smooth in direction and inverse radius. Integrating the bilinear and sesquilinear Wronskians at infinity gives
\[
 B(Pu,Qu)=0,\qquad B(\overline{Pu},Qu)=
 \frac{ik}{2\pi}\int_{S^2}\overline{h_P}h_Q\,d\omega .
\]
The first equation equates the two real diagonal forms and kills the symmetric cross term. The real part of the second gives the sum of the two diagonal forms. Therefore $\sigma=-k/(4\pi)$ times the imaginary part of the sphere integral. In particular the second pair has symbols $i\omega_1f,-i\mu\omega_1(wf)'$, with $\int_0^{2\pi}\omega_1^2d\varphi=\pi w$. The last pair has symbols $wf,-2\mu^2wf+2\mu w(wf)'$. Substitution gives exactly (P5).

A real basis change $\Phi\mapsto\Phi R$ acts by $H\mapsto R^t H R$ and $C\mapsto R^{-1}C$, so the tests are intrinsic. The first and third are pure translation tests of the type in the frozen R1590, here applied only to axial modes. For example changing the analytic amplitude $1$ to $\exp(i\mu^2)$ preserves its intensity while changing both mixed functionals from zero to nonzero. This checks dependence as angular functionals only, with no assertion of physical realizability of those example amplitudes. The explicit leading coefficient $\sin(3\alpha)=3b-4b^3$ in the first pressure integrand tends to opposite values at the two poles, since $b=-1$ at the south pole and $b=1$ at the north pole. This does not decide the sign of the integral with its full weights and lower terms.


Use AGENTS.md to verify the above proof for the statement.