# Original-pair source comparison and its direct proof screens

max17, stage20261011T164627Z. AUTHOR / UNVERIFIED. No new native submission is authorized. The accepted whole interior classification is184062570f94c998 and is not used to manufacture the physical inequality below. This note records a concrete original-pair consumer, its actual source terms, and the failures of three direct attempts to pay the source sign. No target physical counterexample or new geometry is constructed.

## 1. Original fields and the signs of both complete sources

Fix k>0,d in S^2 and p(X)=exp(ik d.X), with coefficient one. Let D_- compactly contained in D_+ be the original CB pair: both materials, full smooth embedded one-sided boundaries, and own exteriors are connected. Suppose the complete complex FF4 far fields agree. Use the actual field U=U_- supplied by accepted ccec61f8b1a236b2. It is smooth on the closed shell Omega=D_+ minus closure(D_-), analytic in connected G_-, zero on both full walls, and has U=p+s, with s outgoing. Let q=partial_nu- U and r=partial_nu+ U, with normals directed out of the materials.

Define Phi_k(z)=exp(ik|z|)/(4pi|z|), L_- and L_+ as in FIXED_PAIR_CHAIN.md. The normal signs can be recovered without a wall shortcut. Apply Green's second identity for Delta+k^2, with (Delta+k^2)Phi=-delta, in B_R minus closure(D_-). For a fluid observation point it gives U equal to the outer-sphere Green integral minus L_-. The plane contribution to the sphere integral is p. The scattered-field contribution tends to zero: both Phi(X-y) and s(y) are outgoing in y, and the leading terms in Phi partial_R s-s partial_R Phi cancel; the remaining integrated term tends to zero. These are the FF4 outgoing estimates already in ccec's setting. Consequently

    U=p-L_- in G_-.

For an observation point inside D_-, the same integration has no delta point and gives 0=p-L_- there. Applying it to the outer obstacle gives L_+=p throughout D_+. Equality of the exterior fields near Gamma_+ identifies its actual exterior normal derivative with r. In particular

    U=L_+-L_- in Omega,       p^(-1)L_+=1 in D_+.           (1)

These formulas retain q and r on their complete physical walls. They do not take a real-frequency layer inverse, remove a shell mode, or replace a physical density by an arbitrary trace. The equivalent shell Green formula has shell normals nu_+ and -nu_-, producing the same difference in (1).

For X strictly in the shell the physical potential and its demodulated derivative are

    Psi(X)=p(X)^(-1) integral_Gamma- Phi_k(X-y)q(y)dS_y,
    partial_d Psi(X)=p(X)^(-1) integral_Gamma- q(y)
                         [partial_d Phi_k(X-y)-ik Phi_k(X-y)]dS_y. (2)

Pointwise differentiation is justified by the separation of X from Gamma_-. Up to the actual inner wall it is the smooth physical function -s/p, not a putative uniform separated-kernel bound on arbitrary L2 densities. No q is pulled outside a real or imaginary part. The original qP shape-response family remains exactly the family in ccec/9777; this argument uses the fixed actual field instead of choosing any member of that tangent family.

## 2. A whole actual component and the source ray crossing

Let C be a connected component of {U!=0} in Omega. It is nonempty and bounded. Its relative boundary inside Omega lies in U=0, and its remaining boundary lies on one of the complete physical walls. A path of nonzero U cannot cross either wall, so C is also a bounded component of the actual nonzero set in G_-. No continuation through material is used.

Accepted e1a550f65eb9c368 gives a closed piecewise smooth loop gamma in C with

    integral_gamma Im(dU/U)=2pi m, m a nonzero integer.    (3)

This assertion is independent of e1a's additional local root assumptions. Original C006 already proved it, and its full proof has been read. Put

    F=U/p=1-Psi,  A=Re Psi, B=Im Psi, T=(A-1)_+.

