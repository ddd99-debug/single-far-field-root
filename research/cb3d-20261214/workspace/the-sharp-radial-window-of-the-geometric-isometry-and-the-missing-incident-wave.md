# The sharp radial window of the geometric isometry and the missing incident wave

## Statement

Fix \(k>0,\ |d|=1,\ p=e^{ikd\cdot x}\) in three dimensions. The original sound-soft experiment uses precisely \(p\), with outgoing scattered term \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\), and the entire complex \(F\). Each obstacle is nonempty, bounded, open and connected, with smooth compact embedded one-sided connected complete boundary and connected own exterior. Arbitrary topology is allowed. Let \(D\) be either of two such solids, \(G\) its own exterior, \(E\) the unbounded joint exterior, and \(C=G\setminus\bar E\ne\varnothing\). In particular for strict nesting take the inner solid for \(D\). Use the actual regions including any hidden common fluid in \(C\). The volume omitted in \(G\) by \(C\cup E\) is zero.

Write \(H\) for the Dirichlet Laplacian on \(G\), \(H_0\) for the direct sum of the Dirichlet Laplacians on \(C,E\), and take **any** \(m>0\). The positive-mass construction of 76-HK1 is
\[
 K=(H+m^2)^{-1/2},\quad J=(H_0+m^2)^{-1/2},\qquad S=K^{-1}J.
\]
Define \(d_n(v)=(I-S^n)v\) by large ball cutoff at fixed \(n\). Put
\[
 \alpha=(m^2+k^2)^{-1/2},\quad T_n=\frac{\alpha}{\pi}\log n,
 \qquad B_t(y)(r\theta)=\frac{{\bf1}_{0<r<t}}{r}
                   (e^{-ikr}y_-(\theta)+e^{ikr}y_+(\theta)).
\]
Here \(y\in{\cal Y}=L^2(S^2)\oplus L^2(S^2)\), ordered **incoming, outgoing**. Restrict spatial expressions to \(G\).

Use probes \(v=b p+W,\ b=0,1\), where \(W\) is any sum of an \(L^2\)-density Herglotz wave, finitely many incoming or outgoing fundamental solutions convolved with compact finite complex measures, and a compactly supported \(L^2\) function. Denote the two radial coefficients of \(W\) by \(z\). Precisely,
\[
             \|{\bf1}_{|x|<t}W-B_t(z)\|_2=o(\sqrt t).
\]
This includes all pairs from finite harmonic probes at infinity, and \(W=0\).

For comparison define \({\cal A}_b\subset{\cal Y}\) through bona fide scattering solutions. Let the incoming illumination vary temporarily over
\[
                 b p+{\cal H}\eta,\qquad
       {\cal H}\eta(x)=\int_{S^2}e^{ik\omega\cdot x}\eta(\omega)d\omega,
        \quad \eta\in L^2(S^2).
\]
Take the outgoing total \(U\) on \(G\), with zero trace at \(\partial D\). Retain only solutions satisfying the split Dirichlet condition, meaning that each compact smooth cutoff of \(U\) on \(G\) belongs to \(H^1_0(C)\oplus H^1_0(E)\) (cutoffs from the ambient space may cross both walls). Record the pair for \(U-bp\),
\[
        y_-=-\frac{2\pi}{ik}\eta(-\theta),\qquad
        y_+=\frac{2\pi}{ik}\eta(\theta)+F_{D,b,\eta}(\theta)/(4\pi).
\]
The resulting set is \({\cal A}_b\). It is finite-dimensional affine if nonempty, with translation space \({\cal A}_0\).

The following limits distinguish the two radiation signs using only \(S\), with a fixed mass and a single power \(n\) at a time.

* If \({\cal A}_b=\varnothing\), then \(\|d_n(v)\|^2/\log n\to\infty\).
* Otherwise let \(y_*\) be the nearest point to \(z\) in \({\cal A}_b\), and \(q=z-y_*\). Then
\[
 \begin{split}
   &\|K^{1/2}(d_n(v)-B_{T_n}(q))\|_2=o(\sqrt{T_n}),\\
   &\frac{\|K^{1/2}d_n(v)\|_2^2}{T_n}\longrightarrow\alpha\|q\|_{\cal Y}^2,
   \qquad
    \frac{\|d_n(v)\|_2^2}{T_n}\longrightarrow 2\|q\|_{\cal Y}^2.       \tag{1}
 \end{split}
\]
In particular the ordinary norm carries twice the mass visible in the resolved radial packet. The discrepancy \(d_n(v)-B_{T_n}(q)\) has squared norm \(T_n\|q\|^2+o(T_n)\), with \(o(T_n)\) squared norm on every bounded spectral interval of \(H\).

