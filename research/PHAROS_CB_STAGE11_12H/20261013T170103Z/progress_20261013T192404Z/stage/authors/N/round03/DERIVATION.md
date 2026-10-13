# Full shell kernel and the retained common-column response

Stage11 N, controlled round03. Execution backend PHAROS.
AUTHOR_UNVERIFIED: this whole derivation has not been submitted or accepted.
No statement below is a new fact-graph predecessor.

## 1. Fixed geometry, spaces, and conventions

Fix k>0 and d in S^2 before the two original obstacles. Let D_- and D_+
be the complete original smooth CB obstacles with closure(D_-) compactly
contained in D_+, and put Omega=D_+ minus closure(D_-). The materials,
complete boundaries Gamma_j, and own exteriors G_j are connected. No
interior or shell resonance is excluded. The only measured incidence is
p(x)=exp(ik d.x), with coefficient one. The outgoing total fields U_j=p+s_j
vanish on their entire own boundaries, and their complete FF4 columns
are assumed equal to F. FF4 means s_j(R theta)=exp(ikR)F(theta)/(4pi R)
+O(R^-2). The normal nu_j points out of material. The shell normal is
-nu_- on Gamma_- and nu_+ on Gamma_+.

Rellich uniqueness and connected continuation on G_+ identify U_- and
U_+ there. Consequently U=U_- has zero trace on both shell walls and is
smooth up to them. Let q=partial_nu- U, r=partial_nu+ U. The full complex
shell eigenspace and its complete outer conormal image are

    E={e in H_0^1(Omega;C): (Delta+k^2)e=0},
    N={r_e=partial_nu+ e: e in E}.

For each e, also write q_e=partial_nu- e. All these eigenfields and
conormals are smooth by homogeneous smooth-boundary regularity. E has
finite complex dimension m: an infinite orthonormal eigenfamily would
have bounded H_0^1 norm from its fixed Dirichlet energy k^2, contradicting
compactness into L^2 on the bounded smooth shell. All multiplicities are
included. Complex conjugation preserves E and N.

Use all operator conventions of accepted fact **2abf707933a28273**.
In particular X_j=H^(-1/2)(Gamma_j), Y_j=H^(1/2)(Gamma_j), pairings are
linear first, J=Lambda_(+,i), X=X_+, and

    (rho,sigma)_J=<rho,J sigma>, T=G_+J, T*=G_+^dagger,
    A_+=J^(-1)Lambda_+^dagger,
    B=J^(-1)(Lambda_+^dagger-P Lambda_-^dagger P^dagger),
    Delta=F_-−F_+=T B T*, alpha=k/(8pi^2), S_j=I+i alpha F_j.

Here F_j is the FULL mathematical far-field operator, never extra
measured data; G_j is the full outgoing Dirichlet-to-FF4 map, and
P=P^+ transfers outgoing inner Dirichlet data to Gamma_+. J is the
imaginary-frequency isomorphism; there is no real-frequency layer
inverse. The complete physical normals q,r must not be identified with
the accepted vector q_d=T*delta_d.

To avoid the layer/scattering collision, write mathscr S_j^+ for the
outgoing volume single layer with Phi^+(z)=exp(ik|z|)/(4pi|z|), and
mathscr S_j^- for the incoming one with Phi^-=conjugate(Phi^+).
Their boundary traces are Lambda_j and Lambda_j^dagger, respectively.
Let N_j^+ and N_j^- denote outgoing/incoming exterior DtN maps with
material-outward normals. Incoming solvability follows by conjugating
outgoing solvability. P^- is the incoming separated-wall transfer.

The Herglotz map is H g(x)=integral_S2 exp(ik theta.x)g(theta)dS_theta,
also defined for angular distributions by distributional pairing with
the smooth exponential. C g(theta)=conjugate(g(-theta)) is antilinear;
H Cg=conjugate(Hg). All angular operators here retain every spherical
mode and all real-frequency kernels.

## 2. A complete kernel identification

The new finite-shell relation to be checked in this whole manuscript is

    ker_X B*=N,                 dim_C ker B*=m.              (2.1)

