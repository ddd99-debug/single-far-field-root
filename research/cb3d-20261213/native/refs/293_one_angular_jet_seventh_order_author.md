# An angular jet at one direction and a complete Dirichlet wall

Fix \(k>0\), use coordinates with \(d=e_3\), and let \(U=e^{ikz}P(x,y,z)\) be a nonzero entire Helmholtz solution with polynomial envelope. This includes every nonzero finite-order angular distribution supported at \(d\). The Fourier transform of its pushforward to \(kS^2\) is injective, and differentiation in any real angular chart gives the stated polynomial. Precisely,
\[
                 \Delta P+2ikP_z=0.                                      \tag{1}
\]
A nonzero scattered field for such an illumination is equivalent, by the exterior Dirichlet problem and Rellich's lemma, to failure of its trace to vanish on the complete physical wall.

**Conclusions for arbitrary smooth bounded walls.**

* If \(\deg_zP\le3\), the field cannot vanish on the boundary of any nonempty bounded smooth open set. This includes every single-point angular jet of order at most seven, with arbitrary complex transverse derivatives.
* Resolve \(P\) into the finitely many integer azimuthal modes about **any** chosen line parallel to \(d\). At arbitrary jet order there can be no complete bounded wall if the indices all lie in \([-1,\infty)\) or all in \((-\infty,1]\). With all indices of one weak sign there is no open real surface patch of zeros at all.
* At arbitrary order, a field with only two azimuthal indices also has no complete bounded wall, regardless of the separation of the indices. Its only possible two-dimensional real zero pieces are vertical planes.
* More generally every real polynomial factor \(Q\) of \(P\) with extreme azimuthal indices \(\pm M\) has constant extreme coefficients after taking out the factors \((x\pm i y)^M\). If \(M\le1\), any such factor is independent of \(z\).

It follows that a hypothetical field vanishing on a complete wall must have axial degree at least four and must contain indices at most \(-2\) and at least \(2\) in **every** parallel-axis expansion. The case of arbitrarily many positive and negative modes with a higher-bandwidth real divisor remains unresolved.

## Energy and the cubic longitudinal envelope

Let \(\Omega\) be a bounded smooth open set where \(U\) has zero trace. The divergence-free current \(J=\Im(\bar U\nabla U)\) has zero boundary value, so applying the divergence theorem to \(zJ\) gives \(\int_\Omega J_z=0\). Since \(J_z=k|P|^2+\Im(\bar P P_z)\), this gives the first identity below. Testing the Dirichlet eigenvalue equation for \(U\) by \(U\) and expanding its modulated gradient then gives the second:
\[
   -\Im\int_\Omega \bar P P_z=k\|P\|_2^2,\qquad
   \|\nabla P\|_2^2=2k^2\|P\|_2^2 .                                  \tag{2}
\]
There is positive transverse gradient energy. Otherwise \(P\) would depend only on \(z\) by its being polynomial and constant in the transverse variables on an open set. Its zero trace would then kill it, since the boundary of a bounded nonempty open set realizes all heights in a nontrivial interval on at least one connected component. Equivalently, (1) makes a globally transverse-independent polynomial constant. Thus
\[
     \left|\Im\int_\Omega\bar P P_z\right|
          >2^{-1/2}\|P\|_2\|P_z\|_2.                                \tag{3}
\]

A polynomial \(f\) of degree at most three that vanishes at both ends of a real interval satisfies instead
\[
        \left|\Im\int\bar f f'\right|\le c_*\,\|f\|_2\|f'\|_2,
 \quad
 c_*=\frac{16/15}{\sqrt{(16/15)(8/5)}+\sqrt{(16/105)(8/3)}}
      <0.56.                                                        \tag{4}
\]
The ratio is invariant under real changes of interval scale. On \([-1,1]\) write \(f=A(1-x^2)+Bx(1-x^2)\). The two squared masses are \(16/15,16/105\); the two squared derivative norms are \(8/3,8/5\). In each pair the real basis functions are orthogonal by parity. The signed current is \((16/15)\Im(\bar A B)\), from one integration by parts. Cauchy–Schwarz in the two positive quadratic forms gives (4), with equality attainable by quadrature coefficients of suitable magnitude. On each line parallel to \(d\), take every component interval of the intersection with \(\Omega\); the continuous trace is zero at each endpoint. Sum (4) over intervals, integrate over the transverse base and apply Cauchy–Schwarz. The resulting inequality contradicts (3). In a local angular chart \(\omega=(t_1,t_2,\sqrt{1-|t|^2})\), each factor \(z\) after removal of \(e^{ikz}\) is accompanied by a factor \(\sqrt{1-|t|^2}-1\) of order two. Jet order at most seven implies \(\deg_z P\le3\).

