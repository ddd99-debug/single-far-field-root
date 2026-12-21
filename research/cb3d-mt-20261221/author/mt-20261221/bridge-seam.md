# Second physical quadrature on the entire seam under the sharp real budget

## 1. Scope and local degrees of freedom

We give a simultaneous construction. Fix **any** integer $k\ge1$ here denoting an order, keeping the model frequency one. Use (PC11) and the complete sharp-budget conclusions of the real construction, with any fixed finite prefix. Replace its three scalar imaginary tests by the following entire-circle conditions on the same body:
$$
  W=\Im U-\epsilon\Re U,\qquad
  D^\ell W|_\Gamma=0\quad(0\le\ell\le k+1),\qquad
             q_W(u,\theta)=c(\theta)u^{k+1}+O(u^{k+2}),
                   \qquad \inf c>0.                              \tag{BR1}
$$
Here $D^\ell$ denotes all spatial derivatives of that order, $\epsilon>0$ is fixed and small, and the normal is into the fluid. In particular both actual phases have all mirror jets through degree $k+1$ on the **whole** circle, with real mirror jets through every order. The coefficient of the imaginary pressure at degree one is $\epsilon$ in the transverse arclength coordinate. The constant $\epsilon$ and the actual compact-family parameters can depend on the fixed integer and the prefix. We do not obtain uniform compactness as this integer grows. We retain the independent mismatch. In fact (PC12) rules out full symmetric jets of $W$, as its quadratic coefficient is zero and it is not flat.

All passages below keep a **single** scalar real projected field $F=\Re U$ and the auxiliary domains of (RG17)–(RG22). On the enclosing sphere use the real linear coordinates $(F,W)$ of $(1+i\epsilon)F+iW$. These differ from the original pair by a fixed invertible transformation and at $\epsilon=0$ are exactly the original pair. At a solved geometry there is exactly the same physical incident $e^{iz}$. We first work with $\epsilon=0$, and use openness for the prescribed small final change. The auxiliary center for the $W$ field on the fixed actual collar $a=h_0(u)$ is the local real analytic Dirichlet solution $W_0$ of Helmholtz with fluidward normal derivative $u^{k+1}$ there. It exists by analytic Cauchy theory, is axisymmetric, and vanishes to transverse order $k+2$. The last assertion follows by the noncharacteristic equation with its boundary data. The $F$ center remains $T/\sqrt\rho$. There is no amplitude approximation to an incident field in (BR1).

Let $q$ be an integer at least $4k+40$ and use (RG3) through a fixed degree $M>10(q+k+10)$ in place of four. The finite increase in moment rows is justified in the previous chapter. We now add to the conjugated real field **free even solutions**, at every sufficiently high angular frequency. Write $Q_n=|n|/b$, $N_n=1+|n|$. The $k+1$ profiles per frequency will be proved in the symbol chapter. We list the properties needed first. They are exact solutions $J_{n,i}$ of (RG1), even in $x$, with all transverse jets through $M$ zero. Take $J_{-n,i}=J_{n,i}$ real. For $a\ge0$ in a small fixed box they satisfy
$$
    |\partial^j J_{n,i}|\le C_j N_n^{j-1}
                       \exp\{Q_n(.80|u|-.6 a)\}.                \tag{BR2}
$$
They have the same estimate near $a=O(u^2)$ with exponent $.81Q_n |u|$ on shrinking the box. The functions are analytic, with cost $e^{C Q_n r}$ for continuation to a complex neighborhood of radius $r$ within a sufficiently small transverse box. For this last local estimate one may also use the first-order system for the radial factor with the derivative divided by $Q_n$, and the two explicit exponentials in $x$. Derivatives of any prescribed fixed order have the indicated polynomial cost.

Take $\tau>0$ sufficiently small. It is a Fourier weight, unrelated to the sampling map. Set
$$
 D_0=1.145\, b\tau,\qquad D_1=1.17\, b\tau,\qquad
 D_2=1.19\, b\tau.
$$
The analytic collar, clearance from all prescribed observations and full auxiliary retreat $\chi=1$ are chosen before $\tau$. Choose $\chi_0$ in (RG17) equal to one through $|u|\le D_1$ with support in $|u|<D_2$. For
$$
 \|c\|_{\mathcal C}=\sum_{|n|\ge n_0,\,i}
      e^{\tau |n|}N_n^q |c_{n,i}|<\infty,\qquad
 c_{-n,i}=\overline{c_{n,i}},\qquad
 J=\sum_{n,i} c_{n,i}J_{n,i}e^{in\theta},                        \tag{BR3}
$$
insert $\chi_0 J$ into the numerator of (RG17) in addition to $\chi_0\mathcal P X$. The name $c$ in the norm denotes control coefficients, not the output function in (BR1). On the support of this datum all unweighted fixed smooth norms are bounded, with exponentially small high-frequency tails since $.81\cdot1.19<1$. There is a common complex neighborhood of the seam with analytic control for $J$. No source is added on either open fluid.

## 2. A real input with an angular margin

Use as input $B$ an $H^1$ homogeneous solution of (RG1) in the conjugated sense in the box
$$
       |u|<D_0,\qquad h_-(u)<a<D_0,\qquad \theta\in\mathbb S^1,