The adjoint uses the J inner product. In these conventions

    B*=J^(-1)(Lambda_+−P Lambda_- P^dagger).                 (2.2)

This follows by placing J B between the dual pairing, reversing the
three factors, and using the outgoing/incoming conjugate kernels.

### 2.1 Every complete shell conormal belongs to ker B*

Take e in E and let v_f be the outgoing inner-exterior solution with
arbitrary complete trace f in Y_-. Green's second identity in Omega,
with e and conjugate(v_f), has no terms containing a trace of e:

    <r_e,Pf>_+−<q_e,f>_-=0.

Therefore

    P^dagger r_e=q_e.                                       (2.3)

The full shell Green representation, including both walls with their
correct normals, is

    e=mathscr S_+^+r_e−mathscr S_-^+q_e in Omega;
    0=mathscr S_+^+r_e−mathscr S_-^+q_e in D_- and G_+.
                                                               (2.4)

One can verify (2.4) distributionally: extend e by zero; its source is
q_e delta_Gamma-−r_e delta_Gamma+, and (Delta+k^2)Phi^+=−delta.
The difference between that zero extension and the displayed potential
is an entire outgoing homogeneous field, hence zero. This reasoning
includes the complete resonant eigenspace rather than inverting it.
Taking the outer trace in (2.4), and propagating the outgoing inner
single layer by P, gives

    Lambda_+ r_e=P Lambda_- q_e=P Lambda_-P^dagger r_e.

Equations (2.2) and (2.3) prove N subset ker B*.

### 2.2 No additional kernel vectors are hidden

Take rho in X with B*rho=0, put sigma=P^dagger rho, and set

    w=mathscr S_+^+rho−mathscr S_-^+sigma.

Equation (2.2) makes its outer trace zero. Outgoing uniqueness yields
w=0 on all G_+. Let t denote its common trace on Gamma_-, a its normal
derivative there from Omega, and b its derivative there from D_-.
The distributional equation of each layer is its negative surface
source. Integrating that equation across a collar, with the common
H^1 trace retained, gives its normal jump. For these two layers this is

    partial_nu+ w|Omega=rho,      a−b=sigma.                (2.5)

These equalities are weak conormal equalities, valid already for rho
in H^(-1/2). Green's identity with the same v_f as above gives

    <rho,Pf>−<a,f>+<t,N_-^+ f>=0.                          (2.6)

The last pairing is understood by Sobolev duality in its displayed
order. The identity defining sigma reduces (2.6) to

    b=(N_-^+)^dagger t=N_-^- t.                            (2.7)

Here the outgoing DtN adjoint really is incoming, with no minus sign.
To verify it, apply exterior Green to an incoming solution with trace t
and the conjugate of an outgoing solution with trace f. Both radial
factors in their bilinear Wronskian are incoming; their leading terms
cancel, and the sphere term tends to zero. The material-outward inner
normal then gives <N_-^- t,f>=<t,N_-^+ f>.

Glue w on D_- to the incoming exterior solution with boundary datum t.
Their values agree, and (2.7) matches their material-normal derivatives.
The resulting global H^1_loc field solves homogeneous Helmholtz in the
distribution sense; the possible interface delta term is exactly the
normal difference, which is zero. It is incoming at infinity. Its
complex conjugate is entire and outgoing, hence zero. Thus t=0,
w=0 in D_-, and b=0. The shell restriction e=w|Omega has zero trace on
both walls and belongs to E. Equation (2.5) gives r_e=rho. This proves
the reverse inclusion in (2.1), with every real-frequency mode retained.

The map e to r_e is injective without discarding any component: if
r_e=0, (2.3) gives q_e=0, and the full representation (2.4) gives e=0.
It is onto N by definition. This finishes both assertions in (2.1).

## 3. The incoming source of a mathematical incident field

For g in L^2(S^2), and also for the angular distributions used below,
the exact incoming normal source is

    eta_j[g]=G_j^dagger g=(partial_nu_j−N_j^-)Hg.           (3.1)

