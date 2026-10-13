# Complete finite-shell kernel and actual-source interface

Stage11 N04. Execution backend PHAROS. AUTHOR_UNVERIFIED.
One complete candidate statement and proof. No fact_submit is authorized
or performed. This freezes the N03 interface; it does not claim a second
discovery of the overlapping Main11/Main12 mechanism.

## Statement

Fix k>0 and d in S² before choosing two nonempty bounded open subsets
D_-,D_+ of R³ with closure(D_-) compactly contained in D_+. Assume each
material is path connected, its complete boundary Gamma_j is smooth,
embedded, one-sided and connected, and its own complete exterior
G_j=R³\closure(D_j) is connected. Set Omega=D_+\closure(D_-).
No assertion that a shell component meets a selected wall is assumed;
all components are included in every volume and wall integral below.
Put L=Delta+k², p(x)=exp(ikd.x), and let nu_j point out of material D_j.
The shell-outward normal is -nu_- on Gamma_- and nu_+ on Gamma_+.

Define the full complex eigenspace and its complete outer conormal image

    E={e in H¹_0(Omega;C): Le=0 weakly},   m=dim_C E,
    q_e=partial_nu- e,   r_e=partial_nu+ e,   N={r_e:e in E}.

Every eigenspace multiplicity is retained. Write S_j^± for volume
single layers with kernels Phi^±(z)=exp(±ik|z|)/(4pi|z|); their complete
boundary traces are Lambda_j and Lambda_j^dagger. These layers are
different from the scattering operators denoted mathcal S_j below.
For f in Y_j=H^(1/2)(Gamma_j), let w_j^±[f] be the outgoing/incoming
exterior Dirichlet solution, let N_j^±f=partial_nu_j w_j^±[f], and let
G_jf be the FF4 far field of w_j^+[f]:

    w_j^+[f](R theta)=exp(ikR)(G_jf)(theta)/(4pi R)+O(R^-2).

Here X_j=H^(-1/2)(Gamma_j), and the dual pairing <rho,f>_j extends
integral_Gamma_j rho conjugate(f), linear in its first argument.
Use dual adjoints, denoted dagger, with precisely that convention.
Let P^±f=w_-^±[f]|Gamma_+, P=P^+, J=Lambda_(+,i), where the kernel of
J is exp(-|x-y|)/(4pi|x-y|). On X=X_+ use (rho,sigma)_J=<rho,J sigma>.
Only J is inverted among boundary layer operators. Hilbert adjoints in
X or angular L² are denoted *.

For g in L²(S²), define Hg(x)=integral_S² exp(ik theta.x)g(theta)dS.
The same definition, and all smooth angular kernels below, extend to
distributions g on S² by their distributional action. Let U_j[g]=Hg+s_j[g]
be the complete sound-soft field, with s_j[g] outgoing and U_j[g]=0 on
the whole Gamma_j. The far-field operator is mathcal F_jg=FF4(s_j[g]).
Define H_jg=Hg|Gamma_j, alpha=k/(8pi²), gamma=alpha/2, and

    T=G_+J,                  A=J^(-1)Lambda_+^dagger,
    B=J^(-1)(Lambda_+^dagger-P Lambda_-^dagger P^dagger),
    Delta=mathcal F_--mathcal F_+,  mathcal S_j=I+i alpha mathcal F_j,
    M=I-i alpha T*T A,      B_c=M*B.

The angular operators represent mathematical responses, not additional
measured columns. The carrying established input is fact
**2abf707933a28273**, at the exact scopes itemized in the proof.

The following conclusions are proposed as one integrated proposition.

1. **Complete shell kernel.** The maps e↦r_e and

       rho↦(S_+^+rho-S_-^+P^dagger rho)|Omega

   are inverse linear isomorphisms E↔ker_X B*. In particular

       ker B*=N,    dim_C ker B*=m,    P^dagger r_e=q_e.

   Every kernel density is smooth. On the whole space away from its
   walls, the full representation is

       1_Omega e=S_+^+r_e-S_-^+q_e.                         (S1)

   The right side vanishes throughout D_- and G_+. This is an equality
   of layers and the zero extension, not material continuation of a
   physical exterior field. The inverse construction retains an
   interior real-frequency Dirichlet mode until its complete Neumann
   trace is shown to vanish.