Here is the pure illumination consequence. When \(d_n(p)\) has finite limiting cost, recover \(y^0=-q\) from its resolved packet. From \(b=0\) probes recover \(P\), the orthogonal projection in \({\cal Y}\) onto \({\cal A}_0\), by the packet map \(z\mapsto z-q\) on a dense set. Then the least possible squared norm of an added angular density compatible with the cut is exactly
\[
              \frac{k^2}{4\pi^2}\|(I-2P_{--})y^0_-\|^2.             \tag{2}
\]
This subtraction accounts for all homogeneous modes even at a multiple chamber resonance. For a strictly nested pair zero in (2) means precisely equality for the prescribed pure wave. In the two-sided problem require the pure test separately on each nonempty side. No common choice of a diffuse density is inferred from separate finite costs.

The statements sharpen the logarithmic order and mixed threshold in 76-HK1–5. We include the arguments for the threshold. They do not decide the sign in (2) for all actual cuts.

## Proof

### Basic facts about the two ends and the cut

The usual exterior Dirichlet solution is used with the convention \(\Phi_k^+=e^{ikr}/(4\pi r)\), and \(\Phi_k^-=\overline{\Phi_k^+}\). We use the classical smooth-wall exterior Dirichlet theorem, Rellich uniqueness, interior unique continuation, Green's formula and the spectral theorem. We recall the particular analytic properties needed in the proof. On \(G\) the compact-to-local kernel of
\(R(a)=(H+a^2)^{-1}\) for \(\Re a>0\) has bounded analytic continuation near \(a=\pm ik\), separately. So does the decaying Dirichlet solution operator \(P_D(a)\) on smooth traces, locally in space. Indeed for a compact source subtract from the free potential with kernel \(\Phi_a(x)=e^{-a|x|}/(4\pi|x|)\) its exterior trace lift. For the lift take a double layer plus \(i\) times a single layer. The exterior trace is a nonzero half identity plus a compact analytic family on the smooth boundary in the trace space. At either real radiation sign a null trace gives a zero exterior solution by uniqueness, then the interior field satisfies a homogeneous Robin law with nonzero purely imaginary coefficient by the jumps. Green's identity forces both traces zero, hence the density is zero. Fredholm inversion and analytic perturbation give the assertion. The free compact-to-local mapping into \(H^2_{\rm loc}\) follows by the basic Newton potential estimate and the smooth parameter dependence, or local elliptic regularity. The total at either sign with incident \(p\) is \(p-P_D(\mp ik)p|_{\partial D}\). The scattered part for an entire incidence is a single layer with smooth density by Green representation of the zero-extended total and whole-space outgoing or incoming uniqueness.