This is stronger than just Lambda_j^dagger eta_j[g]=H_j g;
that boundary equation alone would not identify a source at resonance.
For a direct proof, the outgoing representation
v_f=mathscr D_j^+ f−mathscr S_j^+N_j^+ f gives

    (G_j f)(theta)=integral_Gamma_j
      [f partial_nu exp(-ik theta.y)−(N_j^+f)exp(-ik theta.y)]dS.

Pair against g, conjugate in the second slot, interchange the smooth
angular and boundary pairings, and use the DtN adjoint identity proved
in (2.7). The result is

    (g,G_j f)=<(partial_nu−N_j^-)Hg,f>,

which proves (3.1) by the defining adjoint. Smooth cap approximation or
the smooth kernel extension in accepted 2abf justifies the same step at
delta_d. No inverse of Lambda_j or Lambda_j^dagger was used.

The corresponding outgoing source is

    q_j[g]=(partial_nu_j−N_j^+)Hg.                           (3.2)

In particular physical q_-[delta_d]=q and q_+[delta_d]=r, while
eta_+[delta_d]=q_d is the different source in accepted 2abf.

## 4. Actual-column transfer: the opposite radiation term is explicit

Let a=H F and beta=16pi^2/k=2/alpha. For the actual physical sources,

    F(theta)=−integral_Gamma_j exp(-ik theta.y)q_j(y)dS_y.

The exact sphere integral is integral_S2 exp(ik theta.z)dS_theta
=4pi sin(k|z|)/(k|z|). Consequently, on the whole R^3,

    a=−beta Im_kernel(mathscr S_j^+)q_j
     =−(mathscr S_j^+−mathscr S_j^-)q_j/(i alpha).          (4.1)

Im_kernel means the sine kernel, not the imaginary part of a complex
field with complex density. In particular the same density q_j occurs
in both layers. The entire sine kernel has its removable value at z=0.
Equation (4.1), already exposed in A02 COMMUTATOR_DEBT, is reconstructed
only to fix this interface; it is not the claimed new result here.

Put b=p+i alpha a. The original full single-layer representation gives,
in each actual own fluid,

    U_j=p−mathscr S_j^+q_j=b−mathscr S_j^-q_j.               (4.2)

Thus U_j is also the incoming response to the different entire incident
b. This is a mathematical rewriting of the SAME original source, not
another measured incidence. Its two zero walls imply

    P^+p_-=p_+,                   P^-b_-=b_+.

Define c_a=a_+−P^+a_-. Subtracting exactly gives

    i alpha c_a=(P^-−P^+)b_-.                              (4.3)

The plus and minus transfers on the right are different. Equality of
the original outgoing column does not equate them. Applying (3.1) to
(4.2) also gives, on each complete wall,

    G_j^dagger F=(q_j−eta_j[delta_d])/(i alpha).             (4.4)

For any incident H g, the difference of the two outgoing scattered
fields has outer trace H_+g−P H_-g, and its far field is G_+ of that
trace. The accepted factorization agrees exactly because

    H_+−P H_-=(Lambda_+^dagger−P Lambda_-^dagger P^dagger)T*
             =J B T*.

For g=F, (4.3), (4.4), and accepted Bq_d=0 therefore give

    Delta F=G_+c_a=T B(T*F)=T B r/(i alpha),
    c_a=J B r/(i alpha),
    B(T*F)=B r/(i alpha),             r in ker B*=N.        (4.5)

This locates the new source in a finite FULL shell conormal space on
which B need not vanish. It does not put r in ker B. The target source
has not been replaced by the old Bq_d=0.

The complete outgoing response requested in the assignment remains

    q_j[F]=(partial_nu_j−N_j^+)a
       =−beta(partial_nu_j−N_j^+)Im_kernel(mathscr S_j^+)q_j.
                                                               (4.6)

Equations (4.4) and (4.6) are different: (4.4) is incoming. Interchanging
them would erase the very response being tested. All original wall,
incoming, outgoing, and resonant contributions are present.

