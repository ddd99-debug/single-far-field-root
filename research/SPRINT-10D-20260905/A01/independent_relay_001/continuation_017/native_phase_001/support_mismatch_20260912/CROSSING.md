# Exact crossing counterattack and conditional angle restriction

Status: CHECKPOINT. Scope: auxiliary local Helmholtz geometry. This is not an admissible physical counterpair and does not prove original injectivity.

## Explicit analytic crossing

For the original fixed k>0 set a=b=c=k/sqrt(3), and define

    V(x,y,z)=sin(ax) sin(by) exp(icz).

Direct differentiation gives

    (Delta+k^2)V=(-a^2-b^2-c^2+k^2)V=0.

Both Re(V) and Im(V) solve the same real Helmholtz equation. If A Re(V)+B Im(V)=0 on any nonempty open set, real analyticity extends that identity globally. At an x,y where sin(ax)sin(by) is nonzero, varying z yields A cos(cz)+B sin(cz)=0 for all z, forcing A=B=0.

The complete analytic planes x=0 and y=0 are common zero surfaces crossing at a right angle. The conserved current is

    Im(conjugate(V) grad(V))=c sin^2(ax) sin^2(by) (0,0,1).

It is tangent to both zero planes and nonzero away from their periodic copies. Thus no contradiction follows from crossing plus two real fields plus zero normal current.

V is not an original physical field: it is a finite superposition of four plane waves with different directions and coefficients, and V-exp(ik x dot d) does not decay like 1/|x| at infinity for the prescribed single incident wave. No bounded smooth whole obstacle or physical counterpair is asserted.

## A precise conditional angle lemma

Let W be a nonzero analytic Helmholtz solution in a full neighborhood of a point q in R^3. Suppose W vanishes on two C^1 hypersurface germs through q, whose tangent planes are distinct and transverse. If alpha in (0,pi) is their dihedral angle, then alpha/pi is rational. In lowest terms its denominator is at most the vanishing order of W at q.

### Complete proof

Translate q to zero. Let P_m be the first nonzero homogeneous Taylor term of W, of degree m. Because (Delta+k^2)W=0, the lowest-order equation is Delta P_m=0. Along a tangent vector w of either hypersurface there are points tw+o(t) of that hypersurface; W(tw+o(t))=0 implies P_m(w)=0. Thus P_m vanishes on both tangent planes.

A harmonic polynomial vanishing on a plane is odd across that plane. Indeed take the plane to be x_1=0 and write P=sum_j x_1^j q_j(x_2,x_3). Harmonicity gives

    (j+2)(j+1)q_{j+2}+Delta_tangent q_j=0.

Since q_0=0, all even coefficients vanish. Apply this fact to each tangent plane.

The composition of the two plane reflections is rotation through 2alpha about their intersection line. Since P_m is odd under each reflection, it is invariant under that rotation. If alpha/pi is irrational, the generated rotations are dense among all rotations about that line. Continuity makes P_m invariant under all of them. It is therefore even under either reflection, contradicting its oddness unless P_m=0. Hence alpha/pi is rational.

More precisely restrict P_m to circles about the intersection axis. Its angular Fourier series has frequencies of absolute value at most m. Oddness under a reflection removes the zero frequency, and nonzero P_m supplies some nonzero frequency ell with 1<=|ell|<=m. Rotation invariance requires exp(2i ell alpha)=1. Hence alpha/pi=p/q in lowest terms with q dividing |ell| and q<=m.

### Scope and applicability boundary

The lemma covers curved smooth zero germs when the underlying Helmholtz field is analytic in a full neighborhood. It also works verbatim if a nonzero common homogeneous harmonic boundary jet has independently been established.

For an arbitrary physical crossing point, each U_j is defined in its own exterior. Equality in the unbounded overlap supplies local matching only in sectors actually connected to E. It does not automatically supply a single full-neighborhood analytic solution across the obstacle intersection. A boundary unique-continuation/finite-order argument would need to be supplied before using the angle lemma at every physical crossing. No such universal transfer is asserted here.

Even after a justified transfer, rational-angle crossings remain. The right-angle V above is an exact example. Thus rational-angle restrictions alone leave a genuine family of crossings and cannot establish full original injectivity.

## Literature grounding, read and scope checked

The native theorem search was called for the crossing claim; raw response is in search_crossing.json. It returned Mayukh Mukherjee and Soumyajit Saha, “On the effects of small perturbation on low energy Laplace eigenfunctions,” arXiv:2108.13874v3, paper_id=arXiv:2108.13874. Its Theorem 1.12 states: on a compact manifold M of dimension n>=3, if a Laplace eigenfunction has vanishing order n_0 at p and two nodal hypersurfaces through p have unit normals eta_1,eta_2, then arccos(<eta_1,eta_2>) belongs to {p pi/q: 1<=q<=n_0, 0<=p<=q}. Theorem 1.12 and its Section 3.3.2 proof were read from the downloaded/extracted local paper. The proof compares coefficients of the leading harmonic term and uses determinants 2i sin(m alpha).

The paper's terminology is: a nodal hypersurface is a hypersurface contained in a real eigenfunction's zero set; vanishing order is the degree of the first nonzero local expansion. Its compact-manifold eigenfunction assumptions are not our physical exterior hypotheses. We do not apply that theorem as a black box to physical boundary intersections. The Euclidean local statement above is proved independently using reflections of the leading harmonic polynomial. The paper also quotes a two-planar-hyperplane irrational-angle theorem as Theorem 3.10, attributed to Fernandez-Bertolin, Grochenig, and Jaming, Theorem 2.1; that quoted theorem is not imported as a separate dependency.

## First unsupported implication for original completion

The same open arrow as RESULT.md remains: a bounded mismatch component carrying the restriction of the genuine coefficient-one plane-plus-outgoing physical field implies a contradiction. Local crossing algebra does not close it.