For smooth \(\eta\), integrate in latitude about \(\theta\) and by parts at both endpoints to obtain the two stated coefficients of \({\cal H}\eta\), with \(O(r^{-2})\) remainder. For general \(L^2\) data the ball error statement follows by density. In fact
\(\|{\cal H}\eta\|_{B_t}^2\le C t\|\eta\|^2\) for \(t\ge1\), by majorizing the ball by a smooth rescaled bump and applying the Schur test to the kernel bounded by \(C t^3(1+t|\omega-\omega'|)^{-4}\). The same estimate holds for its gradient. Fundamental solutions with compact finite sources have the usual uniform far expansion, are locally \(L^2\) by Minkowski's inequality, and every pair of coefficients with finite harmonic expansions can be obtained. For the last assertion use outgoing and incoming multipoles beyond a ball (separation of spherical variables, with nonzero leading coefficients), cut them off near the origin, and apply the free fundamental solution of the appropriate sign to their compact Helmholtz source. Also \(\|B_t(y)\|^2/t\to\|y\|^2\) by radial oscillation. Thus pairs are unique.

For \(b=0\) the map of retained solutions to the eigenspace at \(k^2\) of the cut on \(C\), by restriction, is injective. Vanishing there gives vanishing on \(G\), forcing a radiating entire Herglotz wave to be zero, then its density to be zero by Fourier uniqueness. The eigenspace is finite-dimensional by compact embedding on a bounded open set using zero extension. Linearity proves the affine assertion. For an actual equal column, the restrictions on \(E\) agree and vanish on all of its boundary by continuity. At each relative boundary point in \(G\) the own field is continuous across this zero. Both cut pieces have the \(H^1_0\) property by truncating the real and imaginary parts of a compact cutoff toward zero at small heights and using interior approximation. Conversely when both pure tests succeed, the two totals on \(E\) coincide by outgoing Dirichlet uniqueness. The weak zero trace suffices, using interior radial cutoffs in the weak Green identity at infinity, then Rellich and continuation. If a side has empty \(C\), \(E=G\) there since a point of \(G\setminus E\) on the opposite smooth wall has material adjacent in \(G\), and a point off both walls outside \(E\) has an open neighborhood outside \(\bar E\). In strict nesting the larger solid contributes this automatic side.

### The mass forms and exponential localization

Use conjugate linearity in the first argument. Write \(R_0(a)=(H_0+a^2)^{-1}\) and \(D_a=R(a)-R_0(a)\). At real \(a>0\), \(R_0(a)f\) is the orthogonal projection of \(R(a)f\) in the Dirichlet energy with mass \(a\) onto the split form domain. In particular
\[
   \langle f,D_a f\rangle=\|D_a f\|_a^2,\qquad
   K-J=\frac2\pi\int_0^\infty D_{\sqrt{m^2+t^2}}\,dt\ge0.           \tag{3}
\]
Here \(\|u\|_a^2=\|\nabla u\|^2+a^2\|u\|^2\). The integral is norm convergent by scalar calculus. The isometric inclusion of the two form domains makes \(S\) an isometry on \(L^2(G)\). Since \(0\le J\le K\), there is a positive selfadjoint contraction \(L\) determined by \(K^{1/2} L K^{1/2}=J\) using the bounded form on the dense range of \(K^{1/2}\). Hence \(L K^{1/2}=K^{1/2} S\). It follows that
\[
 \begin{split}
 \|K^{1/2}(I-S^n)f\|&\le \|K^{1/2}f\|,\qquad
 \|K^{1/2}(I-S^n)f\|^2\le n\langle f,(K-J)f\rangle,\\
 \langle S^n f,(K-J)S^n f\rangle&\le (2n+1)^{-1}\|K^{1/2} f\|^2.    \tag{4}
 \end{split}
\]
Use \((1-x^n)^2\le n(1-x)\) and \((1-x)x^{2n}\le1/(2n+1)\) on \([0,1]\).

We specify all extensions of these formulas needed below. Choose a fixed ball of radius \(R_0\) containing the obstacles and the bounded cut pieces. For \(f\) supported on a unit annulus of large radius \(T\), the projection error satisfies, for \(a\ge m\),
\[
        \|D_a f\|_a\le C(1+a)e^{-a(T-R_0-4)}\|f\|.                \tag{5}
\]
Indeed multiply \(R(a)f\) by a cutoff vanishing on the ball of radius \(R_0+1\) and equal to one outside \(R_0+2\). The energy of the removed part is controlled by \(C(1+a)\) times the local \(L^2\) norm on the ball of radius \(R_0+3\), by the homogeneous equation tested with a cutoff times the solution. There the free Yukawa potential of \(|f|\) bounds the modulus by the maximum principle applied to all constant phases, and the desired estimate follows by Cauchy-Schwarz. The same estimates hold for \(a\) in positive compact intervals. Since \(\|K^{-1}D_a f\|=\|D_a f\|_m\le\|D_a f\|_a\), (3) applied to this annular \(f\) converges also in the form domain. Thus \((I-S)f=K^{-1}(K-J)f\) has norm \(O(e^{-mT}\|f\|)\), allowing a fixed polynomial loss as well. By summation any locally \(L^2\) input with polynomial ball bounds admits the cutoff definition of \(d_n\), with tail error bounded by \(n\) times a polynomial in \(T\) times \(e^{-mT}\) for a fixed input. The quadratic form (3) also extends, by the norm on the right, to these inputs. For any such input (4) on the first line, second inequality, extends by cutoff. No value of \(K^{1/2}f\) itself is needed there.

If \(U\) is a retained solution, \(d_n(U)=0\) for all \(n\). For a smooth cutoff \(U_T\) through radius \(T\) ending at \(T+1\), the split and unsplit sources \((H_0-k^2)U_T=(H-k^2)U_T=f_T\) agree, supported on that annulus and polynomially bounded in \(L^2\). This follows from the two weak equations and local form membership. Hence \(D_a U_T=-D_a f_T/(a^2+k^2)\), proving the claim by (3) and (5), and also \(D_a U=0\) in cutoff sense. It follows already that if a retained solution exists, then \(\|d_n(v)\|=O(\sqrt{\log n})\). Subtract \(U\) before computing \(d_n\), and truncate \(v-U\), with ball norm \(O(\sqrt T)\), at \(T=M\log n\) with \(mM>2\).

### Sharp penetration from the mass half-line

Throughout put \(R=(\log n)/2\), \(c=2\alpha/\pi\), so \(T_n=cR\). Consider a subsequence on which \(\|d_n(v)\|^2=O(R)\). Write
\[
 u_n=b p+g_n,\quad g_n={\bf1}_{|x|\le MR} W-d_n(v),
\]
where \(M\) is fixed with \(M>c+1\) and \(mM>4\). Thus \(\|g_n\|^2=O(R)\). On every compact interval \(I\subset(m,\infty)\) of positive length,
\[
                \int_I\|D_a u_n\|^2\,da\le C_I(1+R)^N e^{-2R}.     \tag{6}
\]
In fact apply the second line of (4) to the truncation of \(v\) at \(MR\), whose squared norm is \(O(R^3)\). Replacing the resulting \(S^n\) image by \(u_n\) costs a tail of the plane in (3) and a tail difference of \(d_n\) in \(L^2\), negligible by (5). The change of integration variable in (3) has positive weight on \(I\), and \(\|D_a u_n\|_a\ge a\|D_a u_n\|\).

Let \(\Pi\) denote the projection at \(k^2\) on the bounded cut \(C\), with zero projection if absent. We show that \(w_n=\Pi(u_n|_C)\) stays bounded and extract both profiles with the full length \(c\). For \(h\in C^\infty_c(C)\) set
\[
       F_n(a)=(a^2+k^2)\langle h,D_a u_n\rangle,\qquad
       b_n=\langle h,w_n\rangle.
\]
These are holomorphic functions of \(a\) in the right half-plane for the first expression, using
\[
       (a^2+k^2)R(a)p=p-P_D(a)p|_{\partial D}
\]
and only the bounded piece of \(R_0(a)\). The formula at real \(a\) follows by substitution and Yukawa uniqueness or annular cutoff. At \(a_*=\pm ik\), in a small fixed disk on \(\Re a=x\ge1/R\),
\[
            |F_n(a)+b_n|\le C_h(1+R|a-a_*|).
\]
Indeed the bounded-domain resolvent has polar part \(\Pi/(a^2+k^2)\). For the unsplit part, \(\|R(\bar a)h\|\le C_h x^{-1/2}\) follows by taking the imaginary part of the resolvent form on \(h\) and using the compact-to-local bound near the two banks. The usual distance to \([0,\infty)\) gives the global resolvent bound \(x^{-2}\) for both operators. A fixed compact trace lift and the unsplit resolvent then bound \(P_D(a)p|_{\partial D}\) locally by \(C(1+(1+|a|^2)x^{-2})\). These estimates and \(|b_n|=O_h(\sqrt R)\) give, for a fixed large integer \(N_0\),
\[
       |F_n(a)/(1+R(a-a_*))^{N_0}|\le C_h(1+|b_n|),\quad x\ge1/R.   \tag{7}
\]
Here \(N_0=10\) suffices.

On each fixed compact interval in \((m,\infty)\), \(|F_n|\le C_{\epsilon,h}\exp(-(1-\epsilon)R)\) for any fixed \(\epsilon>0\). To see the exponent, use (6) on a slightly larger interval. On that interval every fixed derivative is \(O_{j,h}(\sqrt R+1)\) by holomorphy on a fixed complex neighborhood and resolvent bounds. Average about the desired point with a smooth kernel of width \(e^{-\epsilon R}\) of mass one with moments through order \(j-1\) zero (a polynomial times a positive bump suffices by invertibility of its moment matrix). The \(L^2\) estimate costs \(O(e^{\epsilon R/2})\), and Taylor error costs \(O_{j,h}((1+\sqrt R)e^{-j\epsilon R})\). Take \(j\epsilon>1\).

Here the entire half-line matters. Fix \(m'>m\), large \(B>4(m'+k+1)\), and in the half disk \(\Re\zeta>0,\ |\zeta|<B\) slit along \([m',B)\) take
\[
         h_B(\zeta)=\frac2\pi\Re\arcsin(\zeta/m')-C\Re\zeta/B .
\]
The inverse sine continued from zero has real part between 0 and \(\pi/2\) there, with values 0 on the vertical axis and \(\pi/2\) on either slit bank. This also follows from the sine map of the half strip \(0<\Re z<\pi/2\). The function \(h_B\) is nonpositive on the outer semicircle with an absolute \(C\). For \(\Re\zeta\ge B/2\) use the uniform bound, elsewhere integrate the derivative from the axis at fixed imaginary part, with derivative bounded by \(C'/B\). The function is at most one on the slit. Apply the maximum principle to the logarithm of the normalized quotient in (7) at \(a=\zeta+1/R\), using the exponential interval estimate with room for constants. It is at most \(-(1-2\epsilon)R h_B(\zeta)\). The slit endpoint follows by continuity. At \(a=a_*+s/R\), \(s\ge2\) fixed, the comparison exponent tends to
\[
       -(1-2\epsilon)(s-1)
               \left(\frac{2}{\pi\sqrt{m'^2+k^2}}-\frac C B\right).
\]
In particular for any \(0<c'<c\) the normalized quotient is bounded for each such \(s\) by \(e^{-c'(s-1)}\) for all sufficiently large \(n\), upon first taking \(m'\) close to \(m\), \(B\) large and \(\epsilon\) small. Take one fixed \(s\) large enough that \(C_h(1+s)^{N_0}e^{-c'(s-1)}<1/2\). With the bound on \(F_n+b_n\) this proves boundedness of \(b_n\). Finitely many tests separate the eigenspace, hence \(w_n\) is bounded. It follows for either bank that
\[
   \limsup_n |F_n(a_*+s/R)|\le C_{h,c'}(1+s)^{N_0} e^{-c's}
                    \qquad(s\ge2,\ c'<c,\ c'>0).                   \tag{8}
\]

### Identification on the full resolved interval

Extend \(g_n\) by zero outside \(G\). Pass to a subsequence on which \(w_n\to w\) and
\[
  r e^{ikr}g_n(r\theta)\rightharpoonup a_-(t,\theta),\qquad
  r e^{-ikr}g_n(r\theta)\rightharpoonup a_+(t,\theta),
                 \quad r=Rt,
\]
weakly in \(L^2((0,\infty)\times S^2)\). The two bounds follow by polar integration. We claim that on \(0<t<c\) these functions are constant in \(t\) with pair \(y\in{\cal A}_b\).

For clarity, at \(a=-ik+s/R\) the large-pole kernel of \(R(a)\) from \(r\theta\) to the compact test region is
\[
       \frac{e^{-ar}}{4\pi r}
       [e^{a\theta\cdot x}-P_D(a)(e^{a\theta\cdot x}|_{\partial D})]
                 +O(e^{-sr/R}/r^2).
\]
Expand the free kernel including derivatives at the wall and subtract the trace solution. For fixed \(s\), the term in brackets converges uniformly to the outgoing total with incident \(e^{-ik\theta\cdot x}\). The radial error kernel is uniformly square integrable beyond a fixed radius, hence negligible against \(g_n\) after multiplication by \(a^2+k^2=O_s(R^{-1})\). The fixed compact part is negligible by the restricted resolvent bound. Replacing the bracket by its limit is legitimate since the leading radial kernel has norm \(O_s(\sqrt R)\). Thus the limit of \(F_n(-ik+s/R)/s\) is the Laplace transform at \(s\) of
\[
   \langle h,U_D^{+,b,\eta_t}-w\rangle,\qquad
            \eta_t(\omega)=-\frac{ik}{2\pi}a_-(t,-\omega).
\]
Here the superscript \(+\) denotes the outgoing solution for incidence \(bp+{\cal H}\eta_t\). The constant terms are from the plane and the split pole. At \(a=ik+s/R\) the same calculation uses the incoming total \(U_D^{-,b,\xi_t}\) with
\(\xi_t(\omega)=ik a_+(t,\omega)/(2\pi)\), and the same \(w\).

Both scalar integrands are constants plus \(L^2\) functions. By (8) they vanish on \((0,c)\) almost everywhere. Indeed push the finite measure \(e^{-t}f(t)dt\) for either integrand \(f\) by \(u=e^{-t}\). Its \(j\)-th moments are \(O_{c',h}((1+j)^{N_0}e^{-c'j})\). Its Cauchy transform therefore continues from infinity by its Laurent series through \((e^{-c'},1)\) with identical upper and lower values. The Poisson approximation from their difference gives zero measure on that interval. Let \(c'\uparrow c\). A countable dense set of tests now gives equality to \(w\) on \(C\) for almost every \(t\). On the connected \(G\) this determines each total uniquely, and determines its incident density for each chosen radiation sign by entire radiating uniqueness. Thus the densities are constant on that interval, and the two totals agree on \(G\).

The total there satisfies the split condition. Indeed \(w\) on \(C\) vanishes in \(H^1_0(C)\). At each point of \(\partial E\cap G\) the point lies on the other smooth wall and \(C\) locally occupies its material side. The smooth total must vanish there by the trace from that side. It vanishes already on \(\partial D\). Truncation as above gives the required form membership. By the stated far expansion in ball norm for each sign, the common total minus \(bp\) has coefficient pair \((a_-,a_+)=y\) on this interval. This proves the claim and also the assertion when \({\cal A}_b=\varnothing\).

On \(0<t<c\) the two weak radial profiles for \(d_n(v)\) are consequently \(q'=z-y\). For \(W\) this uses \(M>c\), the ball error and the oscillation of the opposite sign. For a test pair \(f=(f_-,f_+)\) smooth and compactly supported in \(0<t<c\) with smooth angular dependence put
\[
             Z_R(f)=\frac{e^{-ikr}f_-(r/R,\theta)+e^{ikr}f_+(r/R,\theta)}r .
\]
It lies far inside \(G\), and \(\|Z_R(f)\|^2/R\to\|f\|^2\). Direct differentiation gives \(\|(H-k^2)Z_R(f)\|=O_f(R^{-1/2})\). Hence
\[
   \|(K^\beta-\alpha^\beta)Z_R(f)\|=o(\sqrt R)
                     \qquad(\beta=-1/2,\,1/2,\,1)
\]
by scalar calculus, since the corresponding divided differences on the spectrum are bounded. Testing \(K^{1/2}d_n(v)\) against these packets, using \(\|d_n(v)\|=O(\sqrt R)\) and taking a supremum over unit tests gives
\[
         \liminf\frac{\|K^{1/2}d_n(v)\|^2}{T_n}
                    \ \ge\ \alpha\|z-y\|^2 .                      \tag{9}
\]
By density the same packet tests of \(d_n(v)\) apply to constant-in-\(t\) pairs on this interval, in particular \(B_{T_n}\). They need no form regularity at the endpoints. For positive \(\beta=1/2,1\) the replacement of \(K^\beta\) by \(\alpha^\beta\) extends to \(B_{T_n}(f_0)\) for each fixed angular pair \(f_0\), by boundedness and approximation. The same elementary conclusions for \(B_{M R}\) hold on any fixed longer interval with smooth dense packets there.

### A recovery construction at the sharp length

To match (9) we need a spatial extension of a fixed probe \(W\) of pair \(z\). For \(X\to\infty\) put
\[
           T=cX,\quad \ell=2X/\pi,\qquad
  E_X(a)=\frac{e^{-a L_0}}{(1+a)^6}
              \frac{\cosh(\ell\arccos(a/m))}{\cosh(\ell\pi/2)} ,
                                                                    \tag{10}
\]
where \(L_0\) is a fixed large positive distance chosen below. This use of \(E_X\) as a function is separate from the domain \(E\). Starting on \(0<a<m\), the even function of \(\arccos\) removes the branch at \(m\). It is holomorphic in a neighborhood of the closed right half-plane locally everywhere, with
\[
 |E_X(a)|\le e^{-L_0\Re a}|1+a|^{-6}\quad(\Re a\ge0),\qquad
 |E_X(a)|\le 2e^{-X}e^{-L_0 a}(1+a)^{-6}\quad(a\ge m).
\]
Indeed use \(0\le\Re\arccos(a/m)\le\pi/2\) on the slit domain and the purely imaginary bank values above \(m\). On the imaginary axis,
\(\arccos(i\lambda/m)=\pi/2-i\,\operatorname{arsinh}(\lambda/m)\). Thus \(|E_X(\pm ik)|\) is bounded below for \(X\) large. Write \(e_+(a)=E_X(a)/E_X(ik)\), \(e_-(a)=E_X(a)/E_X(-ik)\). Uniformly on bounded real \(u\),
\[
  e_+(i(k+u/T))\longrightarrow e^{-iu},\qquad
  e_-(-i(k+u/T))\longrightarrow e^{iu},                             \tag{11}
\]
since \(T=\ell/\sqrt{m^2+k^2}\). The first derivatives in \(\lambda\) on a fixed interval about \(k\) are \(O(T)\).

We construct \(W_X\in L^2(\mathbb R^3)\) such that
\[
 \begin{split}
    \|W_X-B_T(z)\|_{L^2(\mathbb R^3)}&=o(\sqrt T),\\
    \langle W-W_X,(K-J)(W-W_X)\rangle&\le C e^{-2X}.               \tag{12}
 \end{split}
\]
In the second line restrict to \(G\) and use (3) in cutoff sense. A compact \(L^2\) summand is simply retained. We construct the other summands with \(W-W_X\) vanishing on a fixed ball large enough to contain the cut, the walls and the comparison cutoffs in (5). On that ball the free resolvent at real \(a\ge m\) of this difference, including its first spatial derivatives, will be bounded by \(C(1+a)^N e^{-X-a}\). This suffices for (12). In fact the unsplit solution differs there from the free solution by the homogeneous Dirichlet lift of its trace. For the lift the maximum principle bounds its modulus by the trace supremum. The local energy estimate for the unsplit solution with zero trace and no source there and the cut comparison of (5) give the same bound with polynomial loss in \(a\) for the projection error. These comparisons extend by annular summation at fixed \(X\), or by local passage from compact cutoffs. The free convolutions converge absolutely locally for real \(a>0\) away from local singularities of the inputs, and the difference vanishes near all the test regions. We give the details of both constructions to handle arbitrary \(L^2\) angular data.

**Radiating sources.** First use one outgoing pole at the origin. Replace its numerator \(e^{ikr}\) for \(r\ge0\) by \(\phi_X(r)\) defined by
\[
             \int_0^\infty e^{-ar}\phi_X(r)\,dr
                          =\frac{1-e_+(a)}{a-ik}\qquad(\Re a>0).
\]
For an elementary construction, the inverse Fourier transform of \(e_+(i\lambda)\), using \(e^{i\lambda r}d\lambda/(2\pi)\), is supported in \([L_0,\infty)\) by closing the \(a\)-contour to the right for \(r<L_0\). It is integrable with polynomial decay by repeated integration by parts at fixed \(X\), using (10) on the axis. Its Laplace transform is \(e_+(a)\) by Cauchy's formula on the right half-plane. Convolve it with \({\bf1}_{r\ge0}e^{ikr}\) and subtract that convolution from the latter function. The resulting \(\phi_X\) agrees with \(e^{ikr}\) through \(L_0\) and decays at infinity, since \(e_+(ik)=1\). Plancherel and (11) give
\[
       \int_0^\infty|\phi_X(r)-{\bf1}_{r<T}e^{ikr}|^2\,dr=o(T).
\]
Indeed on dividing by \(T\) the transformed error integral has integrand
\(|e_+(i(k+u/T))-e^{-iu}|^2/(2\pi u^2)\), dominated by \(C\min(1,u^{-2})\) by the derivative bound. This gives the spatial estimate with denominator \(4\pi r\).

The removed radial tail divided by \(4\pi r\) has free resolvent inside radius \(L_0\) equal to
\[
            \frac{\sinh(a r)}{ar}\ \frac{e_+(a)}{4\pi(a-ik)} .
\]
Indeed the solution is regular radial and homogeneous there, and its central value is the Laplace integral with the indicated constant. Translate to each source point and integrate against the finite measure. Take \(L_0\) larger by at least two than every distance from the comparison ball to these source points. This proves the required exponentially small local resolvent and derivative estimates at \(a\ge m\), using the integral of \(e^{a\omega\cdot x}\) over the unit sphere for the regular radial factor. Translating the sharp spatial cutoff by a bounded amount costs \(O(1)\) in norm on the outer annulus. Minkowski's inequality, then the usual far expansion on the ball of radius \(T\), give the first line of (12). Use complex conjugation for incoming sources with conjugated densities.

**Herglotz summand.** For real \(\lambda\) put
\[
 j_X(\lambda)=\frac{\lambda}{k}
  \frac{e_-(-i\lambda)-e_+(i\lambda)}{2\pi i(\lambda-k)},\qquad
 W_X(x)=\int_{\mathbb R} j_X(\lambda)
                  \int_{S^2} e^{i\lambda\omega\cdot x}\eta(\omega)d\omega\,d\lambda .
\]
The value at \(k\) is removable. The factor \(\lambda\) handles the low frequency in three-dimensional Plancherel. For \(|x|<L_0\), close the first integral term for each \(\omega\) in the upper half-plane and the second in the lower half-plane, using symmetric principal values at \(k\). Both half residues add, giving exactly \({\cal H}\eta\). Division by \(\lambda^2+a^2\) computes the free resolvent since the Yukawa kernel is integrable and the superposition absolutely convergent. The half residues at \(k\) give the free resolvent of \({\cal H}\eta\). The only errors are the residues at \(ia,-ia\), bounded with first derivatives on the comparison ball by \(C(1+a)^N e^{-X-a}\), by (10) and choosing \(L_0\) also larger by two than its radius. The contour estimates follow from the exponential factor and the sixth power in (10). This proves the needed local assertion.

For the spatial estimate, polar Plancherel gives the squared norm
\[
   (2\pi)^3\int_0^\infty\int_{S^2}
   \frac{|j_X(\lambda)\eta(\omega)+j_X(-\lambda)\eta(-\omega)|^2}
   {\lambda^2}\,d\omega\,d\lambda .
\]
By (11) and the same dominated convergence as for the radiating numerator,
\[
   \int_{\mathbb R}\left|
          \frac{j_X(\lambda)}{\lambda}-
          \frac{\sin(T(\lambda-k))}{\pi k(\lambda-k)}
                        \right|^2\,d\lambda=o(T).                   \tag{13}
\]
In particular the negative half-line contributes \(o(T)\) in squared norm, and
\(\|W_X\|^2/T\to 8\pi^2\|\eta\|^2/k^2\), using the elementary Fourier norm of the sinc function. To identify the packet, first take smooth \(\eta\), and retain only \(k/2<\lambda<3k/2\), with \(o(\sqrt T)\) error in space by (13). On \(r\ge1\) the angular integral has leading terms
\[
       \frac{2\pi}{i\lambda r}
          \big(e^{i\lambda r}\eta(\theta)-e^{-i\lambda r}\eta(-\theta)\big)
\]
and uniform \(O_\eta(r^{-2})\) error. The integral of \(|j_X|\) on this frequency interval is \(O(\log(2+T))\), by (10) and the derivative bound. This bounds both the error in spatial norm and the retained integral on \(r<1\) by \(o(\sqrt T)\). In the leading terms replace \(j_X/\lambda\) by the sinc expression on the whole line, with \(o(\sqrt T)\) error by one-dimensional Plancherel and (13). Fourier inversion gives exactly the two sharp radial packets. The estimates extend by density to every \(L^2\) density, since the spatial maps divided by \(\sqrt T\) have uniformly bounded norms. This completes (12).

### Saturation, the other half of the norm and the pure test

Suppose now \({\cal A}_b\ne\varnothing\). For any retained solution \(U\) of pair \(y\), \(v-U\) is a probe of the class \(W\) on \(G\), of pair \(z-y\), using the single layer representation. Use (12) on that probe with \(X=R+\sqrt R\), and denote the result by \(f_X\). By (4) and \(d_n(U)=0\),
\[
    \|K^{1/2}d_n(v)\|\le\|K^{1/2} f_X\|+C\sqrt n\,e^{-X}.
\]
Replacing the cutoff \(cX\) by \(T_n\) costs \(o(\sqrt R)\) since the lengths differ by \(o(R)\). The packet calculation for positive powers of \(K\) shows that the limsup in (9) is at most \(\alpha\|z-y\|^2\) for every such \(y\). Along every weakly convergent subsequence of the bounded profiles the lower bound therefore forces the nearest point \(y_*\), uniquely, and equality of the limiting squared norm. Testing against \(K^{1/2}B_{T_n}(q)\) gives the same inner product limit after division by \(T_n\), by the packet calculation with \(K\) and the weak radial limits. Expanding the square proves the first line of (1), for the full sequence since the extraction applied to every subsequence.

For the ordinary norm take \(U_*\) realizing \(y_*\), and \(f={\bf1}_{r<MR}(v-U_*)\) with \(M\) as in (6). We have
\[
       d_n(v)=(I-S^n)f+o(1),\qquad
       \|f-B_{MR}(q)\|=o(\sqrt R)
\]
by (5) and the ball expansion. Since \(S\) is isometric,
\[
             \|d_n(v)\|^2=2\Re\langle f,d_n(v)\rangle+o(R).
\]
The inner product equals \(T_n\|q\|^2+o(R)\). Indeed on any fixed scaled interval \((0,M)\), the first line of (1) already proved gives
\(\langle Z_R(h),d_n(v)-B_{T_n}(q)\rangle=o(R)\) for smooth packets supported in this interval, by testing with \(K^{-1/2} Z_R(h)\). Extend by density as both vectors have norm \(O(\sqrt R)\), and use \(B_{MR}(q)\) for the test. This proves the ordinary norm limit, and the same pairing with \(B_{T_n}\) proves the discrepancy assertion. The spectral assertion follows from the lower bound for \(K^{1/2}\) on bounded spectral intervals.

Finally the packets determine the two coefficients separately by the indicated weak tests. For \(b=0\) the recovered nearest point is \(Pz\) on all finite harmonic pairs. Each homogeneous matched pair has equal norms of its two components by the imaginary Green identity on a large sphere. For smooth angular data the differentiated expansion gives this immediately, with the cross term real in the radial flux. For \(L^2\) angular data approximate the density by smooth ones for the **one-body** problem, using continuity of its far field under local convergence of the incident traces, so equality persists. Thus \({\cal A}_0\) is the graph of an isometry on its finite-dimensional space of incoming components \(V\). By taking an orthonormal basis of \(V\) and normalizing the corresponding pairs by \(1/\sqrt2\), one gets \(2P_{--}=\Pi_V\). Since \({\cal A}_1=y^0+{\cal A}_0\), its incoming components are \(y^0_-+V\). The scale between incoming component and density gives (2). The minimum is attained. Zero permits the prescribed coefficient-one plane by itself, and the converse follows from the same identity.

The argument uses the geometric isometry and analytic resolvents to separate pure and mixed input. It does not establish that every nonempty legal cut either has infinite plane cost or has a nonzero minimum in (2). The original uniqueness question remains open.