## 5. The corrected kernel and its full shell dimension

For completeness the finite-dimensional identification can be carried
through the exact accepted scattering correction. Define on X

    M=I−i alpha T*T A_+.

Both M and M*=I+i alpha A_+*T*T are boundedly invertible. Indeed
I−i alpha T A_+T*=S_+ is unitary. The elementary identity
(I−UV)^(-1)=I+U(I−VU)^(-1)V, with
U=i alpha T*, V=T A_+, proves invertibility of M. Multiplication
verifies this identity directly; no compact-spectrum exclusion enters.

The accepted corrected middle factor is B_c=M*B. The full optical
identities for C=S_+*Delta=T B_c T* imply

    B_c−B_c*=i alpha B_c* T*T B_c
             =i alpha B_c T*T B_c*.                        (5.1)

To remove the outer T and T* here, note that T is injective and has
dense range (J is onto and G_+ has dense range). Thus range T* is dense
in X; equality after sandwiching by T,T* yields equality first on a
dense subspace and then everywhere. The two optical identities follow
from the unitarity of S_+*S_-; both orders are retained.

If B_c x=0 the first equality in (5.1) gives B_c*x=0. The second proves
the converse. Therefore

    ker B_c=ker B_c*,
    M(ker B)=ker B*=N,
    dim_C ker B=m.                                         (5.2)

The actual incoming-source vector obeys

    F=−T A_+q_d,
    r=q_d+i alpha T*F=M q_d.                               (5.3)

So the full source relation in (4.5) is compatible with the accepted
source-sensitive exceptional space: q_d stays in the complete zero
space of Q_c, and M carries it to the physical shell conormal r.
Neither zero space has been deleted or declared positive.

## 6. Status of the desired implication

The exact original-pair chain now has the following form:

    original equal plane column
      -> q_d in ker B, r=Mq_d in N=ker B*,
         Delta F=T B r/(i alpha)
         =G_+(P^-−P^+)(p+i alpha H F)|Gamma_-/(i alpha)
      -> [UNPAID: a further restriction contradicting this value].

The finite-shell identification (2.1) and source formulas (4.5),(5.3)
are a new complete comparison of the assigned operators. They do not
show that the displayed commutator is zero. They do not show that a
nonzero commutator excludes the original equal column. A calculation
which applies ker B*=N as if it were ker B makes precisely that error.
The following sections test the actual retained source rather than
repeat the sine-kernel formula or the old coercive projection.

## 7. The complete outgoing response and its radiation pairing

Let v=U_-[a] for the mathematical incident a=HF, let c=c_a, and let w_c
be the outgoing outer-exterior solution with trace c. On G_+ one has

    U_-[a]−U_+[a]=w_c,
    F_(w_c)=Delta F,
    partial_nu+ v=r_a+N_+^+c,
    r_a=q_+[F]=(partial_nu+−N_+^+)a.                        (7.1)

On the inner wall v has zero trace and conormal q_a=q_-[F]. The exact
shell Green representation, including the nonzero outer trace, is

    v=mathscr S_+^+(r_a+N_+^+c)−mathscr D_+^+c
                              −mathscr S_-^+q_a in Omega. (7.2)

The double layer mathscr D_+^+ has kernel partial_nu_y Phi^+(x−y).
No part of the response N_+^+c or the double-layer term may be dropped.
For every e in the FULL E, Green with v and conjugate(e) gives

    integral_Gamma+ c conjugate(r_e)=0.                   (7.3)

The inner term is zero because v and e both have zero inner trace.
Equation (7.3) agrees exactly with c=J B(T*F) and ker B*=N. It neither
forces c=0 nor replaces r_a by a conormal in N: v itself has outer trace
c and is not a Dirichlet shell eigenfield unless c vanishes.

With gamma=k/(16pi^2)=alpha/2, the outgoing exterior energy identity and
the imaginary part of the shell energy identity give, respectively,

    gamma ||Delta F||_2^2=Im integral_Gamma+ conjugate(c)N_+^+c,
    0=Im integral_Gamma+ conjugate(c)(r_a+N_+^+c).