2. **Incoming and outgoing sources, with full conormals.** For every
   angular distribution g, the actual sources are

       eta_j[g]=G_j^dagger g=(partial_nu_j-N_j^-)Hg,
       q_j[g]=(partial_nu_j-N_j^+)Hg
             =G_j^dagger mathcal S_jg.                    (S2)

   In particular eta_j[g] is determined as the source, not merely as a
   solution of Lambda_j^dagger eta_j[g]=H_jg. At every real k,

       (N_j^+)^dagger=N_j^-,
       N_j^+-N_j^-=i alpha G_j^dagger G_j.                 (S3)

3. **Invertible kernel correction.** M and M* are invertible, and

       M(ker B)=ker B*=N,      dim_C ker B=m.               (S4)

   No assertion ker B=ker B* is made. The complete zero spaces are
   carried by M without a deleted resonance.

4. **Original common source and its next full response.** Suppose the
   sole prescribed plane has equal full columns
   F=mathcal F_-delta_d=mathcal F_+delta_d. Then its common shell field
   e=U_-[delta_d]|Omega is nonzero and belongs to E. Write
   q=q_e, r=r_e, z_d=T*delta_d, a=HF, b=p+i alpha a, and
   c=a|Gamma_+-P(a|Gamma_-). The incoming vector z_d differs from the
   physical outgoing outer conormal r. Precisely,

       z_d in ker B,  r=M z_d=z_d+i alpha T*F in N,
       T*F=(r-z_d)/(i alpha),    F!=0,    r!=z_d,
       i alpha c=(P^--P^+)b|Gamma_-,
       c=J B r/(i alpha),      Delta F=T B r/(i alpha).   (S5)

   The entire actual layer identities are

       U_j[delta_d]=p-S_j^+q_j[delta_d]
                  =b-S_j^-q_j[delta_d] in G_j,
       S_+^+r=p throughout the WHOLE D_+.                 (S6)

   For the next mathematical incident a=HF the outgoing source is

       r_a=q_+[F]=T*F+i alpha T*mathcal F_+F,
       q_a=q_-[F]=G_-^dagger(F+i alpha mathcal F_-F).       (S7)

   If v=U_-[F]|Omega, its full boundary data are v|Gamma_-=0,
   v|Gamma_+=c, partial_nu- v=q_a and
   partial_nu+ v=r_a+N_+^+c. With D_+^+ the volume double layer having
   kernel partial_nu_y Phi^+(x-y),

       v=S_+^+(r_a+N_+^+c)-D_+^+c-S_-^+q_a in Omega.
       integral_Gamma+ c conjugate(r_f)=0 for all f in E,
       gamma||Delta F||²=-Im integral_Gamma+ conjugate(c)r_a
                       =Im(Delta F,mathcal S_+F).          (S8)

   The final equality is exactly the unitary flux balance, not a new
   sign estimate. In particular r_a cannot be replaced by r.

5. **All common regular inputs retained.** Put

       K_dist={g in distributions(S²):Delta g=0},
       K_2=K_dist intersect L²(S²),
       Cg(theta)=conjugate(g(-theta)).

   The map g↦U_-[g]|Omega is injective from K_dist into E. On K_dist,
   Theta=C mathcal S_+ is an antilinear involution preserving K_2 and
   satisfying U_j[Theta g]=conjugate(U_j[g]). Under the matching-plane
   hypothesis its two singular common inputs are

       delta_d,   Theta delta_d=delta_-d-i alpha C F.

   They are linearly independent modulo L². Therefore

       dim_C K_2+2 <= dim_C K_dist <= m.                  (S9)

   Consequently m=2 implies Delta F!=0, and Delta F=0 implies m>=3.
   These are necessary constraints, not exclusions of the original pair.

No claim above proves general N, X, CB or SC uniqueness. In particular
(S5) does not supply Br=0, a second matched incident column, or a sign
on the complete correlated next source (S7).

## Proof

### 1. Exact carrying inputs and regularity

