# A circular receiver with the full zero and first angular triple

## 1. Target and the exactly tuned comparison cylinder

Write \(M(x,y,z)=(-x,y,z)\), \(z+i y=\rho e^{i\theta}\), and \(Q=MA\setminus\overline A\). The model frequency is one. We construct a smooth rotational solid \(A\), with legal connected interior, boundary and own exterior, for which the whole Dirichlet eigenspace of \(Q\) at one is
\[
            f_0(s,\rho),\qquad
            f_1(s,\rho)\cos\theta,\qquad
            f_1(s,\rho)\sin\theta,\qquad s=-x\ \text{in }Q .     \tag{CY1}
\]
The zero angular member is the second level in angular order zero. The first angular pair is at the ground level of order one. The rest of the full spectrum is separated. We obtain an exact analytic wall collar of (PC11) near the sole crossing circle \(\{x=0,\rho=b\}\), a positive meridian sign for each factor near the circle, opposite pole signs for the zero angular normal derivative, and six independent smooth shape columns for the full symmetric matrix. The crossing circle and the analytic collar receive no motion in the calibration of this receiver.

Let \(j_0,j_1\) be the first positive zeros of the ordinary Bessel functions \(J_0,J_1\), respectively. Put
\[
       R^2=\frac{4j_1^2-j_0^2}{3},\qquad
       L^2=\pi^2\frac{4j_1^2-j_0^2}{j_1^2-j_0^2},
                   \qquad b=R .                                 \tag{CY2}
\]
Here \(L\) denotes cylinder length, independent of any angular cutoff or distance to illumination plates. In particular \(L/4<\pi\). For elementary bounds, \(j_0<5/2\) follows by evaluating the \(J_0\) series at \(5/2\). The partial sum through \((25/16)^4/(4!)^2\) is a negative upper bound by decreasing alternating terms in the tail. For \(0<z\le3,\ v=z^2/4\), the series for \(2J_1(z)/z\) is bounded below by \(1-v/2+v^2/12-v^3/144\), decreasing and positive on \([0,9/4]\). Thus \(j_1>3\), implying both \(L/4<\pi\) and \(b^2>23/4\).

On \(Q_0=\{0<s<L,\ \rho<R\}\) the two numbers
\[
             j_0^2/R^2+4\pi^2/L^2,\qquad
             j_1^2/R^2+\pi^2/L^2
\]
equal one. The corresponding meridian factors, with positive normalization constants, are
\[
      f_0^0=c_0\sin(2\pi s/L)J_0(j_0\rho/R),\qquad
      f_1^0=c_1\sin(\pi s/L)J_1(j_1\rho/R).                     \tag{CY3}
\]
Choose the real three functions in (CY1) orthonormal in ordinary volume. Separation uses the exact three-dimensional energy. In angular order \(m\ge0\) the meridian form is, up to the angular normalization,
\[
  \int\big(|f_s|^2+|f_\rho|^2+m^2\rho^{-2}|f|^2\big)\rho\,d\rho\,ds,
                \qquad \|f\|^2=\int |f|^2\rho\,d\rho\,ds.        \tag{CY4}
\]
Use the subspaces of \(H^1_0\) of the solid domain. In particular zero order does not impose a Dirichlet boundary at the axis. On the product cylinder expand first in the sine basis in \(s\). The radial eigenfunction solves Bessel's equation and regularity at the axis excludes the singular solution, also the logarithmic one at \(m=0\). The radial Dirichlet levels thus use the successive positive Bessel zeros. Nonzero radial solutions satisfying regularity are unique up to scale, and an endpoint zero is simple by ordinary differential equation uniqueness.

The second positive zero of \(J_0\) exceeds \(j_1\). Indeed \(J_0'=-J_1\) and \((zJ_0')'=-zJ_0\) show there is no such critical point up to \(j_0\), whereas Rolle's theorem gives one before the second zero. Thus in order zero the first axial mode with first radial zero is the only level below one, and the second axial mode with that radial zero is simple at one. In order one the first axial and radial modes give the only meridian level at one. For all \(m\ge1\) the common form core away from the axis follows by a cutoff at \(\rho\in[\delta,2\delta]\). The gradient error is bounded by a constant times the integral of \(|f|^2/\rho\) on this band, tending to zero. Thus in \(m\ge2\) the ground energy exceeds the order-one ground energy by at least \((m^2-1)/R^2\). These facts prove that the full isolated cluster at one is precisely three-dimensional, with just one lower eigenvalue counted with real multiplicity.