Consequently the complete response pairing is

    gamma ||Delta F||_2^2
                 =−Im integral_Gamma+ conjugate(c)r_a.     (7.4)

The old conormal r has zero pairing with c by (7.3), but the new r_a
in (7.4) is not r. This is the specific retained source tested here.

It can be expressed without a new inverse. Polarization of the full
outgoing flux identity gives the DtN operator identity

    N_j^+−N_j^-=i alpha G_j^dagger G_j.                    (7.5)

Indeed N_j^-= (N_j^+)^dagger by (2.7), and the diagonal imaginary form
of N_j^+ is gamma||G_j f||^2 for every complete datum f. Polarization
identifies its Hermitian imaginary part as gamma G_j^dagger G_j.
For arbitrary g, G_jH_jg=−F_jg by outgoing uniqueness. Equations
(3.1),(3.2),(7.5) therefore yield the FULL source-response law

    q_j[g]=G_j^dagger(g+i alpha F_jg)=G_j^dagger S_jg.      (7.6)

For the actual next incident density F this reads

    r_a=T*F+i alpha T*F_+F.                                (7.7)

Thus a genuine repeated response T*F_+F remains. Substitution into
(7.4) gives

    gamma ||Delta F||^2
          =−Im(S_+F,Delta F)
          =Im(Delta F,S_+F).                              (7.8)

This is exactly the full two-unitary flux balance for the input F:
expand ||S_-F||^2=||S_+F+i alpha Delta F||^2=||F||^2, with the inner
product linear first. Its positive term is paid by (7.7); it is not a
new opposite inequality. Replacing r_a by the old r would manufacture
zero on the right of (7.4) and a false automatic commutation argument.

This second direct attempt has therefore located, rather than removed,
the remaining source: either (P^-−P^+)b_- in (4.3), or equivalently the
complete repeated outgoing response in (7.7). No incoming term or
resonant normal trace was discarded to obtain (7.8).

## 8. A finite-shell restriction on common regular input

Let K_dist={g in distributions on S^2: Delta g=0} and
K_2=K_dist intersect L^2(S^2). These are mathematical comparison spaces,
not extra observed incidences. The maps are defined on distributions
by their smooth full angular kernels. There is an injective linear map

    K_dist -> E,              g -> U_-[Hg]|Omega.          (8.1)

For membership, equality of the full outgoing columns Delta g=0 gives
equality on G_+ and zero outer trace, while the original inner boundary
condition gives zero inner trace. For injectivity, zero shell field
continues through the connected own G_- to zero. Thus Hg=−s_-[g] on
that exterior. The entire field Hg is then outgoing and is zero by
entire outgoing uniqueness. Finally H is injective on angular
distributions: all derivatives at x=0 give all polynomial moments;
restriction of homogeneous harmonic polynomials includes every
spherical harmonic; the rapidly convergent spherical-harmonic series
of a smooth test converges in C^infinity, so a distribution annihilating
every such harmonic annihilates all smooth tests.

There is an exact antilinear involution on the common space:

    Theta g=C S_+g=Cg−i alpha C F_+g,
    U_j[H Theta g]=conjugate(U_j[Hg]),       g in K_dist.   (8.2)

To derive it, repeat (4.1),(4.2) for the complete outgoing source of Hg
and conjugate the incoming representation. Its scattered term becomes
outgoing and the boundary remains zero. Outgoing uniqueness identifies
that conjugated field with the stated response. For common g the two
far fields F_jg agree, so the same Theta works for both walls. Applying
conjugation twice and (8.1)'s injectivity proves Theta^2=I on K_dist.
Since all F_jg are smooth, Theta also preserves K_2.

For the prescribed input, the two common distributions are exactly

    delta_d,
    Theta delta_d=alpha_sharp
                 =delta_-d−i alpha conjugate(F(-.)).       (8.3)

They are independent modulo L^2: a linear combination belonging to
L^2 would have to cancel its point masses at the two distinct points
d and -d, so both coefficients are zero. Therefore (8.1) yields

    dim_C K_2 + 2 <= dim_C K_dist <= m.                    (8.4)