Since dp/p=ik d.dX has zero integral on every closed loop, F composed with gamma has winding m around zero. If that curve avoided the negative real ray, the principal argument on the slit plane would furnish a single-valued argument along the loop and make its winding zero. Thus at some X in gamma,

    F(X)=-t, t>0,     Psi(X)=1+t real.                    (4)

In particular A>1 on a nonempty open subset of C and T is nonzero. This strengthens the description of the old overshoot |s|>1 at a selected point by recording its exact phase relative to p. It is a consequence of the old winding mechanism, not a new period theorem or an assertion that every point has overshoot.

The same argument works for any ray from zero in the F plane. In particular the positive and negative real and imaginary sectors all occur. There is no use of a regular real nodal sheet. The R-empty case of N16 remains included.

## 3. Rough boundary and the negative-part test

Here the source is the single fixed physical field. Since U is smooth on the closed bounded shell and zero on both smooth physical walls, its zero extension across those walls is locally Lipschitz on an enclosing ball. A finite boundary-chart cover proves this directly: a smooth zero trace has no jump term in its first weak derivative, and that derivative is bounded. The same applies to F=U/p because p is smooth and nonzero.

Every boundary point of C has F=0. A Lipschitz constant M for the extension therefore gives

    |F(X)|<=M dist(X,boundary C),   |grad F(X)|<=M on C,    (5)

after increasing M. In particular T=(-Re F)_+ obeys the same first bound and has weak gradient bounded by M. Let rho_epsilon be zero within distance epsilon of boundary C, one beyond2epsilon, and have |grad rho_epsilon|<=C/epsilon. For E_epsilon={X in C:dist(X,boundary C)<2epsilon}, its volume tends to zero, with no O(epsilon) rate assumed. Equation (5) gives

    |F grad rho_epsilon|+|T grad rho_epsilon|<=C M on E_epsilon.

Thus rho_epsilon F tends to F and rho_epsilon T tends to T in H1(C); the function and derivative errors are bounded and supported in E_epsilon. Each cutoff product can be mollified within C. Hence F and T belong to H_0^1(C). The real and imaginary parts of F do too. This reproduces the precise old C081 cutoff at its carrying point, instead of importing an unverified historical fact or assuming a smooth nodal boundary.

Demodulating (Delta+k^2)U=0 by p gives exactly

    Delta F+2ik partial_d F=0,
    Delta Psi+2ik partial_d Psi=0,
    Delta A=2k partial_d B.                               (6)

The constant in Psi=1-F is permitted because the gauged operator has no zeroth-order term. Test the last equation by T. On A>1, grad T=grad A, and elsewhere grad T=0 almost everywhere. The weak integration by parts is legitimate by H_0^1(C) and bounded derivatives of the fixed actual Psi. It yields

    -integral_C |grad T|^2=2k integral_C T partial_d B.

Therefore

    I_C:=integral_C T partial_d B
       =-(1/(2k)) integral_C |grad T|^2 <0.              (7)

The strict inequality follows from (4) and H_0^1(C): a function with zero weak gradient on connected C is constant, and its zero extension belongs to H_0^1 of an enclosing cube, where a nonzero constant-on-C extension cannot have zero gradient. The elementary cube Poincare inequality proves this last assertion. Thus a nonzero T cannot have zero energy.

## 4. The exact missing physical estimate

The following is PROPOSED, not proved:

For every original strict nested matching pair, at least one actual component C has

    integral_C (Re[p^(-1)L_-]-Re[p^(-1)L_+])_+
                     partial_d Im[p^(-1)L_-] >=0.        (TW)

The source factors are exactly (1)-(2). A proof of TW would contradict (7) for that C and exclude the ORIGINAL pair. It needs neither a tangent path nor a nonrigid source, and no complete classification of Hcal_0. The stronger pointwise bound Re[p^(-1)L_-]<=1 on one complete C would imply T=0 directly. Neither estimate follows from the present work.

