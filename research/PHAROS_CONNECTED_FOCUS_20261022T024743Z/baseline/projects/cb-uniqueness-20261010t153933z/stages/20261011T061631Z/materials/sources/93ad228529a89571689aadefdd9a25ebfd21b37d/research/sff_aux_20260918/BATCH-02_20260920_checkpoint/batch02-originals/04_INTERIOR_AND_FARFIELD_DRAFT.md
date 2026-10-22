# Interior continuation and the equal-far-field step

Status: PROVED-IN-DRAFT with complete elementary arguments below; not submitted and not verifier accepted. These arguments support the same phase/current candidate. They use no retrieved paper as a black box and do not create a second research mechanism.

## Interior real analyticity of a Helmholtz field

Let O be open in R^3 and v be a complex C^2 function on O satisfying Delta v+k^2v=0. On O times R define V(x,t)=exp(k t)v(x). Direct differentiation gives the four-dimensional equation Delta_(x,t) V=0.

Here is the local analyticity argument for this harmonic extension. On a four-dimensional ball of radius R centered at zero and compactly contained in its domain, Green's identity gives

    V(X)=integral_{|Y|=R} [(R^2-|X|^2)/(2pi^2 R |X-Y|^4)] V(Y) dS_Y,
    |X|<R.

For completeness, the Green function producing this formula is

    G(X,Y)=1/(4pi^2 |Y-X|^2)
           -(R/|X|)^2/(4pi^2 |Y-R^2X/|X|^2|^2),     X != 0,

with the limit 1/(4pi^2|Y|^2)-1/(4pi^2R^2) at X=0. The second pole is outside the ball. On |Y|=R, the identity |Y-R^2X/|X|^2|=(R/|X|)|Y-X| gives G=0. The function 1/(4pi^2|Y-X|^2) has negative-Laplacian mass one at X: integrate its inward singular contribution on a small sphere, whose area is 2pi^2 epsilon^3 and whose radial derivative is -1/(2pi^2 epsilon^3). Apply Green's identity off that sphere, then let its radius tend to zero. The boundary normal derivative of G is the negative of the displayed Poisson kernel; differentiating its explicit expression gives this value. The formula follows for each real and imaginary part of V.

For |X|<R/4 and |Y|=R, write

    |X-Y|^(-4)=R^(-4)(1+h)^(-2),
    h=(-2X.Y+|X|^2)/R^2.

The sum of absolute values of the monomials in h is bounded by 2|X|/R+|X|^2/R^2<9/16. Thus the power series (1+h)^(-2)=sum_{m>=0}(-1)^m(m+1)h^m converges absolutely and uniformly there, including after expansion into coordinate monomials on any smaller ball. Multiplication by R^2-|X|^2 and integration against the continuous boundary values preserve a locally convergent power series. Therefore V, and hence v at t=0, is real analytic. Translating the center gives this conclusion near every point.

If O is connected and such a field, or one fixed real or imaginary part, vanishes on a nonempty open subset, it vanishes throughout O. Indeed, the set where every derivative vanishes is nonempty, closed by continuity, and open by the convergent Taylor expansions. Connectedness finishes the argument. This supplies the interior continuation used in the phase and comparison drafts.

## A zero-far-field lemma without an external Rellich citation

Let w be C^2 on {|x|>R_0}, satisfy (Delta+k^2)w=0 there, and satisfy the uniform estimate w(x)=O(|x|^(-2)). Then w=0 on this exterior. The decay assumption is exactly what remains after subtracting two outgoing fields with equal far-field coefficients in the expansion specified below.

First let P_l be any homogeneous harmonic polynomial of degree l>=0 on R^3, and put Y_l=P_l restricted to S^2. The polar-coordinate Laplacian identity applied to r^lY_l gives

    Delta_(S^2)Y_l=-l(l+1)Y_l.

Define the scalar moment

    a_l(r)=integral_{S^2} w(r omega) conj(Y_l(omega)) d omega.

Twice differentiating in r and integrating the angular Laplacian by parts on the sphere gives

    a_l''+(2/r)a_l'+[k^2-l(l+1)/r^2]a_l=0.

This differentiation is justified by C^2 regularity on compact annuli. Uniform decay gives a_l=O(r^(-2)). Put b_l=r a_l and lambda_l=l(l+1). Then

    b_l''+k^2 b_l=(lambda_l/r^2)b_l,
    b_l=O(r^(-1)),     b_l''=O(r^(-1)).