This keeps, rather than deletes, the full regular kernel. It is a
necessary finite-shell constraint for the SAME original nonsymmetric
pair. It adds no matching column at -d: alpha_sharp includes its smooth
correction, and delta_-d alone is not asserted to lie in K_dist.

The actual F is smooth and nonzero. Nonzero follows because F=0 would
make the original scattered field zero by Rellich and then require the
nowhere-zero p to vanish on the complete original wall. Consequently

    m=2  => Delta F !=0;
    Delta F=0 => m>=3 and 0!=F in K_2.                     (8.5)

This is a necessary restriction, not a pair exclusion. The same
regular-kernel reasoning was already exposed for A's dimension-two
source consumer; the new point here is its exact N/full-shell interface
and the separate source identity (4.5), not a claim of rediscovering
that elementary consumer. No m=2 assumption is imposed on general N.

More generally, for any explicitly computed sequence of regular sources
g_1,...,g_t with Delta g_l=0, their span has dimension at most m−2.
Applying this to g_l=F_+^l delta_d is conditional on EACH new zero
Delta g_l being proved. No recurrence or invariant cyclic space is
deduced from the old zero Delta delta_d=0 or from one commutator.

## 9. Minimal logical test of the proposed cancellation

The accepted 2abf proof itself contains a two-dimensional unitary and
reciprocal matrix test. Reuse it only to test the algebraic implication,
not as geometry, an obstacle, or a physical counterpair. For alpha>0,

    S_+=[[0,1],[1,0]],        S_-=[[0,-1],[1,0]],
    F_j=(S_j−I)/(i alpha),   Delta=F_-−F_+,
    z=(1,0),                F=F_+z=F_-z=(i/alpha)(1,-1).

Then Delta z=0 whereas Delta F=(2/alpha^2)(1,0) is nonzero. With
T=J=I, A_+=−F_+, B=Delta and M=S_+, the corresponding q_d=z and
r=M z=(0,1) satisfy

    Bq_d=0,                 B*r=0,
    r=q_d+i alpha F,        B F=B r/(i alpha)!=0.

This is a direct check that the preserved kernel/source identities and
individual unitarity do not algebraically give Br=0. The matrix has no
claim to satisfy the full shell or original-plane hypotheses, including
(8.4). It refutes only the algebraic shortcut. This controlled logical
check does not reopen any closed physical counterexample route.

## 10. Exact outcome and first unpaid arrow

Two direct attempts at cancelling the ACTUAL correlated source have
been carried through:

1. Complete incoming/outgoing transfer and the full B/B* kernels produce
   (4.5) and (5.3). The first missing condition is Br=0 (or another
   contradictory constraint); membership r in ker B* supplies no such
   condition. The complete shell dimension is known exactly for both
   middle kernels, but the two subspaces need not be identified.
2. Full Green/radiation comparison of the new outgoing field gives
   (7.4) and retains r_a=T*F+i alpha T*F_+F. Its complete reduction is
   the compatible two-unitary flux identity (7.8), not a negative upper
   bound on the radiation. The source response cannot be replaced by r.

Classification: NEW_IDENTITY and NECESSARY_CONSTRAINT; no
SCOPED_PAIR_EXCLUSION and no GENERAL_N_PROOF_CANDIDATE. The main
deliverable of this draft is the complete finite-shell kernel/source
interface, including both inclusions in (2.1), the incoming source
identity without real-layer inversion, and the fully retained next
response. General N and general CB uniqueness remain OPEN.

The useful remaining target is an estimate or exact relation for
B restricted to the particular conormal r=M q_d that uses more than
the shell-kernel membership and the unitary flux law. Equivalently it
must control (P^-−P^+)(p+i alpha HF)|Gamma_- while retaining its entire
new outgoing response. A new bound on m or on K_2 would give a scoped
consumer, but neither finite dimensionality alone nor (8.4) rules out
the original pair. No assumption about them is being silently added.