Fact 2abf707933a28273, statement part 1 and proof §§1–3, supplies the
complete exterior maps, J's positive isomorphism, G_j's injectivity and
dense range, the trace factorization H_j=Lambda_j^dagger G_j^dagger,
G_-=G_+P, T*=G_+^dagger,

    mathcal F_+=-T A T*,   Delta=T B T*,
    mathcal S_j unitary,   mathcal S_+*Delta=T B_c T*.

Its proof's analytic addendum A supplies the Sobolev layer maps, complete
outgoing solution/DtN bounds, representation w=D^+f-S^+N^+f, Rellich
uniqueness and entire outgoing uniqueness at EVERY real k. Addendum B
supplies weak conormal duality and homogeneous smooth-boundary
regularity; addendum D supplies smooth angular distributional extensions.
These scopes do not invert a real-frequency single layer. Incoming
existence and bounds follow by complex conjugation of these outgoing
statements, since k is real. We will derive all new identifications.

For e in E, homogeneous boundary regularity, iterated on the smooth
bounded shell, makes e smooth up to all walls. Integration against
conjugate(e) gives ||grad e||²=k²||e||². Complex conjugation preserves E.
Finite-dimensionality will follow below from the full kernel
identification and the accepted compact middle factor, without a
separate unproved assumption on the shell spectrum.

The sign of every jump can be derived distributionally. A single layer
u=S_j^+rho has Lu=-rho delta_Gamma_j and is locally H¹ with a common
trace. Its exterior-minus-interior normal derivative is -rho: integration
of Lu across a collar pairs exactly that derivative difference with a
smooth wall test. This proves the weak jump without assuming smooth
rho. Applied to a zero extension of e, the two shell normals give

    L(1_Omega e)=q_e delta_Gamma_--r_e delta_Gamma_+.

The right side of (S1) has the identical source. Their difference is an
entire outgoing homogeneous Helmholtz field and hence zero. This proves
(S1), including its values in every complementary component.

### 2. The forward kernel map and component-safe injectivity

For arbitrary complete inner trace f, take its outgoing solution w_-^+[f].
Apply Green's second identity in the ENTIRE shell to e and its conjugate.
Since e has zero trace on both walls, the result is

    <r_e,Pf>_+-<q_e,f>_-=0.

Hence P^dagger r_e=q_e. Initially one may take smooth f; the accepted
trace and exterior bounds extend the equation to Y_-.

The trace of S_-^+q_e on Gamma_+ is P Lambda_-q_e, by exterior
uniqueness. Taking the outer trace of (S1) therefore gives

    Lambda_+r_e=P Lambda_-P^dagger r_e.

Dual adjunction in the fixed J norm gives

    B*=J^(-1)(Lambda_+-P Lambda_-P^dagger).

Indeed (Bx,y)_J=<J^(-1)L_B x,Jy>=conjugate(<y,L_B x>), where
L_B=Lambda_+^dagger-P Lambda_-^dagger P^dagger. Dual adjunction gives
conjugate(<y,L_B x>)=<x,L_B^dagger y>, which is
(x,J^(-1)L_B^dagger y)_J. Reversing the three factors gives exactly
the displayed formula. Thus r_e is in ker B*.

If r_e=0, the preceding Green identity forces q_e=0. Formula (S1) then
makes the zero extension of e identically zero. This proves injectivity
on all of E, including every shell component; it makes no topological
shortcut asserting that each component touches Gamma_+.

### 3. Converse with weak jumps and the full interior mode

Let rho in X satisfy B*rho=0. Put sigma=P^dagger rho and

    w=S_+^+rho-S_-^+sigma.

The outer trace of w is zero, so exterior uniqueness gives w=0 on all
G_+. Its weak normal trace from the shell at Gamma_+ is consequently
rho. At Gamma_-, let t be its common trace, a its derivative from the
shell in direction nu_-, and b its derivative from the material.
The preceding jump calculation gives

    partial_nu+ w|Omega=rho,     a-b=sigma.                (P1)

All traces at this point have their Sobolev meanings; their smoothness
has not been assumed. Green in Omega against w_-^+[f] gives

    <rho,Pf>-<a,f>+<t,N_-^+f>=0.

The last expression denotes the trace/conormal pairing in its linear-
first extension. Since <rho,Pf>=<sigma,f>, equation (P1) yields

    b=(N_-^+)^dagger t.                                   (P2)