This formulation identifies what must change in a future proof: a sign estimate for one nonlinear, spatially localized full-source expression. The exact equation (7) is already a positive energy equaling the negative signed load. Replacing that equality by TW without additional mathematics would be circular. In particular the accepted N16 interior flux distribution cannot be cited as proof of TW.

## 5. Direct attempt A: scalar maximum principle

Write F=a+ib, so a=1-A, b=-B. Equation (6) becomes

    Delta a=2k partial_d b,    Delta b=-2k partial_d a.   (8)

Both a,b have zero trace on the entire boundary of C. The desired comparison is a>=0. The first equation is not a homogeneous scalar Laplace equation or an equation with signed forcing: partial_d b is an unknown actual field derivative. At a negative minimum of a its Laplacian only constrains partial_d b; it does not give a contradiction. Testing by a_- gives (7) with exactly that surviving load.

A minimal local logic audit is that multiplication of any local Helmholtz solution by -1 preserves the local PDE and homogeneous zero-wall conditions, whereas it reverses the sign of a=Re(U/p). Those local inputs alone cannot select a>=0. The coefficient-one incident behavior at infinity breaks this sign symmetry, but using it to infer a sign in the isolated component is precisely the unpaid physical step. This is not a physical counterpair and does not assert that -U is admissible for the fixed incident plane. No new radius, root, obstacle, donor or mode is selected.

Status: the automatic scalar maximum-principle inference is unavailable. The actual source comparison TW has NOT been refuted; it remains open.

## 6. Direct attempt B: full coupled energy and resonance

All tests in this section are on C, with the H_0^1 justification of Section3. Testing the first equation in (8) by a and the second by b gives

    integral|grad a|^2=-2k integral a partial_d b,
    integral|grad b|^2= 2k integral b partial_d a
                      =-2k integral a partial_d b.      (9)

Testing the first by b yields integral grad a.grad b=0, since integral b partial_d b=0. Thus the real and imaginary parts of the demodulated eigenfield have equal gradient energies and orthogonal gradients. The same transport term remains; it has not acquired a favorable sign after coupling the equations.

Cauchy--Schwarz and any valid Poincare constant only bound

    |I_C|<=||T||_L2 ||partial_d B||_L2.

They do not change the negative sign already forced by (7). A coercive estimate obtained by replacing Delta+k^2 with an invertible positive operator would discard the actual Dirichlet eigenfunction U and its full shell resonance space. The exact gauge f->p f maps (8) back to the original Helmholtz Dirichlet equation; no new spectral gap is created by demodulation. This attempt therefore supplies identities and conditional small-domain bounds, not the general physical sign TW. C081's spectral and finite-component consequences remain old and do not force TW for unrestricted size and topology.

## 7. Direct attempt C: complete outgoing radiation, with both walls

The actual scattered field is s=-p Psi in G_-. Its current is

    J_s=Im(bar s grad s)=k d |Psi|^2+Im(bar Psi grad Psi).

On either complete original wall Psi=1. Hence

    J_s.nu_±=k d.nu_±+partial_nu± B.                     (10)

The integral of d.nu_± over each complete closed wall is zero. Applying div J_s=0 to its respective exterior, and using the complete FF4 expansion, gives

    integral_Gamma- partial_nu- B
      = k/(16pi^2) integral_S2 |F_far(theta)|^2 dS_theta,
    integral_Gamma+ partial_nu+ B
      = k/(16pi^2) integral_S2 |F_far(theta)|^2 dS_theta. (11)

Here F_far denotes the common actual scattered far field, distinct from the envelope F=U/p. The shell outward normal on Gamma_- is -nu_-, so the difference of the two positive quantities in (11) is zero. This retains rather than removes the complete radiation.

It is also seen directly from the imaginary part of (6): Delta B=-2k partial_d A and A=1 on both walls give

    integral_Gamma+ partial_nu+ B-integral_Gamma- partial_nu- B
      =-2k integral_boundaryOmega A d.nu_Omega=0.        (12)