The single-interval inequality with constant \(1/\sqrt2\) already fails at degree four. Let \(L_j\) denote the Legendre polynomial on \([-1,1]\), \(b_j=L_j-L_{j+2}\), and \(f=5b_0+8i b_1-5b_2\). Each term vanishes at both endpoints. Orthogonality, \(b_j'=-(2j+3)L_{j+1}\), and \(\int b_jb_{j+1}'=2\) give
\[
 \|f\|_2^2=9860/63,\qquad \|f'\|_2^2=1140,\qquad
            \Im\int\bar f f'=320.
\]
In particular \(2\cdot320^2>(9860/63)1140\). This countertest addresses the chord estimate; it supplies no compact wall.

## The leading radial-axial polynomial of an azimuthal coefficient

Use \(w=x+i y,\ v=x-i y,\ s=wv\). In the complex polynomial ring regard \(w,v,z\) as independent. A polynomial has a unique expansion in azimuthal indices \(m\in\mathbb Z\); a term with index \(m\) is \(w^{m_+}v^{m_-}f_m(s,z)\), where \(m_+=\max(m,0)\), \(m_-=\max(-m,0)\). Write \(f^\#\) for conjugation of coefficients in \(s,z\). Reflection on the full ring conjugates coefficients and interchanges \(w,v\); it fixes exactly the polynomials real on real space.

Equation (1) is rotation invariant. For each nonzero \(f=f_m\), with \(\ell=|m|\), it becomes
\[
     4\{s f_{ss}+(\ell+1)f_s\}+f_{zz}+2ik f_z=0.                  \tag{5}
\]
Let \(N=\deg_{s,z} f\). In its top homogeneous form, write \(a_j\) for the coefficient of \(s^j z^{N-j}\). Equation (5) in degree \(N-1\) gives
\[
 4(j+1)(j+\ell+1)a_{j+1}+2ik(N-j)a_j=0.
\]
Thus \(a_0\ne0\), \(f(0,z)\) is a nonzero polynomial of degree \(N\), and
\[
     f_{\rm top}(s,z)=a_0z^N
         \frac{L_N^{(\ell)}(ik s/(2z))}{L_N^{(\ell)}(0)}.           \tag{6}
\]
Every zero of the associated Laguerre polynomial is strictly positive and simple. Consequently every linear factor of (6) is \(z-i c s\) with \(c>0\). In particular \(f\) is coprime in \(\mathbb C[s,z]\) to \(g^\#\) for *any* nonzero forward coefficient \(g\), regardless of its degree or azimuthal index. Indeed the leading form of a common nonconstant factor would divide both a product of \(z-i c s\) and a product of \(z+i c' s\), \(c,c'>0\). A nonzero forward coefficient is also coprime to \(s\). The Laguerre zero fact follows from orthogonality for the positive weight \(t^\ell e^{-t}\) on \((0,\infty)\), by multiplying by the product of all its roots of odd multiplicity in that interval. [NIST DLMF, zeros of orthogonal polynomials](https://dlmf.nist.gov/18.2#vi)

## Real factors, their two extreme modes, and the case of bandwidth one

Let \(Q\) be a real polynomial factor of \(P\); write \(P=QR\). If \(Q\) has only index zero, \(Q\in\mathbb R[s,z]\) divides every \(f_m\) and its conjugate. The coprimality following (6) makes \(Q\) constant. Otherwise its largest and smallest indices are \(M,-M\) with \(M\ge1\), and opposite coefficients satisfy \(q_{-M}=q_M^\#\). Write \(r_-,r_+\) for the extreme indices of \(R\). The extreme indices of \(P\) are \(r_--M,r_++M\), since the extremal coefficient of a product comes from exactly one pair of indices. If \(r_->0\), the product of the indices \(-M,r_-\) acquires a factor \(s^{\min(M,r_-)}\) after taking out the standard pure \(w\) or \(v\) power. This contradicts \(f_{r_--M}(0,z)\ne0\). Similarly \(r_+<0\) is impossible. Hence \(r_-\le0\le r_+\). The polynomial \(q_M\) divides \(f_{r_++M}\) and \(f_{r_--M}^\#\). Their coprimality proves that \(q_M\) is a nonzero constant.

When \(M=1\), write \(Q=a w+\bar a v+q(s,z)\) with \(a\ne0,\ q\in\mathbb R[s,z]\). We prove \(q_z=0\). If \(q\) is nonconstant put \(D=\deg_{s,z}q\). Use the Laurent ring \(\mathbb C[w,w^{-1},s,z]\) via \(v=s/w\), with weights \(1/2,1,c\) on \(w,s,z\). A largest-weight component of a product is the product of the respective largest-weight components, since the ring is a domain and all sums are finite. At \(c=1\) the largest-weight part of \(Q\) is \(q_D(s,z)\) because \(D\ge1>1/2\). It divides the largest-weight parts of both \(P\) and its reflection. Since it is independent of \(w\), it divides every Laurent coefficient of each such part. Each nonzero coefficient from \(P\) has the form \(s^{m_-} f_{m,\rm top}(s,z)\), and the analogous coefficient from the reflection is a power of \(s\) times a reflected leading polynomial. By (6) their only possible common factor is a power of \(s\). Therefore \(q_D=a_Ds^D\).

If \(q\) contains any \(s^jz^\ell\) with \(\ell>0\), then \(j+\ell<D\). Set
\[
       c_*=\min_{\ell>0,\,[s^jz^\ell]q\ne0}(D-j)/\ell>1.
\]
At \(c=c_*\) the largest-weight part of \(Q\) is a polynomial in \(s,z\) containing \(s^D\) and at least one other monomial. Its weight \(D>1/2\) still exceeds the weight of the \(aw+\bar a s/w\) terms. For \(c>1\), however, the unique highest-weight monomial of each \(f_m\) is \(a_0z^{N_m}\), since \(f_m\) has total degree \(N_m\) and nonzero \(z^{N_m}\) coefficient. Every nonzero Laurent coefficient of the largest-weight part of \(P\) is therefore a single monomial in \(s,z\). No polynomial with two or more monomials divides a nonzero monomial in \(\mathbb C[s,z]\). This contradiction proves \(q_z=0\).

If all indices of \(P\) are nonnegative, then \(r_--M<0\) precludes any nonconstant real factor at all. The same argument applies to all nonpositive indices. If the smallest index of \(P\) is at least \(-1\), then \(M\le1\) for every real factor; likewise when the largest is at most one. The proved description then makes every real factor independent of \(z\).

For completeness, an open smooth real zero patch forces a factor real up to scalar. Factor \(P\) into complex irreducibles. One factor contains an open subpatch since a finite union of relatively closed nowhere dense sets cannot cover a smooth patch. Its reflection contains that same subpatch. Distinct complex irreducibles have common complex dimension at most one, so cannot contain a smooth real two-dimensional subpatch of \(\mathbb R^3\); a regular complex curve has real locus of dimension at most one, and the singular sublocus is smaller. Equivalently the real patch is maximally totally real in the complex hypersurface at a regular point. The irreducible factor and its reflection therefore agree up to a constant, which can be removed by scaling to make the factor real. When all such factors are independent of \(z\), their union is vertical with transverse projection inside a finite union of proper real planar algebraic zero sets. A smooth compact wall has a point of maximum \(z\) with horizontal tangent plane and hence has a patch with open transverse projection. Shrink to such a patch and select an irreducible carrier as above. Its vertical character contradicts that projection. This proves the single-sign and one-additional-index conclusions.

## Two arbitrary azimuthal indices

Suppose \(P\) has exactly two nonzero modes with indices \(m,n\). At a real zero with \(s>0\), their magnitudes agree, giving
\[
     s^{|m|} f_m f_m^\#=s^{|n|} f_n f_n^\#.                       \tag{7}
\]
For a surface patch with open projection to the meridional \((s,z)\) plane, this is a polynomial identity. Since the \(f_j\) are coprime to \(s\), it forces \(|m|=|n|\). As the indices are distinct, \(n=-m\). Coprimality between any forward coefficient and any reflected coefficient in (6) gives \(f_m=Cf_{-m}\) with \(|C|=1\). Then \(P\) is \(f_{-m}(s,z)\) times a real multiple, up to a constant phase, of \(C w^{|m|}+v^{|m|}\) after interchanging indices if necessary. The latter zeros are vertical planes. The common zeros of \(f_{-m}\) and \(f_{-m}^\#\) are finite in the complex \((s,z)\)-plane, hence produce at most circles and axis points in real space.

If a nonempty surface patch with \(s>0\) does not project submersively anywhere to the meridional plane, the rotation vector around the axis is tangent everywhere there. Its local integral curves include open arcs of circles. The two-term Fourier polynomial vanishes on an angular interval and therefore both coefficients vanish at those \((s,z)\). For either coefficient, its coprimality with its reflection limits those meridional points to a finite set, which cannot support a surface patch. Thus the preceding analysis covers every two-dimensional patch and a compact complete wall is impossible.

The general real-divisor problem first remaining after these arguments requires \(M\ge2\) and both signs of azimuthal indices. The unit plane is nowhere zero. These single-obstacle results do not remove the outgoing field in any equal-data pair and do not settle the original single-plane two-obstacle uniqueness question. The present proof is **AUDIT_FINDING_ONLY / NOT_LEAN_FORMALIZED**.