To identify this adjoint, take the incoming solution with trace t and
the conjugate of the outgoing solution with trace f. Green in the
truncated exterior has two incoming radial factors in its bilinear
Wronskian. Their leading terms cancel and the large-sphere term tends
to zero; the differentiated radiation expansions and continuous boundary
maps supplied in the accepted analytic addendum justify the passage
from smooth data to Sobolev data. The inner boundary normal is -nu_-.
Thus

    <N_-^-t,f>=<t,N_-^+f>,   (N_-^+)^dagger=N_-^-.

Glue w|D_- to w_-^-[t] outside D_-. Their traces and normal derivatives
agree by (P2). The resulting locally H¹ field has no interface delta
source, solves Lz=0 on R³ distributionally, and is incoming at infinity.
Its conjugate is entire outgoing and hence zero. Thus t=0, w|D_-=0
and b=0. The shell field e=w|Omega lies in E. Equation (P1) gives
r_e=rho, q_e=sigma. This proves surjectivity and the explicit inverse.
Smooth-boundary regularity now proves that rho and sigma themselves
are smooth. No interior Dirichlet uniqueness was assumed.

Accepted 2abf, proof §2, gives B=I+compact and hence B*=I+compact.
If ker B* contained an infinite orthonormal sequence, the compact
part would send that sequence to its negatives, contradicting
compactness. Thus ker B* is finite dimensional. The just-proved
isomorphism makes E finite dimensional with the same dimension m;
every component and multiplicity remains included.

For comparison, the exposed Main12 advice admits a second fully written
converse with the same mechanism. The separated smooth-kernel identity

    P Lambda_-sigma=(S_-^+sigma)|Gamma_+

has dual adjoint

    Lambda_-^dagger P^dagger rho=(S_+^-rho)|Gamma_-.

The zero exterior field w has zero FF4 far field R(theta). The sine
kernel gives, on the entire space,

    (S_+^+-S_+^-)rho-(S_-^+-S_-^-)sigma
        =i alpha integral_S² exp(ik theta.x)R(theta)dS=0.

Hence w has the same inner trace as S_+^-rho-S_-^-sigma, namely zero.
Its shell restriction is in E, while its material restriction z is a
POSSIBLE Dirichlet eigenmode. The outer jump gives r_e=rho, the already
proved forward map gives q_e=P^dagger rho=sigma, and the inner jump
gives q_e-partial_nu- z=sigma. Therefore partial_nu- z=0. Zero extension
of z is now an entire homogeneous compactly supported field, so z=0.
This confirms that both constructions retain the resonant interior
mode until its complete Neumann data vanish. This alternative is
reproduced as proof, not invoked as an unverified predecessor.

### 4. Sources as conormals, beyond the boundary equation

For smooth f the accepted outgoing representation gives

    (G_j f)(theta)=integral_Gamma_j
      [f partial_nu_j exp(-ik theta.y)
                    -(N_j^+f)exp(-ik theta.y)]dS_y.

Pair with g, conjugate the second angular slot, interchange the smooth
angular integrals with the boundary pairings, and use the just-proved
DtN adjoint. The result is

    (g,G_j f)=<(partial_nu_j-N_j^-)Hg,f>_j.

It identifies G_j^dagger g with the FULL incoming source in (S2).
Smooth-kernel distributional continuity extends the identity to every
angular distribution g. In particular it identifies the density at
delta_d even at a real-frequency interior resonance.

For any smooth entire Helmholtz incident h, its outgoing total field
has conormal (partial_nu_j-N_j^+)h, by the boundary datum -h of its
scattered field. Polarization of the exterior flux identity gives

    Im <N_j^+f,f>=gamma||G_j f||²,
    N_j^+-N_j^-=2i gamma G_j^dagger G_j.

The first equation follows by integrating Helmholtz energy on the
complete exterior and using FF4 on its large sphere. Its imaginary
flux is k||G_j f||²/(16pi²), which fixes gamma. The Hermitian
polarization of this diagonal identity proves the second. Since
G_jH_jg=-mathcal F_jg, subtracting the outgoing and incoming DtN maps
now gives q_j[g]=G_j^dagger(g+i alpha mathcal F_jg). This proves (S2)
and (S3) for all stated g without an inverse real layer.

