Run_id: 20260909T042232Z_36d52f15f1f3. Statement: # High-order auxiliary zero graphs matching both plane-wave translation moments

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
. Proof:
# High-order zero graphs matching both plane-wave translation moments

Author proof; no verification outcome is a premise.

Dependency tag: UNCONDITIONAL_AUXILIARY_COUNTERTEST. The exact incident field in this construction is a smooth-density Herglotz wave, not the prescribed coefficient-one plane wave. This proof tests the sufficiency of two necessary plane-wave translation-moment identities. It does not test the sufficiency of those identities together with the optical theorem: the latter explicitly fails.

The earlier independent derivation is retained without changes as PROOF_INDEPENDENT_REDISCOVERY_V1.md. Its small-parameter curved model and original-class moment identities are rediscoveries of the complete c007 sources listed in SOURCE_BINDING.json. The new step here is the unrestricted real amplitude realized on arbitrarily high zero graphs, followed by exact simultaneous matching of both translation moments at amplitude five. Every mathematical ingredient needed for that step, including the older field and force calculation, is proved below.

## 1. Statement and conventions

Fix any real k>0 and real unit vector d. There exist countably infinitely many bounded real-analytic radial-graph domains D_0,D_1,... with

    closure(D_j) contained in D_(j+1),

each a topological ball with connected exterior, a single entire Helmholtz incident field H, and a single outgoing field s, such that U=H+s vanishes on each WHOLE boundary. The same s is consequently the scattered field of each D_j for that auxiliary incident H.

Write nu_j for the normal from D_j into its exterior, q_j=partial_(nu_j)U, and normalize the common far field by s(x)=exp(ik|x|)F(x/|x|)/|x|+O(|x|^-2). Then every j satisfies the two exact identities

    integral_(boundary D_j) |q_j|^2 nu_j
        =2k^2 integral_(S^2) (omega-d)|F(omega)|^2 d omega
        =-(16pi/3)d,                                      (1.1)

    integral_(boundary D_j) q_j^2 nu_j
        =-8pi i k d F(-d)=0.                              (1.2)

These are the full conjugated and nonconjugated translation-moment formulas of coefficient-one plane-wave scattering, including their constants and vectors, not merely equality of the two obstacle forces or a sign condition.

Nevertheless

    H(0)=0,
    F(d)=F(-d)=0,
    integral_(S^2)|F|^2=8pi/(3k^2)>0.                     (1.3)

Thus H is not exp(ikx dot d), and this F violates the scalar plane-wave optical theorem

    4pi Im F(d)=k integral_(S^2)|F|^2.                    (1.4)

In particular the constructed pair is not a counterexample to the original inverse problem, and these fields cannot be reassigned as plane-wave total fields by relabeling their incident term. No current-backflow claim along d is included: in this aligned example the azimuthal current has zero d component.

## 2. Explicit auxiliary field at frequency one

Choose a positively oriented real orthonormal frame (e_1,e_2,e_3) later rotated so that e_3 points along -d. For now use its Cartesian coordinates X=(X_1,X_2,X_3), r=|X|>0, t=X_3/r, and

    Psi(X/r)=(X_1+iX_2)/r.

Define the elementary radial functions

    j_0(r)=sin(r)/r,
    j_1(r)=sin(r)/r^2-cos(r)/r,
    j_2(r)=(3/r^3-1/r)sin(r)-3cos(r)/r^2,
    y_0(r)=-cos(r)/r,
    y_1(r)=-cos(r)/r^2-sin(r)/r,
    h_1(r)=j_1(r)+i y_1(r).

For every real E, with no smallness restriction, put

    W_E(X)=Psi(X/r)[y_1(r)+E t j_2(r)],                   (2.1)
    H_E(X)=i j_1(r)Psi(X/r)+E j_2(r)t Psi(X/r),
    s_1(X)=-i h_1(r)Psi(X/r).

The identity y_1=i j_1-i h_1 gives W_E=H_E+s_1. Direct differentiation yields

    j_0'=-j_1,             j_1'=j_0-2j_1/r,
    j_2=3j_1/r-j_0,        j_2'=j_1-3j_2/r,
    y_1'=y_0-2y_1/r.

The degree-one and degree-two radial functions solve

    f_l''+(2/r)f_l'+(1-l(l+1)/r^2)f_l=0.