Neither (11) nor (12) controls I_C, which weights the INTERIOR derivative partial_d B by the positive part T and restricts it to the actual component. Applying a localized Green identity inserts the same T-gradient term and returns (7). The known positive radiation is not a sign for this localized transport expression. This is the second full independent direct attempt at TW, in addition to the local PDE/energy screen.

## 8. Source-control alternative: a restricted universal-generator screen

One other proposed way to consume N16 is to produce finitely many nonrigid actual h with Ah=0. The universally available first-order local differential construction does not produce such h. This is a method limitation, not a classification of ker A or ker B.

Let L=Delta+k^2 on a connected Euclidean open set, and suppose a first-order operator T0=X.grad+c has a smooth REAL vector field X and a smooth complex scalar c. Assume the exact local intertwining identity

    [L,T0]=beta L                                            (13)

for a smooth scalar beta. Comparing second, first and zeroth order coefficients gives

    partial_i X_j+partial_j X_i=beta delta_ij,
    Delta X+2grad c=0,       Delta c=k^2 beta.               (14)

The trace is div X=3beta/2, so beta is real. Taking a divergence of the first equation in (14) gives Delta X=-grad beta/2. Taking its divergence and comparing with Delta div X=(3/2)Delta beta gives Delta beta=0. Therefore grad c=grad beta/4 and Delta c=0. Since k>0, the last equation forces beta=0. It follows that c is constant and X has zero symmetric gradient. Differentiating that equation cyclically gives

    2 partial_i partial_j X_l
      =partial_i(partial_j X_l+partial_l X_j)
       +partial_j(partial_i X_l+partial_l X_i)
       -partial_l(partial_i X_j+partial_j X_i)=0.

Thus X=b0+KXpos, where b0 is real constant and K is real skew-symmetric; Xpos denotes the spatial variable in this line. Finally T0 p=0 requires

    c=-ik b0.d,             Kd=0.                         (15)

Consequently -T0 U is exactly the accepted common translation plus axial-rotation response,

    v=ik(b0.d)U-(b0+KXpos).grad U
      =-integral_Gamma- h(y)q(y)P(Xpos,y)dS_y,
    h=(b0+Ky).nu_- ,    g=(b0+KXpos).nu_+ .             (16)

Its outgoing behavior and B(h,g)=0 are supplied by ccec61f8b1a236b2. On every regular interior sheet it has v=-(X.n)partial_n U and its N16 source coefficient is zero. This does not create a nonzero term for a contradiction. The hypotheses (13), real X and plane annihilation are explicit: higher-order, nonlocal or pair-specific constructions are not ruled out, and the full Hcal_0/full-L2 distinction remains untouched. Searches of native facts/global findings found the rigid formulas but no use of this local intertwining classification as an actual nonrigid-source producer. No novelty claim is needed for this elementary symmetry calculation.

## 9. What the screen settles and what it does not

The exact fixed-pair chain is original pair => (4) => T nonzero => I_C<0, for every actual component; a NEW physical estimate TW on one such C => contradiction. The same chain is valid whether N16's regular-sheet set is empty or nonempty. All actual source, both complete wall, radiation, shell-mode, and coefficient-one-plane constraints remain.

The present work does NOT prove TW, identify a nonrigid compatible source, integrate an equal-data path, prove Hcal_0=ker A, or close N/X/CB/SC. The countercheck is a local logical limitation only, not a physical counterexample. The mature N16 fact acceptance and this new unverified fixed-pair screen have distinct statuses.

Route assessment: uncertain for the actual signed source estimate; no for obtaining it from the scalar maximum principle, the paired energy equality, or the unweighted common radiation alone. A useful next step must connect the original full-source response to the localized nonlinear transport I_C, or supply a different fixed-pair constraint. Continuing H0 classification without such a connection is not justified by this consumer.