### 5. Invertibility of M and equality of corrected kernels

Put U=i alpha T* and V=T A. Then I-UV=M and
I-VU=I-i alpha T A T*=mathcal S_+, which is unitary by accepted 2abf.
Direct multiplication verifies

    (I-UV)^(-1)=I+U(I-VU)^(-1)V.

This proves that M is boundedly invertible; so is M*. The accepted
corrected factor is B_c=M*B. Since mathcal S_+*mathcal S_- is unitary,
K_c=mathcal S_+*Delta satisfies BOTH optical identities

    K_c-K_c*=i alpha K_c*K_c=i alpha K_c K_c*.

Insert K_c=T B_c T*. T is injective and range(T*) is dense in X, so
an operator whose sandwich by T and T* is zero is itself zero. Thus

    B_c-B_c*=i alpha B_c*T*T B_c
             =i alpha B_c T*T B_c*.

The first equation sends ker B_c into ker B_c*, and the second gives
the reverse inclusion. Therefore

    ker B=ker B_c=ker B_c*=M^(-1)ker B*.

Combined with the isomorphism already proved, this is (S4). It does
not appeal to a Fredholm index shortcut or a nonresonance condition.

### 6. The actual matched source and whole-material plane

Now impose the original matching column. Rellich identifies U_- and
U_+ on the connected G_+. Hence e=U_-|Omega has zero trace on both
walls. If e vanished, continuation on the connected G_- would force
U_-=0 there, which would equate the entire nonzero plane with an
outgoing field and contradict entire outgoing uniqueness. Thus e!=0.

For h=Hg the entire interior Green identity and the outgoing exterior
representation give U_j[g]=h-S_j^+q_j[g] on G_j. Equivalently extend
U_j[g] by zero in its own material: its distributional source is
q_j[g]delta_Gamma_j. The field h-S_j^+q_j[g] has exactly that source
and outgoing difference from h. Entire outgoing uniqueness identifies
the two extensions. In particular S_j^+q_j[g]=h throughout D_j.
For the prescribed plane this proves the whole-material clause (S6),
without mistaking its outer trace for its interior value.

The FF4 column of -S_j^+q_j is

    F(theta)=-integral_Gamma_j exp(-ik theta.y)q_j(y)dS_y.

Since integral_S² exp(ik theta.z)dS=4pi sin(k|z|)/(k|z|),

    HF=-(S_j^+-S_j^-)q_j/(i alpha)

on the WHOLE space; the sine kernel is smooth at z=0. Consequently
S_j^-q_j=S_j^+q_j+i alpha HF and
U_j=p-S_j^+q_j=b-S_j^-q_j. This proves (S6) and shows that the SAME
q_j is the incoming conormal source of b. Formula (S2) then yields

    q_j=eta_j[delta_d]+i alpha G_j^dagger F.

At the outer wall eta_+[delta_d]=z_d and r=z_d+i alpha T*F. The
accepted 2abf statement part 3, proof §7, gives Bz_d=0 and
F=-T A z_d; hence r=M z_d, as asserted in (S5).

Nonzero F follows because F=0 would make the scattered field zero,
forcing p=0 on a nonempty complete sound-soft wall. Since G_+ has
dense range by the accepted proof §1, T*=G_+^dagger is injective on
L². Therefore T*F!=0 and r!=z_d. This is a distinction of sources,
not a contradiction to the hypothetical matching pair.

The two zero wall conditions of U give P^+p_-=p_+ and P^-b_-=b_+.
Subtract them, using b=p+i alpha a, to obtain

    i alpha(a_+-P^+a_-)=(P^--P^+)b_-.

Moreover G_-^dagger=P^dagger T*, and the accepted trace identity
H_j=Lambda_j^dagger G_j^dagger gives

    H_+-P H_-=J B T*.

Thus c=J B T*F=J B r/(i alpha), using Bz_d=0, and
Delta F=G_+c=T B r/(i alpha). This proves all of (S5).

### 7. The retained outgoing response and exact radiation return