The polynomials X_1+iX_2 and (X_1+iX_2)X_3 are harmonic homogeneous of degrees one and two. For any harmonic homogeneous polynomial P_l, differentiation in polar coordinates gives

    Delta[P_l(X) f_l(r)/r^l]
       =P_l(X)/r^l [f_l''+(2/r)f_l'-l(l+1)f_l/r^2].

Consequently W_E and s_1 solve (Delta+1)u=0 on r>0, and H_E solves it everywhere. The entire assertion can also be checked by the following actual incident angular spectrum:

    H_E(X)=(1/(4pi)) integral_(S^2)
          (omega_1+i omega_2)(1-E omega_3)
          exp(i X dot omega) d omega.                   (2.2)

To derive (2.2), integration in polar coordinates gives
integral exp(iX dot omega)=4pi j_0(r). Apply partial_1+i partial_2, and then also partial_3, under this compact integral. Since j_0''-j_0'/r=j_2, the two resulting identities are

    integral (omega_1+i omega_2) exp(iX dot omega)
          =4pi i j_1(r)Psi,
    integral (omega_1+i omega_2)omega_3 exp(iX dot omega)
          =-4pi j_2(r)t Psi.

Formula (2.2) follows, and proves holomorphic extension of H_E to all complex X. The density is a smooth finite-degree complex polynomial restricted to the real sphere. No positivity requirement is imposed on a Herglotz density.

Finally the elementary formula

    h_1(r)=-exp(ir)(1+i/r)/r

proves uniform outgoing radiation of s_1 and its derivatives at infinity, with far field i Psi. The sole real singularity of s_1 is the origin.

## 3. A global ratio lemma replacing the old small-parameter argument

Let A=y_1 and B=j_2. Their explicit formulas give

    A'B-AB'
       =2/r^3+sin(2r)/r^4+3cos(2r)/r^5
                       -3sin(2r)/(2r^6).                (3.1)

For clarity, the coefficients before collecting double angles are

    cos(r)^2: 2/r^3+3/r^5,
    sin(r)^2: 2/r^3-3/r^5,
    sin(r)cos(r): 2/r^4-3/r^6.

These follow by substituting

    A'=(2/r^3-1/r)cos(r)+2sin(r)/r^2,
    B'=(-1/r+9/r^3)cos(r)+(4/r^2-9/r^4)sin(r).

There is therefore the explicit uniform lower bound

    A'B-AB'
       >= r^-3[2-1/r-3/r^2-3/(2r^3)]
       >= 9/(16r^3)>0                for every r>=2.    (3.2)

The first inequality uses only |sin|,|cos|<=1. The bracket is increasing on r>0 and equals 9/16 at r=2.

There are infinitely many simple positive zeros of B above 2. Indeed

    B(n pi)=3(-1)^(n+1)/(n pi)^2

alternates sign, so the intermediate value theorem supplies arbitrarily large zeros. The analytic function B is not identically zero and has finitely many zeros on any compact subinterval of (0,infinity). At a zero a simultaneous vanishing B'=0 would force the solution of its nonsingular second-order radial equation to be identically zero, a contradiction. Thus the zeros are simple. Select the ordered sequence z_0<z_1<... of all zeros above any fixed zero z_0>2.

On each consecutive-zero interval I_j=(z_j,z_(j+1)), define

    h(r)=y_1(r)/j_2(r).

By (3.2), h'(r)=(A'B-AB')/B^2>0 throughout I_j. The residue at every endpoint z>2 is negative:

    A(z)/B'(z)<0.                                        (3.3)

This already follows from (3.2) evaluated at B(z)=0. There is also an exact expression. At such a zero B'=j_1, and B=0 implies j_0=3j_1/z. Substitution of the trigonometric expressions gives

    j_1(z)=sin(z)/3,
    y_1(z)=-(2z^2+3)sin(z)/(3z^3),
    A(z)/B'(z)=-(2z^2+3)/z^3.                            (3.4)

Here sin(z) cannot vanish at a B zero. It follows from the simple poles and their negative residues that

    lim_(r downarrow z_j) h(r)=-infinity,
    lim_(r uparrow z_(j+1)) h(r)=+infinity.

Hence h maps I_j real-analytically, strictly increasingly, and bijectively onto the entire real line. Its inverse h_j^(-1):R->I_j is real analytic by the ordinary local real-analytic inverse theorem; uniqueness patches these local inverses over all R. This step controls arbitrarily large fixed real E, not just a perturbation near E=0.

## 4. Infinitely many whole analytic zero spheres at every real amplitude

For any fixed real E define

    R_(j,E)(t)=h_j^(-1)(-E t),           t in R.           (4.1)

This is real analytic on a neighborhood of [-1,1], indeed on R, and

    z_j<R_(j,E)(t)<z_(j+1),
    y_1(R_(j,E)(t))+E t j_2(R_(j,E)(t))=0.               (4.2)

Because [-1,1] is compact, its radii have positive distance from both endpoints. For E not zero, R'=-E/h'(R) never vanishes. The graphs are thus nonconstant.

Let

    D_(j,E)^*={0} union
        {X not zero: |X|<R_(j,E)(X_3/|X|)}.

Its boundary parametrization theta->R_(j,E)(theta_3)theta is a real-analytic embedding of S^2. One can avoid all spherical-coordinate pole issues as follows. Near the positive compact range of r set

    g(X)=y_1(r)+E (X_3/r)j_2(r).

It is a real-analytic Cartesian function. At any graph point its derivative in the radial direction holding theta fixed equals

    partial_r g=j_2(r)h'(r) not zero.                    (4.3)

Thus the whole graph, including both poles, is a regular analytic level set. The positive radial parametrization identifies its inside as a bounded one-sided open domain with that entire boundary. It is star-shaped and a topological ball, for example by the continuous radial homeomorphism of the closed unit ball onto its closure. Every exterior point can travel along its outward radial ray to a common sufficiently large sphere; hence its exterior is connected.

The consecutive interval ordering and compactness imply

    closure(D_(j,E)^*) contained in D_(j+1,E)^*.

Indeed max_t R_(j,E)(t)<z_(j+1)<min_t R_(j+1,E)(t). This also proves positive separation between each adjacent pair of compact boundaries.

The total field vanishes on the entire graph because (4.2) annihilates its bracket. At the poles Psi also vanishes, but the proof did not divide by Psi to construct a possibly incomplete surface. In Cartesian form

    W_E(X)=(X_1+iX_2)
       [y_1(r)/r+E X_3 j_2(r)/r^2],

which is smooth near every boundary point. Its tangential derivatives vanish on the whole graph. Off the axis its normal derivative is nonzero by (4.3); at the poles its possible zero normal derivative creates no boundary singularity.

This construction produces an arbitrary number, and in fact an infinite sequence, of exact zero boundaries for the SAME fixed W_E and H_E. No uniform bound on their diameters is asserted.

## 5. Complete pressure force calculation for arbitrary E

For a complex solution of (Delta+1)W=0 define the real symmetric tensor

    T_ab=Re(partial_a W conjugate(partial_b W))
           -(delta_ab/2)(|grad W|^2-|W|^2).

Product differentiation and Delta W=-W give div T=0 away from the origin. On a smooth zero boundary, grad W=q nu and

    T nu=(|q|^2/2)nu.                                    (5.1)

We now compute its exact resultant, including the full incoming-outgoing interference of W_E. Rotation about the X_3 axis transforms W_E by a constant phase, so its quadratic stress transforms covariantly and its integrated force is parallel to e_3. Set t=cos(theta), A=y_1(r), B=j_2(r). In spherical coordinates,

    W=exp(i phi)sqrt(1-t^2)(A+E B t),
    W_r=exp(i phi)sqrt(1-t^2)(A'+E B't),
    W_theta=exp(i phi)[A t+E B(2t^2-1)],
    W_phi=iW.

As partial_3=t partial_r-sqrt(1-t^2)partial_theta/r,

    (T nu) dot e_3
      =(t/2)[|W_r|^2+|W|^2
                   -( |W_theta|^2+|W_phi|^2/(1-t^2) )/r^2]
        -sqrt(1-t^2)Re(W_theta conjugate(W_r))/r.         (5.2)

The terms of degree zero and two in E integrate to zero by oddness in t. The coefficient of E in (5.2) is

    t^2(1-t^2)(A'B'+AB)-2AB t^4/r^2
      -(1-t^2)[AB't^2+BA'(2t^2-1)]/r.

Using the exact elementary integrals

    integral_(-1)^1 t^2(1-t^2)=4/15,
    integral_(-1)^1 t^4=2/5,
    integral_(-1)^1(1-t^2)(2t^2-1)=-4/5

and multiplying by 2pi r^2 gives

    integral_(S_r)T nu
      =(8pi E/15)
          [r^2(A'B'+AB)-3AB-rAB'+3rBA'] e_3.             (5.3)

The bracket is exactly one. To check all cancellations, substitute
B'=j_1-3B/r into that bracket. The terms -3rA'B and +3rBA' cancel, and -3AB and +3AB cancel, leaving

    r^2(A'j_1+AB)-rA j_1.

Next A'=y_0-2A/r and B=3j_1/r-j_0 reduce this to

    r^2(y_0j_1-Aj_0).

Finally the explicit sine/cosine expressions give
y_0j_1-y_1j_0=1/r^2. Therefore for every r>0 and every real E,

    integral_(S_r)T nu=(8pi E/15)e_3.                   (5.4)

For any of the whole zero graphs choose a small sphere centered at the origin inside its domain. The closed region between that sphere and the graph avoids the singular origin. The divergence theorem, with its two opposite boundary orientations, equates their stress fluxes. Using (5.1) gives

    (1/2) integral_(boundary D_(j,E)^*) |q_j|^2 nu_j
         =(8pi E/15)e_3.                                (5.5)

There is no small-E remainder in this identity.

## 6. The full nonconjugated translation vector

This vector can be computed directly, without assuming any plane-wave identity. On the graph, rotations by angle phi about e_3 multiply W_E and its outward normal derivative by exp(i phi). All radial and meridional coefficients are real. Thus, away from the two poles, one can write

    q_j(t,phi)=exp(i phi) Q_j(t),        Q_j(t) real,
    nu_j(t,phi)
        =(n_rho(t)cos(phi),n_rho(t)sin(phi),n_z(t)).

The surface measure is a function of t times dt dphi on the open meridian interval. Consequently every component of q_j^2 nu_j has phi frequency among 1,2,3 and integrates to zero over 0<=phi<=2pi. Smoothness proved in Section 4 ensures integrability and justifies taking the limits at the measure-zero poles. Therefore

    integral_(boundary D_(j,E)^*) q_j^2 nu_j=0            (6.1)

for every j and every real E.

## 7. Scaling, the amplitude-five choice, and both exact matches

Return to the prescribed k,d. Choose a positively oriented orthogonal matrix Q whose third column a is -d. Define

    X=k Q^T x,
    D_j={x: k Q^T x in D_(j,5)^*},
    U(x)=W_5(kQ^T x),
    H(x)=H_5(kQ^T x),
    s(x)=s_1(kQ^T x).

The chain rule gives (Delta_x+k^2)U=0 in every exterior, (Delta_x+k^2)H=0 in all R^3, and the same PDE and outgoing radiation for s away from the origin. The singular origin lies inside all domains. Scaling and rotation preserve all the boundary, one-sidedness, topological and connectivity properties of Section 4. The explicit incident field is

    H(x)=(1/(4pi)) integral_(S^2)
       [(Q^T omega)_1+i(Q^T omega)_2]
       [1-5(Q^T omega)_3] exp(ik x dot omega) d omega.    (7.1)

Its density is smooth on the real unit sphere.

The common far field is exactly

    F(omega)=(i/k)[(Q^T omega)_1+i(Q^T omega)_2].          (7.2)

This follows directly from the outgoing expression in Section 2. The O(r^-2) expansion and Sommerfeld remainder are uniform in direction. Because U vanishes on every entire boundary, s solves each direct sound-soft problem for the auxiliary H. Uniqueness, if needed, follows from the imaginary Green identity for a homogeneous outgoing zero-trace difference, followed by vanishing far field, its outgoing spherical expansion outside a ball, and analytic continuation in the connected exterior. Thus these are exact scattering pairs for H.

Under X=kQ^T x the tensor scales as T_k(U)=k^2 Q T_1(W_5)Q^T, and area scales as k^-2. Equation (5.5) therefore gives

    (1/2) integral_(boundary D_j)|q_j|^2nu_j
           =(8pi*5/15)a=-(8pi/3)d.                      (7.3)

The nonconjugated vector (6.1) likewise stays zero. On the other hand the even function |F|^2 has

    integral_(S^2) omega |F|^2=0,
    integral_(S^2)|F|^2
        =k^-2 integral_(S^2)(1-(omega dot a)^2)
        =8pi/(3k^2).                                   (7.4)

Equations (7.3)-(7.4) prove the entire vector equality (1.1). Since d=-a, both d and -d are poles of Psi(Q^T omega), so F(-d)=F(d)=0. Equation (6.1) now gives precisely (1.2), not just zero on both sides for a pair without the required far-field expression.

## 8. The remaining optical and incident failures are exact

For clarity, here is a direct derivation of the plane-wave optical condition used to reject this far field. Let p=exp(ikd dot x), let s be outgoing with far field F, and suppose p+s is a sound-soft total field on an individually smooth connected exterior. The imaginary part of Green's identity on a truncated exterior gives

    Im integral_(S_R) conjugate(p+s) partial_r(p+s)=0.

The pure-p term is zero by integration of d dot omega. The outgoing pure-s term tends to k integral|F|^2. For the cross term, the exterior Green representation, or its leading far-field coefficient, gives the exact sphere identity

    J=integral_(S_R)[s partial_r conjugate(p)
                       -conjugate(p)partial_r s]=4pi F(d).

Indeed the outgoing representation on S_R has integrand
s(y)partial_(nu_y)Phi_k(x,y)-Phi_k(x,y)partial_nu s(y); inserting the leading coefficient exp(-ik omega dot y)/(4pi) at omega=d gives J. This representation follows from Green's second identity in the exterior annulus and the outgoing condition. Now

    Im integral_(S_R)[conjugate(p)partial_r s
                              +conjugate(s)partial_r p]
       =-Im J.

Passing to infinity proves (1.4). All boundaries used in this argument are the original smooth obstacle boundary and a sphere; no geometry of an obstacle difference is involved.

For the constructed F, equation (7.4) makes the right side of (1.4) equal 8pi/(3k)>0, while F(d)=0. Thus no nonempty coefficient-one plane-wave sound-soft obstacle can have this F. Matching (1.1)-(1.2) alone did not enforce the independent incoming/outgoing scalar flux identity.

Independently H(0)=0 by (7.1), or by its degree-one and degree-two regular modes, whereas exp(ikx dot d) equals one at zero. More strongly H and U vanish on the entire real axis Ra away from the singular origin where appropriate. On the exterior ray x=-r d=r a the hypothetical scattered term U-p is exactly -exp(-ikr), and

    (partial_r-ik)(U-p)=2ik exp(-ikr).

It does not satisfy outgoing radiation. Thus retaining U while merely replacing the word "incident" by p cannot produce the original physical situation.

## 9. Precise delta from the retained small-amplitude diagnostic

The complete c007 diagnostic already established the field (2.1), its exact smooth Herglotz decomposition, the force computation (5.4), and whole zero graphs near the first two y_1 zeros for sufficiently small |E|. It also derived that matching the full plane force would require E a=-5d and therefore cannot happen in that small-parameter range.

This proof does not overturn that assertion. Its replacement for the small-parameter graph argument is the global ratio lemma (3.1)-(3.4) on every sufficiently high consecutive j_2-zero interval. This permits the finite amplitude E=5, gives arbitrarily many ordered whole graphs, and changes the force-match conclusion. The nonconjugated vector is then checked in full and matches as well. The scalar optical failure is retained explicitly, so no original-class counterexample or completed uniqueness argument is claimed.

The tested false implication is only:

    exact auxiliary Helmholtz/outgoing/whole-zero-boundary pair
       + both exact plane-wave translation-moment identities
       => impossibility.

The example satisfies the displayed premises and exists. It does not satisfy the coefficient-one plane incidence or its optical identity. Whether the original physical conditions exclude every isolated same-data pair remains outside this result.

This is an exact proof with no floating-point root, finite-tail, or numerical equality premise. No native verifier was called by this author.


# Fresh complete verification boundary

Verify the entire normalized high-amplitude auxiliary countertest and all nine complete proof sections, including every older field/force calculation carrying it. Check the exact Wronskian-like formula and explicit uniform r>=2 lower bound; infinitely many simple j2 zeros and negative endpoint residues; each ratio interval as a global real-analytic bijection; whole real-analytic radial boundaries for EVERY fixed real amplitude including all poles, strict nesting and connected exteriors; the exact common smooth Herglotz incident field plus outgoing scatterer field; complete conjugated force including all interference; nonconjugated vector and rotation/scaling; amplitude E=5 and axis=-d simultaneously matching BOTH full plane-specific translation-moment identities with the exact physical k constants. Check and retain the scalar optical theorem derivation and its explicit failure, including F(d)=F(-d)=0 and norm 8pi/(3k^2), plus failure of any relabeled coefficient-one plane decomposition. This is NOT an original physical same-plane pair, not a claim to satisfy all physical data constraints, and not a backward-current result along d. The previous small-E curved-force diagnostic already has the same field and force but only local root graphs and a small-E force mismatch; the additional claimed scope is the proved global high-root ratio inversion allowing amplitude five. No existing verdict is a premise. No numerical root/series approximation, source audit alone, or scalar optical failure alone substitutes for verification of the entire positive existence and matching theorem. The separately retained dual-frequency derivative note and independent rediscovery draft are not part of this submission.


Use AGENTS.md to verify the above proof for the statement.