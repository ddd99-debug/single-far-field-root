# Which quadratic angular phase changes can come from moving one sound-soft wall?

## Statement

Let \(D\) be any original smooth three-dimensional sound-soft obstacle with connected material, compact connected smooth embedded one-sided complete wall \(\Gamma\), and connected own exterior. Fix \(k>0,d\in S^2\), \(U=e^{ikd\cdot x}+s\), with \(s=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Let \(F'[h]\) be the shape derivative of this one complex column at a smooth real outward normal velocity \(h\) on \(\Gamma\), keeping the prescribed plane fixed. Let \(Q\) be the restriction of a real polynomial of degree at most two to \(S^2\), with \(Q(d)=0\). Then
\[
 F'[h](\theta)=iQ(\theta)F(\theta)\quad\text{on }S^2
 \quad\Longleftrightarrow\quad
 Q(\theta)=k(d-\theta)\cdot a,\quad h(x)=a\cdot\nu(x)
 \quad\text{for some }a\in\mathbb R^3.                                      \tag{1}
\]
Equality on any nonempty open observation patch suffices. If \(\Re F(d)\ne0\), the conclusion holds without assuming \(Q(d)=0\). In this last assertion the forward condition follows from the optical theorem. The result applies separately to every candidate realizing the original column. It does not assume that its shape derivatives were measured.

There is a pointwise boundary mechanism at the original experiment. For any real symmetric \(3\times3\) matrix \(M\), write \(D_M=M:\nabla_x^2\), \(q=\partial_\nu U\), \(P=I-\nu\otimes\nu\), \(w=|q|^2\). For (2), (3), and all the support and sign claims, let \(\Gamma\) be a **compact, connected, boundaryless, smoothly embedded surface bounding a nonempty bounded open solid**, oriented by the normal out of that solid. This includes the original wall. The field may be any nontrivial Helmholtz solution smooth up to the surface from one side, with zero trace there and without an open patch of zero Cauchy data. Under these hypotheses,
\[
             C_M:=\Re(\bar q D_M U)=\operatorname{div}_\Gamma(w P M\nu).       \tag{2}
\]
For each nonscalar \(M\), \(C_M\) takes both strict signs. More precisely, if its largest eigenvalue is simple with unit eigenvector \(e\), then in every arbitrarily thin wall strip about either supporting plane orthogonal to \(e\), \(C_M\) has a strictly negative value. If the smallest eigenvalue is simple the corresponding sign is strictly positive. The compactness, connectedness and bounded-solid hypotheses on the wall apply also to this extension to other solutions. Equivalently, zero belongs to the interior, within the five-dimensional trace-free real symmetric matrices, of the convex hull of
\[
                       \{\Re(\bar q\,\nabla^2 U)(x):x\in\Gamma\}.              \tag{3}
\]
For a fixed \(D\), tests (3) are uniform over all \(d\) and a compact positive \(k\)-band: one fixed positive-radius ball about zero is contained in every such convex hull, also when the hull is formed using just one sufficiently fine finite set of wall points independent of the experiment.

An implication for *distinct* same-column geometries also uses only the prescribed experiment. If \(A,B\) match and \(h_B(e)>h_A(e)\), where \(h_D(e)=\max_{\bar D} e\cdot x\), take \(M\) with a simple largest eigenvalue in direction \(e\). In arbitrarily thin strips below \(h_B(e)\), on actual exposed open pieces of \(\partial B\) in the true fluid of \(A\), there are points where
\[
 U_A=0,\qquad
 \Re\!\left(\overline{\partial_e U_A}\,[D_M+k^2(d\cdot Md)]U_A\right)<0.      \tag{4}
\]
The second field in (4) is purely outgoing with full far coefficient \(k^2(d\cdot Md-\theta\cdot M\theta)F(\theta)\), available from the same complex datum. The condition holds for every \(e\) for a strict enclosing rival. It leaves open whether a field of one physical obstacle can have a second complete zero wall meeting all these sign conditions.

## Proof

The Dirichlet field has \(\nabla U=q\nu\) at the surface. Use the convention \(S=\nabla_\Gamma\nu\), \(H=\operatorname{tr}S\); the principal curvatures of an outward-oriented sphere are positive. For a constant vector \(b=T+a\nu\), put \(T=Pb,\ a=b\cdot\nu\). Tangency of the Dirichlet trace, its first two tangential derivatives and the equation on the wall give
\[
 \nabla^2U(T,T)=q\,\langle S T,T\rangle,\qquad
 \nabla^2U(T,\nu)=Tq,\qquad \nabla^2U(\nu,\nu)=-Hq .
\]
The last identity uses \(U=0\) and the traced tangential Hessian. These formulas need only the fluid-side derivatives. Consequently
\[
 \Re(\bar q\,\partial_b^2 U)=a\,Tw+
            w\big(\langle S T,T\rangle-Ha^2\big)
          =\operatorname{div}_\Gamma(w a T).
\]
Indeed \(Ta=\langle S T,T\rangle\), and \(\operatorname{div}_\Gamma T=-Ha\). This proves (2) for \(M=bb^\mathsf T\); real linearity and the spectral theorem give (2) as stated. In particular \(\int_\Gamma C_M=0\).

Let \(\lambda\) be a simple largest eigenvalue of \(M\) and let \(e\) be its unit eigenvector. At every maximum of \(z=x\cdot e\) on the closed solid the material outward normal is \(e\). Compactness gives a thin strip at the maximum where \(\nu\cdot e>1/2\). In any still narrower strip take \(\chi(z)\) nonnegative, zero below the strip, increasing with \(\chi'>0\) above its lower level. Formula (2) gives
\[
 \int_\Gamma\chi\, C_M\,dS
 =-\int_\Gamma w\,\chi'(z)\big(\lambda-\nu\cdot M\nu\big)(\nu\cdot e)\,dS
 \ <\ 0.                                                                  \tag{5}
\]
For strictness, equality would give \(\nu=e\) on the entire open cap, since \(q\ne0\) is dense there and the top eigenvalue is simple. The density follows by uniqueness of the elliptic Cauchy problem from an open disk (extension by zero across the disk and interior unique continuation suffice). In that cap \(z\) would be locally constant. The set of points at its maximum would then be both open and closed in the connected wall. A compact embedded complete wall enclosing nonempty open material cannot lie in a plane. This proves (5). Replacing \(e\) by \(-e\) gives the other supporting cap. Applying the same argument to \(-M\) proves the bottom-eigenvalue assertion. Every nonscalar real symmetric matrix in dimension three has at least one simple extreme eigenvalue. The zero surface integral provides the opposite strict sign.

The surface tensor in (3) is trace-free since \(\Delta U=-k^2 U=0\) at the wall. The sign property for every nonzero trace-free \(M\) is exactly the separating-hyperplane criterion for zero to belong to the relative interior in this five-dimensional ambient space, with full dimension. Its support function for unit Frobenius \(M\) is the maximum of \(C_M\) on the wall. This is a strictly positive continuous function of \(M,k,d\). Compactness gives a positive lower bound on the stated band. Surface smoothness and continuous dependence of the fixed-obstacle solution in all required boundary derivatives make \(C_M\) uniformly continuous in \(x\) and parameters. A sufficiently fine finite net keeps at least half this bound for every unit \(M,k,d\), proving the finite version.

For (1) write uniquely
\[
 Q(\theta)=k(d-\theta)\cdot a+
              k^2\big(d\cdot M d-\theta\cdot M\theta\big),\qquad
 M=M^\mathsf T,\quad\operatorname{tr}M=0 .
\]
This follows by separating the odd part and the trace-free quadratic part; the constant is fixed by \(Q(d)=0\). Actual translation by \(t a\) multiplies the column by \(e^{ikt(d-\theta)\cdot a}\). The derivative from \(h-a\cdot\nu\) is outgoing with boundary trace \(-(h-a\cdot\nu)q\). One obtains this Dirichlet shape-derivative equation by differentiating the zero trace in normal charts; a smooth collar diffeomorphism reducing to the identity outside a compact set differentiates the fixed-domain exterior problem, whose outgoing Dirichlet solution is unique. The field \(W_M=(D_M+k^2(d\cdot Md))U\) is outgoing because this operator annihilates \(p_d\) exactly. Its far coefficient is \(k^2(d\cdot Md-\theta\cdot M\theta)F\), by differentiating the outgoing expansion or a compact layer representation. Under the proposed equality, angular analyticity and Rellich imply the derivative from \(h-a\cdot\nu\) equals \(iW_M\) in the whole exterior. The imaginary part after multiplying their wall traces by \(\bar q\) gives \(C_M=0\) there, hence \(M=0\). Density of \(q\ne0\) implies \(h=a\cdot\nu\). Conversely actual translation gives (1). With no initial forward normalization, the first variation of the squared \(L^2\)-norm of \(F\) under \(iQF\) is zero. The optical theorem for the fixed plane gives \(\Im F(d)=k\|F\|_2^2/(16\pi^2)\) in the stated convention, so \(Q(d)\Re F(d)=0\).

Finally, take the indicated support gap between two matching solids. Choose the top strip of \(B\) with \(x\cdot e>h_A(e)\) and \(\nu_B\cdot e>1/2\) everywhere in it. From any boundary point of that strip the positive \(e\)-ray immediately enters \(G_B\) and stays there: a first later meeting would be an entry or tangent whereas all wall intersections in this strip are transverse exits in the direction \(e\). The ray already lies in \(G_A\). The outer fluid side of a small disk is thus in the unbounded common exterior, regardless of hidden fluid elsewhere. On this disk both physical fields agree up to the \(B\)-wall, using the analytic \(A\)-field on both sides. At a negative point from (5) multiply by \(\nu_B\cdot e>0\) to obtain (4), with strictness persisting on a smaller disk. For \(\bar A\subset B\) there is a positive clearance, hence \(h_B(e)>h_A(e)\) for each direction. This proves the original-pair assertion.

## Historical scope

The previous angular-divisor theorem classifies finite changes of full columns with unchanged complex angular divisors; it does not control first shape derivatives of physically changing divisors. The two-phase conormal tensor uses the integrated *imaginary* tangential current to recover angular momentum, whereas (2) is a boundary divergence in the *real* part and enforces both signs for every nonscalar \(M\). The prior anisotropic common-stretch theorem varies both bodies and the differential operator induced by an affine strain. All claims here refer to the specified single physical plane.

