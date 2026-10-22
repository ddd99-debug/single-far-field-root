# Simple-twist-zero residue exclusion for an actual exposed orthogonal pair

Author stage11b. Execution backend PHAROS. Status AUTHOR_UNVERIFIED.
Classification SCOPED_PAIR_EXCLUSION candidate. No native submission.

Fix a real number k>0 and a unit vector d in R^3 before choosing two
obstacles, and keep p(x)=exp(ik d dot x), with coefficient one. For j=1,2
let D_j be a nonempty bounded open subset of R^3 whose material is path
connected, whose complete boundary Gamma_j is connected, compact, smoothly
one-sided embedded and C-infinity, and whose own exterior
G_j=R^3 minus closure(D_j) is connected. Let U_j=p+s_j be its actual
sound-soft Helmholtz field in all of G_j, locally H^1 up to its wall,
with zero trace on all of
Gamma_j and outgoing scattered field s_j. Use the normalization

    s_j(R omega)=exp(ikR)F_j(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose there is
a smooth embedded closed curve gamma in Gamma_1 intersect Gamma_2
intersect boundary(E) with nu_1 dot nu_2=0, where nu_j points from D_j
into its own exterior. Give gamma its arclength parameter s of period
L>0 and orientation T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1,
and define smooth real periodic x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

Here x,y are curvature components, not spatial coordinates. In the tube
Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the original walls as

    Gamma_1: (X,Y)=(t,f_1(s,t)),
    Gamma_2: (X,Y)=(-f_2(s,t),t),
    f_1=a t^2+b t^3+c t^4+d_1 t^5+O(t^6),
    f_2=e t^2+f t^3+g t^4+d_2 t^5+O(t^6).

All these coefficients are real smooth periodic functions and include
their Taylor factorial denominators; d_1,d_2 are wall coefficients,
not obstacles. Every higher original wall coefficient is retained.
Primes mean derivatives in s. Define

    delta=b+f, v=(f-b)/2, K=x^2+y^2, V0=k^2+K/4,
    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Assume there is a point s0 on the curve such that

    tau(s0)=0, tau'(s0)!=0,
    delta(s0)/tau'(s0)=-p_odd/2,

where p_odd is a positive odd integer. There is **no restriction on the
twist away from a sufficiently small neighborhood of s0**. In particular
other simple zeros, multiple zeros, flat zeros, and zero arcs are not
silently ruled out; they simply do not enter this local hypothesis.

Take a coordinate t=s-s0 on an arc containing no other twist zero and set

    mu=(delta+(p_odd/2)tau')/tau,
    M(s)=integral_(s0)^s mu(u) du,
    w0=tau^(-p_odd) exp(2M).

The function mu is extended smoothly to s0 by removable division. The
weight w0 is a real signed Laurent-smooth function on the punctured arc,
with a pole of order p_odd; integer powers keep both sides consistent.
Changing the primitive's additive constant multiplies w0 by a positive
constant and does not affect the vanishing tests below.

On the punctured arc define the following geometric functions:

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
           +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2 xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

For a function H on the punctured arc for which t^q H extends smoothly,
q a positive integer, define its real Laurent residue by

    Res_(s0) H = [d^(q-1)/dt^(q-1)(t^q H)]_(t=0)/(q-1)!.

This definition is independent of any larger admissible q. It means the
coefficient of t^(-1) in a finite Taylor expansion, and uses no complex
analytic extension. In the next definitions q=p_odd+3 is admissible:

    Jloc=Res_(s0) [(w0/tau)(d_1-d_2+B)],
    Rloc=Res_(s0) [(w0/tau)R].

**Candidate theorem.** If F_1=F_2 on the whole sphere, then

    Jloc=0 and Rloc=0.

Consequently (Jloc,Rloc)!=(0,0) excludes equality of the complete far
fields of the stated original pair.

More precisely, for every nonzero real projection of the hypothetical
common field, let n be its first transverse degree as a section over a
sufficiently small connected arc about s0. Then n is positive and even.
Its leading amplitude is a nonzero real multiple of

    H_n^lead(s)=tau(s)^alpha_n exp(-(n+1)M(s)),
    alpha_n=[p_odd(n+1)-1]/2,

and its full first inhomogeneous successor requires

    Jloc+2Rloc/[(n+1)(n+3)]=0.

The complete successor's arbitrary smooth homogeneous constant remains
present locally on this arc whenever the compatibility holds; other
curve points and periodicity may subsequently restrict that constant.
The actual two-dimensional
space span_R{Re U_1,Im U_1} supplies two different such local origins
after a real constant elimination, using finite-order injectivity.

This statement asserts a conditional exclusion, with no claim that every
original pair has this residue ratio or satisfies the nondegeneracy.
It does not exclude zeros whose ratio is a negative half of an odd/odd
rational with denominator greater than one, or the simultaneous-zero
residue case. It supplies no general N, X, CB, or SC uniqueness theorem,
no extension of a PDE into material, no equality in hidden common fluid,
and no physical realization of prescribed geometric coefficients.