## 2. A smooth one-sided receiver with fixed analytic collar

Put \(t=\rho-b,\ a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2\). For the prescribed (PC11) sheet write \(d_0=1/(4b^2)\), \(\nu_0=1+1/(4b^2)\). Use the analytic local solution
\[
    (\partial_x^2+\partial_t^2+1+1/[4(b+t)^2])T=0,\qquad
    T(0,t)/\sqrt b=t^2/2+(d_0-\nu_0/24)t^4,\quad T_x(0,t)=0 .
\]
This is the noncharacteristic analytic Cauchy problem, with the even solution in \(x\). Its quadratic term divided by \(\sqrt b\) is \(au\), the cubic is zero, and on \(a=0\) the quartic is \(-d_0u^4\). For the last calculation the two contributions are
\(\nu_0(-x^2t^2/4+x^4/12)\) and \((d_0-\nu_0/24)\Re(t+i x)^4\). Divide \(T(uv,u)\) in \((a,u)\) coordinates by \(\sqrt b\,u^2\) and solve for \(v\) near zero, using the derivative one there. The chosen sheet is
\[
           a=h_0(u),\qquad h_0(u)=d_0u^3+O(u^4).
\]
Since \(x=(u-h_0(u))/\sqrt2\), this sheet has an analytic description \(\rho=b+f(x)\) with \(f(x)=x+O(x^3)\) and \(f'>0\) close to zero. In particular \(f\) is fixed by \(b\) before the smoothing parameter below.

We give a meridian construction with small \(\delta>0\). Take a smooth cutoff \(0\le\chi\le1\) equal to one on \([0,1]\), positive before 2 and zero on \([2,\infty)\). For \(0\le y\le b\) set
\[
       g_\delta(y)=\int_0^y \chi(v/\delta)
                       \frac{d}{dv}[-f^{-1}(-v)]\,dv ,
            \qquad d_\delta=g_\delta(2\delta).
\]
The integrand is defined as zero beyond the cutoff. Then \(g_\delta\) is strictly increasing through \(0<y<2\delta\), constant \(d_\delta\) afterwards, and equals \(-f^{-1}(-y)\) for \(0\le y\le\delta\). We have \(d_\delta/\delta\to\int_0^2\chi<2\). Take the entire negative face to be
\[
            x=-g_\delta(b-\rho),\qquad 0\le\rho\le b .
\]
The pole is on a smooth disk. On the positive side use
\[
          \rho=b+\chi(x/\delta)f(x),\qquad 0\le x\le L-\delta ,
\]
again interpreting the correction as zero beyond its support. This radius is at least \(b\) there. Make the transition from \((x,\rho)=(L-\delta,b)\) to \((L,b-\delta)\) by the following smooth bend. Choose a smooth increasing angle \(\psi:[0,1]\to[0,\pi/2]\), flat to its endpoint values, with \(\psi(1-v)=\pi/2-\psi(v)\). Integrate the tangent \((\cos\psi,-\sin\psi)\) times the constant \(\delta/\int_0^1\cos\psi\). Both required displacements have length \(\delta\) by the symmetry, and the flatness gives smooth joins to the constant-radius part and to the closing disk \(x=L,\ 0\le\rho\le b-\delta\).

Rotate this simple meridian boundary about the \(x\) axis and let \(A_\delta\) be its bounded interior. Its negative and positive descriptions join as the **same analytic graph** \(\rho=b+f(x)\) near zero. The two disks are smooth also at the poles. Every nonempty interior section perpendicular to \(x\) is a disk with the axis inside. The solid is ball-like with a compact connected smooth embedded boundary and connected exterior. Locally the fluid is \(a>h_0(u)\). At \(x>0\) wherever the reflected negative face is present, it has radius strictly below \(b\) and the positive face has radius at least \(b\). At \(x<0\) the reversed ordering holds. The only intersection of boundaries is therefore \(x=0,\rho=b\), transverse and orthogonal. The positive radial diagonal belongs to the unbounded common exterior around the whole circle. The union of the two solids with their boundaries is a solid with disk sections and one Lipschitz edge, its boundary a topological sphere. In particular the common exterior is connected.

The room \(Q_\delta=MA_\delta\setminus\overline{A_\delta}\) lies in \(s=-x>0\). At \(0<s<d_\delta\) it has an annular section with inner radius \(b-g_\delta^{-1}(s)\) and outer radius at least \(b\). At \(s=d_\delta\) the closed planar face is excluded. For \(s>d_\delta\) the section is the disk of the positive protrusion reflected to this side. To see that the open meridian is connected, in an annular section move to a radius strictly below \(b\) but above the inner face, then increase \(s\) past \(d_\delta\) along that radius. The inner radius only decreases during this step. The room is Lipschitz, smooth away from the crossing circle, with two smooth axis poles. A fixed smaller collar of its rim is given by the desired exact two sheets for each final \(\delta\). In that collar the signs to first order are \(a>0,\ u<0\) in \(Q_\delta\).

Every compact subset of \(Q_0\) lies in \(Q_\delta\) for small \(\delta\). All \(Q_\delta\) lie in an \(O(\delta)\) neighborhood of \(\overline{Q_0}\). In particular \(|A_\delta\triangle MA_\delta|\to 2\pi b^2 L\). These limits will be used only for the room spectrum. No convergence of a physical exterior to the scattering problem of a degenerate plate is invoked.

## 3. Six independent motions on the far cap

All the following first motions can be supported near the positive cap \(x=L\), away from its pole and its outer edge, and act by reflection on the outer boundary of the chamber. On the cylinder end \(s=L\) the outward derivatives of (CY3) and its two partners form the vector
\[
      D(\rho,\theta)=
       \big(A(\rho),B(\rho)\cos\theta,B(\rho)\sin\theta\big)^t ,
 \qquad
   A=\frac{2\pi c_0}{L}J_0(j_0\rho/b),\quad
   B=-\frac{\pi c_1}{L}J_1(j_1\rho/b).                            \tag{CY5}
\]
The symbols \(A,B\) in this formula are scalar cap slopes. The first is positive on \(0<\rho<b\), the second strictly negative. Their ratio \(B/A\) is real analytic and nonconstant on every open subinterval, since it is nonzero inside and tends to zero at the pole.

For smooth normal speed \(\varphi\) with compact support on this open cap, the derivative of the whole real symmetric energy matrix at the unit cluster in a transported mass-orthonormal frame is
\[
                          -\int\varphi\,DD^t\,dS .                \tag{CY6}
\]
To verify the formula, pull back energy and mass under a deformation with velocity \(X\). Subtract the derivative of the mass since the eigenvalue equals one. The remaining volume integrand on two eigenfunctions \(v,w\) is
\[
   (\operatorname{div}X)(\nabla v\cdot\nabla w-vw)
                 -\nabla v\cdot(DX+DX^t)\nabla w .
\]
Terms differentiating the frame cancel by the original eigen-equations and differentiated normalization. The displayed integrand is the divergence of
\[
       X(\nabla v\cdot\nabla w-vw)
           -(X\cdot\nabla v)\nabla w-(X\cdot\nabla w)\nabla v .
\]
Only the smooth cap enters the flux. Both functions have pure normal gradients there and the result is \(-\varphi\,\partial_\nu v\,\partial_\nu w\). This calculation holds on the nonsmooth cylinder and later on the room since the motion is confined to a smooth patch. The transported frame is justified in §4.

Choose two smooth nonnegative radial annular bumps \(\varphi_1,\varphi_2\) concentrated about different values of \((B/A)^2\) in a fixed compact interior annulus. Their two columns in the diagonal coordinates \((00,11=22)\) are the negatives of
\[
     \left(2\pi\int\varphi_i A^2 \rho\,d\rho,\
                       \pi\int\varphi_i B^2 \rho\,d\rho\right).
\]
They are independent for sufficiently narrow fixed supports. These are the two axial parameters for calibrating the two meridian levels. They allow \(R,L\) and the circle to remain fixed, with no rescaling of the prescribed (PC11) wall. Add four speeds of angular orders one and two, taking a nonzero smooth nonnegative radial bump times each of \(\cos\theta,\sin\theta,\cos2\theta,\sin2\theta\). Their independent entries are \(01,02,11-22,12\) by Fourier orthogonality and the nonvanishing integrals against \(AB\) or \(B^2\). The full six real columns are therefore an isomorphism onto \(\operatorname{Sym}(3,\mathbb R)\).

There are also six **localized** columns on arbitrarily small disks if desired. On any open annular patch the matrices \(DD^t\) span the full space. If a symmetric matrix annihilates them, for fixed interior \(\rho\) evaluate the resulting trigonometric polynomial on an interval of angles. Its order-one and order-two terms force the two mixed entries, the off-diagonal first-mode entry and the difference of the two first-mode diagonal entries to vanish. The remaining constant gives a relation between \(A^2\) and \(B^2\), forcing both coefficients zero. Choose six distinct points with independent matrices and smooth unit-integral bumps in sufficiently small disjoint neighborhoods. Either basis of controls can leave a smaller closed polar disk free for the attachment and separated patches for any other finite construction.

Use genuine ambient diffeomorphisms depending smoothly on the six parameters \(\alpha\). In positive coordinates one can take the map
\[
 (x,y,z)\longmapsto
      (x+\chi_L(x)\textstyle\sum_i\alpha_i\varphi_i(y,z),y,z)
\]
with \(\chi_L=1\) near \(L\), supported in a fixed small slab about \(L\) entirely in \(x>3L/4\). The azimuthal functions and their cutoff factors have support in the selected annuli. On a small parameter box this map is invertible by monotonicity in \(x\). Reflect it to get the chamber deformation \(D_\alpha\) in \(s>3L/4\). It is the identity elsewhere. The moving room is exactly \(D_\alpha Q_\delta\) because the original positive-side motion is separated from the reflected solid and its reflected motion is separated from the own negative face. The signs of the cap speeds in the chamber are as in (CY6). The maps are independent of \(\delta\) for all sufficiently small \(\delta\). Apply both maps on their disjoint supports for the paired geometry. The same intersection, ordering, topology and access therefore hold after the motions.

## 4. Uniform differentiable spectral convergence and exact calibration

We include the parameter argument since simple continuity of separate test quotients would not calibrate the full matrix. In a fixed enclosing ball let \(V_\delta=H^1_0(Q_\delta)\) with zero extension. A weak \(H^1_0\) limit of such functions with \(\delta\to0\) is supported on \(\overline{Q_0}\) by the inclusions of §2, hence belongs to \(V_0\) by the Lipschitz trace characterization. Conversely tests in \(C^\infty_c(Q_0)\) belong to \(V_\delta\) for small \(\delta\), and these are dense in \(V_0\). In particular the missing thin negative disk does not leave an internal trace condition in the open limiting cylinder.

On each fixed \(V_\delta\) use the pulled energy and mass
\[
  a_\alpha(v,w)=\int J_\alpha
       ((\mathrm d D_\alpha)^{-t}\nabla v)\cdot((\mathrm d D_\alpha)^{-t}\nabla w),
       \qquad m_\alpha(v,w)=\int J_\alpha vw .
\]
Here the gradient multiplier means the inverse transpose of the Jacobian matrix of the map \(D_\alpha\), and \(J_\alpha>0\) denotes its Jacobian determinant. All integrations can use the enclosing ball after extension. These coefficients and their parameter derivatives are uniformly continuous in the parameters in \(L^\infty\), and \(a_\alpha+m_\alpha\) is uniformly coercive. For clarity denote the shifted resolvent on the fixed ambient \(L^2\) space by
\[
  \mathcal K_{\delta,\alpha} f=J_\alpha^{1/2}v,\qquad
     (a_\alpha+m_\alpha)(v,\phi)=\int J_\alpha^{1/2}f\phi
                                   \quad(\phi\in V_\delta).       \tag{CY7}
\]
It is compact self-adjoint, with positive eigenvalues \((1+\lambda)^{-1}\) exactly for the Dirichlet spectrum of \(D_\alpha Q_\delta\), counting multiplicity. Parameters at zero change the geometry by the indicated speeds. At fixed \(\delta\) the resolvent is smooth by bounded coercive inversion.

For \(\delta\to0\) the convergence of (CY7) and its first parameter derivatives to their cylinder counterparts is uniform in operator norm on a smaller closed box. Indeed take any sequence \(\alpha_i\to\alpha\) and \(L^2\) inputs \(f_i\rightharpoonup f\) with bounded norms. Coercivity bounds the solutions in \(H^1_0\) of the enclosing ball. Subsequence weak limits are in \(V_0\), and strong \(L^2\) convergence follows by compactness. The weak limit solves the limiting equation by the compact tests described above. Testing by the solution itself gives convergence of the energies, since the right sides converge in this pairing by weak-strong convergence. Uniform convergence of the coefficients and coercivity yield strong \(H^1_0\) convergence. Each differentiated equation has forcing
\[
       \int (\partial_{\alpha_j}J_\alpha^{1/2})f\phi
              -(\partial_{\alpha_j}a_\alpha+
                            \partial_{\alpha_j}m_\alpha)(v,\phi)
\]
at the corresponding parameters and inputs. The form-derivative terms converge strongly in the ambient dual by the just proved energy convergence. The first terms converge there by the compact embedding \(L^2\to H^{-1}\). The same testing argument gives strong convergence of the differentiated solutions. The output multipliers in (CY7) and their derivatives cause no difficulty. Applying the two convergence statements also to the fixed cylinder with the same weak input sequence proves the claimed operator norm assertions by contradiction on varying unit inputs and compactness of the parameter box.

Take a fixed small contour about \(1/2\) separating its triple cluster from the remaining spectrum of \(\mathcal K_{0,0}\), including zero. By the spectral gap and shrinkage of the parameter box, the same contour works for (CY7) with rank exactly three and a fixed separation from the rest. The Riesz projections and their first derivatives converge uniformly by the resolvent identity. Project the three functions of (CY3) with their angular factors and normalize by the inverse positive square root of the resulting Gram matrix in the ambient \(L^2\) space. The compression of (CY7) in this frame is positive definite. Its inverse minus \(I\) is the full three-dimensional energy matrix \(\mathcal A_\delta(\alpha)\). The transported physical frame is obtained by dividing by \(J_\alpha^{1/2}\) and undoing the pullback. The frames and energy matrices converge in the required \(C^1\) sense. In particular the latter converge with first derivatives in finite matrix norm. For fixed domains the frame derivatives needed for (CY6) can also be taken in the energy space. Insert one factor of (CY7) on the contour using the resolvent identity and the fact that the contour excludes zero.

First use just the two radial parameters \(\lambda=(\alpha_1,\alpha_2)\). The pullback and projection now commute with rotations and reflection in the meridian. Thus in the chosen basis
\[
       \mathcal A_\delta(\lambda,0)
          =\operatorname{diag}(\lambda_{0,\delta}(\lambda),
                       \lambda_{1,\delta}(\lambda),
                       \lambda_{1,\delta}(\lambda)).
\]
In fact the projected zero-order vector remains rotationally invariant and the first-order plane carries the same real two-dimensional representation. The Gram normalization preserves these subspaces and the two meridian factors of that plane coincide. At \(\delta=0,\lambda=0\) the two entries are one and their joint derivative is invertible by §3. By the uniform \(C^1\) convergence there exist \(\lambda_\delta\to0\) with both entries **exactly** one. Explicitly subtract the fixed inverse cylinder derivative times the two errors from \(\lambda\). On a sufficiently small fixed ball the derivative of this iteration has norm below \(1/2\) for all small \(\delta\) and its value at zero tends to zero. It maps that ball into itself and has a fixed point. All six derivatives at the resulting center retain full rank by (CY6) and convergence. The same reasoning for the localized basis gives full rank on separated disks. At the final wall one may replace every ambient speed by its true normal component since only that component appears in the shape derivative.

The full spectrum still has exactly one eigenvalue below this cluster, of angular order zero, and a gap above the cluster. For example apply the same contour proof to the single lower level of the limit, which retains its angular order by the rotational projection. No other levels enter from the remaining spectrum by norm convergence. This identifies the two indices claimed in (CY1), and in particular puts every \(|m|\ge2\) strictly above one. Fix a sufficiently small positive \(\delta\) after the sign checks below. We call this calibrated central body \(A\).

### Equivalent choice using a bulk radius and length

If radius and length are preferred as the two axial variables, they can be used while keeping the **same** circle and analytic wall. Here \(R,L\) are the nominal values in (CY2). Take \(\eta>0\) small and fixed, and change the positive part by
\[
        x'=x+(\widehat L-L)\chi_L(x),\qquad
        (y',z')=\left(1+\frac{\widehat R-R}{R}\,\chi_\eta(x)\right)(y,z)
\]
near the material. Use \(\chi_L\) of §3 and a smooth \(\chi_\eta\) equal to zero for \(x\le\eta\) and one on \(2\eta\le x\le L+1\), with values in \([0,1]\). Cut off the displacements smoothly at large distance and reflect for the other side. For \(\delta\ll\eta\) this changes the bulk cylindrical radius to \(\widehat R\) and the end coordinate to \(\widehat L\), without moving the rim region. The maps are diffeomorphisms for sufficiently small fixed parameter changes.

For the cylinder and a full radius change, the derivative of the two levels with respect to radius and length is
\[
       \begin{pmatrix}
        -2j_0^2/R^3 & -8\pi^2/L^3\\
        -2j_1^2/R^3 & -2\pi^2/L^3
       \end{pmatrix}.
\]
This follows by separation, and its determinant is nonzero. The end-coordinate velocity gives exactly the displayed second column since it maps the cylinder to a product of the new length. The cutoff in the radius velocity changes each first-column entry by \(O(\eta^3)\). Indeed (CY6) applies by the same divergence computation on the piecewise smooth cylinder, whose explicit eigenfunctions are smooth up to all its faces. The radial motion is tangential to the end faces. The omitted lateral flux is bounded by a constant times \(\int_0^{2\eta}\sin^2(k\pi s/L)\,ds\) for \(k=1,2\). Thus the derivative stays invertible for a fixed small \(\eta\). Apply §4 to this family, including the six cap controls as separate parameters. The resulting exact tuning with \((\widehat R,\widehat L)\to(R,L)\) retains all six control directions. The sign proof below is stated for the cap-only tuning to keep the working band literally unchanged. For the bulk tuning, pull the section band back by its constant transverse dilation and the outer pole neighborhood by its translation and dilation. The elliptic coefficients are constant there and converge to the original ones. Local smooth estimates for the difference have additional smooth forcing tending to zero from applying the coefficient difference to (CY3). This gives the identical strict section and pole signs in the pulled coordinates. The unaltered slab length \(L/4\) gives the same interior argument.

## 5. Signs in the whole inner strip and on the two pole patches

Retain the orientations in (CY3) when projecting and normalizing. In a fixed band about \(s=L/4\) the chamber and the cylinder agree for all sufficiently small \(\delta\). The two levels are exactly one after the axial calibration, and the three normalized functions converge in \(L^2\) there to the cylinder functions by §4. The equation for their differences, with zero Dirichlet condition on the fixed lateral wall, gives convergence in every fixed \(C^k\) on a smaller closed band. This follows by interior and smooth Dirichlet boundary estimates on a finite cover, followed by Sobolev embedding. At the axis these are ordinary Cartesian interior estimates. At the section \(s=L/4\) the limiting zero-order factor is positive in the open disk and has simple negative outward slope on its rim. The first-order factor is positive for \(0<\rho<b\) and has simple zeros at the two ends. Apply the convergence of the functions and their first derivatives on a fixed radial segment, taking \(\theta=0\) for the cosine mode. Using the common endpoint zeros gives, with a fixed \(c>0\),
\[
      f_0(L/4,\rho)\ge c(b-\rho),\qquad
      f_1(L/4,\rho)\ge c\rho(b-\rho)\qquad(0\le\rho\le b).
\]

On \(Q\cap\{0<s<L/4\}\) the negative part of \(f_0\) belongs to \(H^1_0\), since the cut trace is nonnegative and all other boundary traces are zero. The cut domain is Lipschitz. Testing the equation by the negative part gives equality of its squared gradient and squared \(L^2\) norms. On extending by zero into the slab \(0<s<L/4\), one-dimensional Dirichlet Poincaré in \(s\) makes the first at least \((4\pi/L)^2>1\) times the second. Thus \(f_0\ge0\) in the strip. Connectedness of the strip, the section sign and the strong minimum principle applied to \(\Delta f_0=-f_0\le0\) give strict positivity throughout the open strip, including all its interior axis points. This also gives a strictly negative outer normal derivative at the inner pole \(s=d_\delta,\rho=0\) by Hopf.

At the outer pole \(s=L,\rho=0\) the geometry is unchanged on a fixed neighborhood since the axial controls avoid the pole. The same smooth boundary convergence gives a strictly positive outer derivative of \(f_0\) there, using \(2\pi c_0/L\) in the limit. One can also check smooth convergence at the inner pole after translation by \(d_\delta\) in \(s\). A fixed small flat half-neighborhood of that pole is an exact translate from the cylinder, with \(L^2\) convergence of the translated functions by the strong ambient convergence and continuity of translation.

In angular order one the meridian ground factor can be taken positive off the axis in the entire chamber. Indeed the absolute value preserves (CY4) and minimizes the same form, and on \(\rho>0\) the strong positivity principle applied on interior patches gives positivity on the connected meridian. Simplicity there also follows from the single meridian level in §4. The orientation is the one already chosen at \(L/4\). To locate the axis behavior put \(w=f_1/\rho\) and treat \(\rho\) as radial distance in four transverse variables. Then
\[
                w_{ss}+w_{\rho\rho}+3\rho^{-1}w_\rho+w=0 .
\]
This lift extends smoothly at the interior axis and at both pole disks. Indeed the cosine eigenfunction on the line \(\theta=0,\pi\) is a smooth odd function of the signed transverse coordinate across zero, including up to the flat polar boundaries. Its quotient by that coordinate is smooth even, giving a smooth radial lift by Taylor expansion to every finite order. The displayed equation holds at the axis by continuity. The lifted function is nonnegative, positive in the interior by the strong minimum principle, and has strictly negative outward derivative at the two poles by Hopf in five dimensions.

Write \(d_{i,\mathrm{in}}\) and \(d_{i,\mathrm{out}}\) for chamber normal derivatives of \(f_i\) on the planar disks centered at the inner and outer poles, with no angular factors. These local slope symbols are independent of the cubic coefficient of §2. We have
\[
\begin{array}{ll}
 d_{0,\mathrm{in}}=-a_{\mathrm{in}}+O(\rho^2),
     &d_{0,\mathrm{out}}=a_{\mathrm{out}}+O(\rho^2),\\
 d_{1,\mathrm{in}}=-b_{\mathrm{in}}\rho+O(\rho^3),
     &d_{1,\mathrm{out}}=-b_{\mathrm{out}}\rho+O(\rho^3),
\end{array}
 \qquad a_{\mathrm{in}},a_{\mathrm{out}},b_{\mathrm{in}},b_{\mathrm{out}}>0 .
                                                                    \tag{CY8}
\]
The remainders use ordinary smooth rotational parity for \(f_0,w\). In particular the two order-zero pole signs are opposite and the two lifted order-one signs coincide. This supplies the signs required by (RM3) in **room-rank**. The passage from interior positivity to a nonzero corner coefficient is a separate corner comparison. None of the pole or strip arguments supposes a smooth chamber eigenfunction up to the edge.

## 6. Use with finite plates, connections and simultaneous chamber controls

The signs and separated factors just proved concern the exactly tuned **rotational center**. We record why it may be used in the receiver steps of **illumination**, **receiver**, **cost16-plate** and **ring-density**.

* Fix the small positive \(\delta\) first. The two smooth pole disks contain open annuli for the controls of §3 or the additional rows of **room-rank**. Choose their supports separated from the poles themselves. An arbitrary chamber speed there is realized by a physical wall speed on the corresponding side, with a sign reversal for the inner disk, since the chamber outward normal there points into \(A\). The material and mirror motions are paired by reflection. On such compact supports the opposite wall has strictly positive separation and the speed is unrestricted in a small parameter neighborhood. Use a fixed ambient extension in each side and its reflected extension on the other side. The paired map preserves the ordering and acts on the whole room. For polar supports on both sides choose thin, disjoint ambient neighborhoods, possible since \(d_\delta>0\). The size of the parameter neighborhood may depend on the final receiver.
* At the rim there is a full uniform strip on which the physical trace chart agrees with the analytic graph of §2. Working tubes and supports of any small local deformations can be chosen inside it after fixing \(\delta\). The chart is disjoint from both pole regions. Formula (MP13) of **cost16-plate** applies verbatim to this \(h_0\), with \(M\) exchanging \(a,u\). In particular the forward paired motion of the two sheets can be used directly in the room forms. The ray \(x=0,\rho>b\) at every angle lies in the unbounded common exterior. On the central receiver the exterior off thin closed working neighborhoods stays connected as required for approximation in **ring-density**. Indeed one may push paths in each thin boundary band outward past its thickness within a slightly wider tubular band. A continuous increasing change in the normal distance, equal to the identity away from that larger band and raising distances above the removed thickness over its footprint, does this simultaneously over the circle. Points already outside the removed smaller band can be joined to their pushed positions along the normal, taking the removed bands to be closed subgraphs of thickness over their footprints. Use the same operation on the separated control patches. Small disjoint interior observation balls at positive distance from these patches can be bypassed by detours in disjoint collars. This argument works separately in each small perturbed central exterior. Thus the use of any fixed finite number of such control patches requires no global radial graph.
* The positive cap has a smaller unused polar disk on which the wall is \(x=L\), with the entire forward half-ray from the pole clear. Place the finite plate array in the open positive \(x\) cap of **illumination**. At sufficiently large distance the plates, whose sizes are of order the square root of that distance, all lie beyond \(x>2L\), disjoint from the bounded central receiver and its mirror. One may choose the distance after fixing all central neighborhoods. The trunk exits through the unused positive disk. Route the tree entirely in \(x>3L/4\), outside the receiver except for its attachment, with the branching and detours far beyond the central region. The complement of finitely many disjoint plate disks there is path connected by detours around their rims. Smooth arcs can be made disjoint by perturbing them in dimension three and entering the faces at regular disks away from designated centers. Use disjoint rounded hubs for the branches. All protected sets on the central receiver and the selected exposed reflected observations remain clear. At fixed large distance thicken the disks to smooth slabs containing them and the arcs to tubes, rounding each join in a shrinking neighborhood. The appendages lie inside neighborhoods of the fixed plates and tree shrinking to zero width, with no undesired contacts. The construction can retain the whole central solid. In particular each tube joins previously distinct ball-like pieces along boundary disks, which keeps a ball-like material with a smooth single boundary. Add the tree and its reflection to the original union. The two additions are disjoint and attached only at the prescribed disks, so the union retains an embedded sphere boundary, locally Lipschitz also at the old edge. Its exterior is connected. The chamber acquires the reflected connected appendages at its outer face, and the only crossing is still the original circle.

Here is the precise stability of the spectrum in that operation. At fixed finite plate positions let the positive width tend to zero. Use a fixed ball containing this whole configuration. Every weak limit of the zero-extended chamber form domains is supported on the closure of the central chamber together with the reflected plates and tree. The added sets have volume zero. Thus the limit belongs to the original \(H^1_0(Q)\) by its Lipschitz boundary, and interior compact tests from \(Q\) remain admissible. Small control maps on the central patches can be fixed independently of width. Small plate translations likewise use fixed smooth ambient maps equal to translation near each plate and extended over the approaching arcs by cutoff, with their reflections on the other side. They can be supported away from the center. Under these pullbacks exactly the proof of (CY7) gives norm convergence with first derivatives on fixed small finite parameter boxes, with a limiting three-level matrix independent of the plate displacements. In particular the whole six-row control remains invertible. With just these rows imposed one can restore the **entire** unit triple at positive width by small cap parameters, using the fixed-inverse contraction of §4. If further equations are imposed simultaneously it is their joint derivative that must be inverted. The six-row result supplies the required spectral block. It asserts no independence for unrelated rows.

The chamber limit here removes the plates because the limiting chamber has no open volume around them. The scattering calculation in the exterior uses the separate screen limit of **receiver** and **cost16-plate**, retaining Dirichlet traces on the plates. None of the chamber estimates replaces that exterior calculation. All finite placements, thicknesses and calibration radii may depend on the chosen finite tests.

For motions supported away from the strip, one more stability property is useful. If the chamber is unchanged on \(0<s<L/4+\epsilon_0\) for some fixed \(\epsilon_0>0\), and the whole unit triple is restored, the three transported basis functions \(\widetilde\Phi_i\) converge to the central \(\Phi_i\) in \(C^1\) on the cut as the motions and added widths tend to zero. This follows from the ambient convergence and the same local estimates as in §5. Since their differences vanish on the rim of that disk,
\[
             |\widetilde\Phi_i-\Phi_i|\le o(1)\,f_0
                      \qquad\text{on }s=L/4 .
\]
Apply the slab argument to \(o(1) f_0\pm(\widetilde\Phi_i-\Phi_i)\) with the same small upper bound as coefficient. The inequality holds throughout \(0<s<L/4\). In particular the first column stays positive there for these changes. Motions that also alter the seam strip require the separate corner estimates. In a nonrotational final geometry the continued frame need not have separated angular factors. These results establish the central geometry and spectrum for the physical construction, without an assertion that the true exterior fields restrict to chamber eigenfunctions.