$$
with zero lower trace. Use the real closed subspace with this norm. The **output** is
$$
            B'=\sqrt\rho F-T-\mathcal P X-J.                    \tag{BR4}
$$
It solves the corresponding equation with zero lower trace on the larger box with $D_1$ in place of $D_0$. This includes responses to the $W$ form sources below, since those enter the $F$ equation only through the coupled outer boundary condition. The map into the input space from a bounded local solution on the larger box is compact by boundary regularity. Crucially the input itself has **better** exponential angular decay on a small full tube than (BR3). For some $R_1>0$ independent of the mode,
$$
      \|(B)_n\|_{L^2(d<R_1)}\le C e^{-1.055\tau |n|}
                              \|B\|_{H^1(\text{box})}.           \tag{BR5}
$$
Here $d^2=a^2+u^2$ and extension at the bottom is understood.

Indeed for large $|n|$ the zeroth-order coefficient of $-L_n$ is at least $.99^2 Q_n^2$. On the sides and top of the box reduced to $1.13 b\tau$, fixed interior and lower-boundary Sobolev estimates for the Fourier equation bound values by a polynomial in $N_n$ times the original norm. This uses no regularity at the edges of the original box. Compare both real coordinates and both signs with that bound times
$$
      \sum_{\pm}\exp[-.98 Q_n(1.13 b\tau\pm u)]
           +\exp[-.98 Q_n(1.13 b\tau-a)] .
$$
This positive supersolution suffices on all faces. On a sufficiently small inner half-tube it gives a bound with exponent strictly larger than $1.055\tau$, allowing fixed polynomial losses. Apply the fixed analytic lower-boundary extension estimate of (RG18) to the single three-dimensional harmonic mode (including its angular factor and undoing the conjugation for Helmholtz). The extension is equivariant by uniqueness. This proves (BR5), including the bounded modes after increasing $C$.

Apply the sharp real response of (RG8) or the common-choice version of (EB9) to this extension, with the radii now chosen inside $R_1$. Denote the resulting local function $\mathcal P X$ by $J^0 B$, and use it in (BR4) and in the boundary datum. In particular (BR5) and the modewise bounds there show that in the observed smaller half-tube, every fixed derivative has Fourier coefficient bounded by
$$
       C_j e^{-1.04 \tau|n|}\|B\|.                              \tag{BR6}
$$
The assertion follows also for the limit operators in the compact-cover argument, by taking limits mode by mode on homogeneous inputs. We need the following version for analytic composition in the transverse variable. At real $u\ne0$ with $|u|$ small, $|a-h_0(u)|<c_0 u^2$ is allowed for a sufficiently small fixed $c_0$, even for **complex** $a$. In a complex ball of radius $c_0 u^2$ about the center $(u,h_0(u))$, the estimates (BR6) for $J^0B$ hold for any fixed number of spatial derivatives with exponent $1.03\tau$. Here and below shrink these balls by fixed factors if taking more derivatives. To verify it, the real point has distance at least $c(u^2+d(Y)^2)$ from every source point $Y$ in (RG2). This follows from the quadratic separation in **ring-wall** and the triangle inequality when $d(Y)$ is much smaller than $|u|$. The complex free kernel on the ball is bounded through each fixed derivative by a fixed power of $1/d(Y)$, with the analytic correction estimated as there. Integrate using the uniform baseline weight bound on the sources, applying this argument to one Fourier input at a time. For $B$ itself use the extension on the tiny full tube and the analytic interior estimates, or the analytic boundary estimates on compact subcharts. Outside that tube but away from zero the fixed real homogeneous bounds on $J^0B$ suffice for the outer unweighted root. With a variable budget the uniform fixed-order source bounds used here follow by absorbing the fixed power in the weight as in the proof of (EB8).

There is one further issue: the inner full tube and the radius used in the moment argument can be **much smaller** than $b\tau$. We retain angular control up to $|u|\le1.12 b\tau$ on the lower wall. On this larger interval near $a=h_0+O(u^2)$ the same complex composition bounds for the source follow by the same argument, since the source radius is chosen tiny. For $B$ on this interval, use the preceding supersolution **without** replacing $u$ by its maximum. On shrinking $\tau$ if necessary, the exponent
$$
    .98(1.13\,\tau-|u|/b)
$$
is strictly larger, with fixed margin proportional to $\tau$, than
$$
       s(u,0)=(\tau-.92|u|/b)_+,\qquad |u|\le1.12 b\tau .
$$
The top term has the same margin for $a=O(u^2)$. On the range near the end where the weight is zero, use a reduced positive margin. Compactness of the closed interval in the original box, the real homogeneous estimates on a fixed small neighborhood of each such point and analytic regularity give the same margin, slightly reduced, on small complex neighborhoods. The lower analytic boundary may be used in taking these neighborhoods. In particular the allowed complex radii $c_0u^2$ can be decreased once and for all. This reasoning uses analytic estimates for the three-dimensional equation on the angular circle (or on local angular patches), with the exponentially small real bound already available. Equivariance returns the claimed single Fourier estimate. All these assertions concern observations on the side where the free real correction has been defined. No extension through its sources is used.
