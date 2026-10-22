# High-order auxiliary zero graphs matching both plane-wave translation moments

Author candidate. No previous verification outcome is a premise. The original fixed coefficient-one plane-wave inverse problem remains unresolved by this result.

Fix k>0 and d in the real unit sphere. Let Q be a positively oriented orthogonal matrix with Qe_3=-d. Write X=kQ^T x, r=|X|, t=X_3/r, Psi(X/r)=(X_1+iX_2)/r, and

    y_1(r)=-cos(r)/r^2-sin(r)/r,
    j_1(r)=sin(r)/r^2-cos(r)/r,
    j_2(r)=(3/r^3-1/r)sin(r)-3cos(r)/r^2,
    h_1(r)=j_1(r)+i y_1(r).

There are infinitely many consecutive positive zeros z_0<z_1<... of j_2, starting with any selected zero z_0>2. On every interval (z_j,z_(j+1)), the quotient h=y_1/j_2 is a real-analytic increasing bijection onto R. In particular

    y_1'j_2-y_1j_2'
      =2/r^3+sin(2r)/r^4+3cos(2r)/r^5
                       -3sin(2r)/(2r^6)
      >=9/(16r^3)>0                (r>=2).

For every fixed real amplitude E, the functions

    R_(j,E)(t)=h_j^(-1)(-E t)

are real analytic on R. Their positive radial graphs are whole analytic spheres, including the poles; the corresponding domains are bounded one-sided open topological balls with connected exteriors. Consecutive domains have strict closure inclusion. If E is nonzero, every radius is nonconstant.

Set E=5 and define these domains in physical coordinates by

    D_j={0} union
      {x not zero: |kQ^T x|<R_(j,5)((Q^T x)_3/|x|)}.

Then the same field

    U(x)=Psi(X/r)[y_1(r)+5t j_2(r)]

vanishes on every entire boundary and has the common exact decomposition

    U=H+s,
    H(x)=i j_1(r)Psi(X/r)+5 j_2(r)t Psi(X/r),
    s(x)=-i h_1(r)Psi(X/r).

H is a globally entire Helmholtz solution with the smooth real-direction Herglotz density

    [(Q^T omega)_1+i(Q^T omega)_2]
                 [1-5(Q^T omega)_3]/(4pi).

The field s is smooth in every exterior, outgoing, and is the actual scattered field for that auxiliary H on every D_j. In the normalization s=exp(ik|x|)F(x/|x|)/|x|+O(|x|^-2), its common far field is

    F(omega)=(i/k)[(Q^T omega)_1+i(Q^T omega)_2].

With outward obstacle normal nu_j and q_j=partial_(nu_j)U, every domain satisfies BOTH exact plane-wave translation-moment identities:

    integral_(boundary D_j)|q_j|^2nu_j
       =2k^2 integral_(S^2)(omega-d)|F(omega)|^2 d omega
       =-(16pi/3)d,

    integral_(boundary D_j)q_j^2nu_j
       =-8pi i k d F(-d)=0.

The pressure force convention is one half of the first boundary integral. Its value is therefore -(8pi/3)d, independently of k and j.

The exact missing physical condition is retained:

    H(0)=0, whereas exp(ikx dot d) at zero equals 1;
    F(d)=F(-d)=0;
    integral_(S^2)|F|^2=8pi/(3k^2).

Consequently F violates the plane-wave optical identity
4pi Im F(d)=k integral|F|^2. The total field U cannot be reinterpreted as a coefficient-one plane-wave scattering field by changing its decomposition; U-exp(ikx dot d) fails outgoing radiation on the exterior axis.

This is an exact auxiliary-incidence countertest to the sufficiency of the two translation moments. It does not satisfy all original physical hypotheses, does not satisfy the optical theorem, and supplies no original same-plane-wave pair. There is no claim of a uniform bound on the diameters of the infinite sequence of domains.

The older small-amplitude y_1 plus E j_2 construction and force calculation are explicitly acknowledged as retained c007 results. The present extension is the unrestricted real-amplitude high-zero-interval construction, its amplitude-five simultaneous moment matching, and the explicit remaining optical failure. PROOF_v2.md contains the full independent proof and the older calculations needed by it.