Apply (S2) to g=F to obtain (S7). On G_+ the difference
U_-[F]-U_+[F] is the outgoing solution with trace c, far field
Delta F and outer derivative N_+^+c. Hence v's two full conormals
are exactly those stated in part 4. Green representation in Omega,
with its zero inner trace and its nonzero outer trace c, proves the
first formula in (S8). In particular neither the double layer nor
the added DtN response can be discarded.

For any f in E, Green's second identity with v and conjugate(f)
gives integral_Gamma+ c conjugate(r_f)=0. The shell energy identity
and the outgoing energy of the c-solution give, respectively,

    0=Im integral_Gamma+ conjugate(c)(r_a+N_+^+c),
    gamma||Delta F||²=Im integral_Gamma+ conjugate(c)N_+^+c.

Subtracting gives the second line of (S8). Finally r_a=T*mathcal S_+F,
and c=J B T*F. Duality therefore gives

    integral_Gamma+ r_a conjugate(c)
          =(mathcal S_+F,T B T*F)=(mathcal S_+F,Delta F).

This is the last equality in (S8). Expanding
||mathcal S_-F||²=||mathcal S_+F+i alpha Delta F||²=||F||²
gives precisely the same relation. The old r has zero pairing with c,
but the new r_a contains the repeated full response
i alpha T*mathcal F_+F. Replacing it by r would delete that response.

### 8. Common distributions and the full regular-input bound

For g in K_dist, Rellich on G_+ identifies the two responses. Their
common restriction to Omega has zero traces on both walls, so it lies
in E. If this restriction were zero, continuation on G_- would give
Hg=-s_-[g] there. The entire field Hg would then be outgoing and
zero by entire outgoing uniqueness.

The Herglotz map is injective on angular distributions: every derivative
of Hg at x=0 is a polynomial moment of g. If Hg=0, all such moments
vanish. Restrictions of homogeneous harmonic polynomials give every
spherical harmonic. The smooth spherical-harmonic expansion of a test
function converges with all derivatives, so continuity of a
distribution shows that g annihilates every smooth test. Thus g=0.
The map K_dist→E is injective.

For any common g, repeat the sine-kernel computation using its full
outgoing conormal. It rewrites U_j[g] as an incoming response to
H mathcal S_jg. Conjugating gives an outgoing zero-wall response with
incident H C mathcal S_jg. Since mathcal F_-g=mathcal F_+g, the same
Theta=C mathcal S_+ works for both walls and
U_j[Theta g]=conjugate(U_j[g]). Conjugating twice and using the
injectivity just proved gives Theta²g=g. Smoothness of mathcal F_jg
shows that Theta preserves L² and hence K_2.

For g=delta_d, C delta_d=delta_-d and C is antilinear, so
Theta delta_d=delta_-d-i alpha C F. Since d and -d are distinct
points of S², no nonzero linear combination of these two point masses
is in L². Their smooth correction does not change that conclusion.
Their span intersects K_2 trivially. The injective map into E proves
(S9), with every element of K_2 retained. The conclusions about m=2
and Delta F=0 follow because F is smooth and nonzero.

This completes the candidate proof. Its source comparison and dimension
bound remain compatible with an original matching pair. Additional
physical information is still required to constrain the retained Br or
the full corrected incident source; no positivity or uniqueness is
claimed from these identities alone.

## Auxiliary algebra check, outside the physical proposition

The matrix example already present in accepted 2abf's proof tests only
an algebraic shortcut. For alpha>0 let

    S_+=[[0,1],[1,0]],   S_-=[[0,-1],[1,0]],
    F_j=(S_j-I)/(i alpha),   z=(1,0),
    F=F_+z=F_-z=(i/alpha)(1,-1),
    Delta=F_--F_+=[[0,2i/alpha],[0,0]].

Then Delta z=0 but Delta F=(2/alpha²)(1,0)!=0. Taking T=J=I,
A=-F_+, B=Delta and M=S_+ gives r=M z=(0,1), B*r=0 and
BF=Br/(i alpha). Both S_j are unitary. These are not obstacle or
shell operators, do not realize a physical pair, and do not assert the
distributional common-input bound (S9). The example only checks that
the preserved kernel identities and unitarity alone do not imply Br=0.