Taylor's integral identity on [r,r+1],

    b_l(r+1)-b_l(r)=b_l'(r)+integral_r^(r+1)(r+1-t)b_l''(t)dt,

shows b_l'=O(r^(-1)). Hence the nonnegative energy

    F_l(r)=|b_l'(r)|^2+k^2|b_l(r)|^2

tends to zero. Differentiating and using 2|b_l'||b_l|<=F_l/k yields

    |F_l'(r)| <= [lambda_l/(k r^2)] F_l(r).

For any R>r>R_0 this implies

    F_l(R) >= F_l(r) exp[-(lambda_l/k) integral_r^R t^(-2)dt].

For example, multiply the differential inequality F_l'+[lambda_l/(k r^2)]F_l>=0 by its positive integrating factor. Letting R tend to infinity forces F_l(r)=0. Thus every moment a_l(r) is zero, for every harmonic homogeneous polynomial P_l.

We now justify completeness without appealing to an unexamined spherical-harmonic theorem. Any homogeneous polynomial P of degree l is a sum of terms |x|^(2j)H_(l-2j) with H_(l-2j) harmonic and homogeneous. To verify this, form

    H=sum_{j=0}^{floor(l/2)} c_j |x|^(2j) Delta^j P,
    c_0=1,
    c_(j+1)=-c_j/[2(j+1)(2l-2j-1)].

Direct differentiation, using that Delta^j P has degree l-2j, gives

    Delta(|x|^(2j)Delta^j P)
       =2j(2l-2j+1)|x|^(2j-2)Delta^j P
        +|x|^(2j)Delta^(j+1)P.

The recurrence cancels consecutive terms, and the final iterated Laplacian is zero by degree, so H is harmonic. The difference P-H is divisible by |x|^2. Repeating this construction on the lower-degree quotient proves the decomposition by induction. On S^2 the powers |x|^(2j) equal one. It follows that the integral of w(r omega) against every polynomial in omega is zero.

For a direct density argument, for each eta in S^2 define the polynomial kernel

    K_N(omega,eta)=[(N+1)/(4pi)] [(1+omega.eta)/2]^N,
    N=1,2,... .

It is nonnegative and integrates to one, as is seen by integrating 2pi integral_{-1}^1 ((1+t)/2)^N dt. If |omega-eta|>=delta>0, the bracket is at most 1-delta^2/4. Thus the mass outside that cap is at most (N+1)(1-delta^2/4)^N, which tends to zero for 0<delta<2. Uniform continuity on the sphere proves that integration against K_N tends to the value at eta for every continuous function. Each integral against w(r omega) is zero by the polynomial-moment conclusion. Therefore w(r eta)=0 for every eta and r>R_0, proving the lemma.

## Applying the lemma to the original data

Use the usual far-field expansion convention in three dimensions:

    s_j(r omega)=exp(i k r) U_j^infinity(omega;k,d)/r+O(r^(-2)),

uniformly for omega in S^2. This is the precise asymptotic interpretation used here for the problem's complete complex far field. Equality of these coefficients, with the same prescribed incident plane wave, implies w=U_1-U_2=s_1-s_2=O(r^(-2)) outside a ball containing both obstacles. The proved-in-draft zero-far-field lemma gives w=0 there. Interior real analyticity and connectedness of H, the unbounded common exterior, give U_1=U_2 on H. The same expansion also gives s_j=O(r^(-1)), as used in the transverse-sequence argument.

## Precisely what is still conditional

The draft above proves the far-field-to-common-field implication from the displayed expansion, and interior analyticity from the C^2 Helmholtz equation. It does not supply a general existence/boundary-regularity theory for the original scattering solution, or derive the far-field expansion from the Sommerfeld condition alone. When U_D is understood in the usual classical smooth-obstacle sense with this far-field convention, those are analytical setup properties. If only a weak solution and the radiation condition are given, the exact additional statements needed are:

* the solution is continuous on cl(G_D), has zero pointwise values on all of boundary(D), and has finite H^1 norm on each bounded truncation G_D intersect B_R;
* its scattered part has the uniform far-field expansion displayed above.

Those setup statements remain explicitly unproved in this package. They are not claimed as accepted facts, are not inferred from snippets, and cannot be suppressed if an unconditional submission is attempted. Even after supplying them, the substantial unresolved arrow is still exclusion of the required phase periods in actual comparison chambers. The cutoff and all supporting arguments also remain unverified because no fact submission returned a verdict.
