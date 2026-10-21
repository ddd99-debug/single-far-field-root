# Theorem A158: six-axis far-field separation for the original quartic body

Let
\[
K=\{x\in\mathbb R^3:\sum_{j=1}^3(x_j^4+x_j^2)<1\},\qquad D_\rho=\rho K.
\]
For a bounded obstacle B equal to K or D_rho, let U_B be the unique
exterior sound-soft total field satisfying
\[
(\Delta+k^2)U_B=0\quad\hbox{in }\mathbb R^3\setminus\overline B,
\qquad U_B|_{\partial B}=0,
\qquad U_B(x)=e^{ikd\cdot x}+u_B^s(x),
\]
where u_B^s satisfies the Sommerfeld outgoing radiation condition. Define
the complete complex far field by the normalization
\[
u_B^s(r\theta)=r^{-1}e^{ikr}F_B(\theta;k,d)+O(r^{-2}),
\qquad\theta\in\mathbb S^2.
\]
Under the explicit arithmetic premises below, the supplied certificates
and analytic proof establish
\[
\boxed{\forall d\in\{\pm e_1,\pm e_2,\pm e_3\},\quad
\forall\,0<\rho<1,\quad\forall\,0<k\le20:\qquad
F_{D_\rho}(\cdot;k,d)\ne F_K(\cdot;k,d).}
\]
The inequality compares the complete complex functions on the entire
observation sphere, for coefficient-one incident plane waves. The endpoint
k=20 is included. No shell resonance, eigenvalue multiplicity or direction
among these six signed axes is removed.

There is also the following pointwise physical consequence. Put
Sigma=boundary K, Omega=K\closure(D_rho), f=U_(D_rho)|Sigma,
g=partial_nu U_K|Sigma, where nu points from K into its exterior, and
DeltaF=F_(D_rho)-F_K. If E is the complete Dirichlet eigenspace
ker(-Delta_Omega^D-k^2) and N(E)={partial_nu e|Sigma:e in E}, then
\[
\operatorname{Im}\int_\Sigma\overline f\,g
=-k\|\Delta F\|_{L^2(\mathbb S^2)}^2<0,
\qquad
\operatorname{dist}_{L^2(\Sigma)}(g,N(E))
\ge\frac{k\|\Delta F\|_{L^2(\mathbb S^2)}^2}{\|f\|_{L^2(\Sigma)}}>0.
\]
These inequalities are asserted for each original parameter and each of
the six experiments; they do not assert a common positive lower bound over
the whole open all-scale domain.

## Arithmetic premises and evidence boundary

The numerical part assumes binary64 round-to-nearest basic arithmetic,
correctly rounded square root, gradual underflow, no overflow, and classical
real dot products permitting arbitrary association or FMA. Integer and
Fraction computations are exact. The explicit polynomial trigonometry,
constant conversion, every changed operation, continuous tails and physical
error are bounded in the supplied proof and certificate objects. No library
sin/cos accuracy premise is used. The carried C157 box retains its stated
arithmetic premises.

The theorem is the mathematical implication from those premises and the
frozen exact certificate data. Sampled least-squares fitting is only how
candidate dyadic coefficients were found; no fitted inverse, condition
number or sampled residual is an additional proof premise. The packet
does not prove conformance of the installed compiler, numerical library or
hardware to the arithmetic premises, and contains no Lean proof. It is a
complete author candidate awaiting root-managed independent review.
