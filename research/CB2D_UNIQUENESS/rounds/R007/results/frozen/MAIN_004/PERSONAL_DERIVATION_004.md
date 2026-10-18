# R007 MAIN 004 — actual singular-history discriminant and the unproved regular lift

Date: 2026-10-18. Same main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf; same problem cb2d/CB2D-R001-20261016. RH_MODE=RETHLAS_ONLY. This is main author derivation/synthesis, not independent acceptance of the input author claims. Earlier numbered files are immutable. The original hard end remains 2026-10-18T21:21:40.818543Z.

## 1. Actual objects, notation, and new reading boundary

Assume only for this branch the hypothetical original strictly nested equal-data pair. Keep the original k,d, coefficient-one p, both original full walls with distinct actual q_-,q_+, both phases and all E/J/log kernels, actual cut histories and integers, every resonance kernel and hidden fluid. The fixed actual normalized S, canonical log lift and original disk angular measure mu are unchanged. R005 C is inherited only at its earlier scoped audit level: this hypothesis forces mu(Mixed)>0 on the SAME source/S/mu. It does not remove corners or prove M.

At one actual regular mixed collar use

    b=b(t), tau=b_t, |tau|=1, g=phi(b), v=phi'(b),
    F=(F_q,F_barq), X(z)=(z,phi(z)),
    P=F_q,z, A=F_q,w, B=F_barq,w, h=B/A,
    Delta=qB-bar(q)A, kappa=k^2/4.

The complete F(t;xi) is the actual fixed-cut reference plus

    -i/2 integral_t^T J((xi1-b(s))(xi2-bar b(s))) f(s)ds
                         +in B_f(xi)/2, f=q,bar q.                (1.1)

The reference retains the original opposite planes and all regular source terms. The derivative of its complete history is

    partial_t F_f(t;xi)=i J((xi1-b)(xi2-bar b)) f/2,
    F_f(t;X(b))=0,     F_f,zw+kappa F_f=0,
    P+vA=-iq/(2tau),   P_barq+vB=-i bar(q)/(2tau).                 (1.2)

For the new good sector explicitly require q A B v h' nonzero. It is not declared to cover every mixed arrival in this proof. A004 uses r=g-bar b for geometric separation; MAIN003 used r=bar q-hq for phase mismatch. To avoid confusion, here use

    rho=g-bar b !=0,       m=bar q-hq=-Delta/A,
    V=P_barq-hP=i Delta/(2tau A)=-i m/(2tau).                     (1.3)

A004 author body is SHA256 1c4d4e8fa677ae4e8decdb038cd683f39c0deb24a92dca6572db6d340cc28633, read fully in lines 1-290,291-545,546-740. Its coordinator probe is acknowledged as an unreviewed antecedent; this main reconstructs the displayed source equations and does not claim to have independently reviewed that unread probe.

R1's new frozen report 5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b was fully read. It supports exact B002 8aced932... only within its local Delta!=0 theorem as AUDIT_FINDING_ONLY. This report was delivered after MAIN003; the status is updated here prospectively, without changing MAIN003's historical record.

The earlier A002 d72e... body is NOW acquired and fully read, together with its exact final-version DIFF.patch 527279... and BINDING c5cf75.... The seven diff hunks insert both jumps, the cross-domain entire proof, the actual Volterra density reconstruction, physical-sheet warning, direct split check, exchanged-lift reflection, and novelty limitation. They do not retroactively enlarge R1's earlier source report; C's final-version source report retains its own scope. This closes MAIN003's availability gap as a present read, not a backdated one.

## 2. Reconstructing the finite frozen type, not confusing its tangent

Fix t0 and the CONSTANT h0=h(t0), and put

    G(x)=F_barq(t0;x)-h0 F_q(t0;x).

At Delta=0, G=G_z=G_w=G_zw=0. Full endpoint differentiation gives

    A_t=tau v F_q,ww,    B_t=tau v F_barq,ww,
    G_ww=A h'/v.                                               (2.1)

The z endpoint term is different: partial_t F_f,z=-i kappa rho f/2 at X. Differentiating the moving quantity V in (1.3) before freezing h gives

    V_t=tau (F_barq,zz-hF_q,zz)-tau h'P
                                    +i kappa rho Delta/(2A).

Consequently at Delta=0

    G_zz=h'P+i Delta_t/(2tau^2 A).                              (2.2)

This agrees with MAIN003 (9.6), because at m=0, m_t=-Delta_t/A. It does not identify the two directions that are now to be tested.

The actual graph tangent is (1,v). The frozen FIRST equation F_q(t0;x)=0 instead has tangent e=(A,-P), since A!=0. In fact

    DF_q.(1,v)=-iq/(2tau) !=0.                                 (2.3)

Thus the actual moving root leaves the frozen first zero at first order. MAIN003's actual-tangent determinant derivative was an old mismatch derivative; it said nothing about the new kernel direction.

Solve F_q(t0;z,w)=0 as w=psi(z). Then psi'=-P/A. For R(z)=G(z,psi(z)),

    R''=h'P+(P^2/A^2)(A h'/v)+i Delta_t/(2tau^2A)
       =-iP q h'/(2tau A v)+i Delta_t/(2tau^2A).                (2.4)

At Delta_t=0 and P!=0 this is nonzero. Equivalently,

    D^2G[e,e]=-i A P q h'/(2tau v)+i A Delta_t/(2tau^2).          (2.5)

This pays a double frozen intersection, rather than another unproved determinant criterion.

For P=0 retain the full cubic sector. Suppose at the point

    Delta=Delta_t=Delta_tt=0,   P=P_t=0.                        (2.6)

Differentiating the moving second-derivative formula gives zero, but replacing its moving h by fixed h0 adds tau h' F_q,zz. The explicit endpoint derivative of the fixed G_zz is proportional to bar q-h0q and vanishes at t0. The PDE gives G_zzw=-kappa G_z=0. Thus

    G_zzz=h'F_q,zz,
    P_t=-i kappa rho q/2+tau F_q,zz,
    G_zzz=i kappa rho q h'/(2tau) !=0.                          (2.7)

Since psi'=0, G_w=G_zw=0, the third chain derivative of R is exactly G_zzz. Its second derivative is zero. This pays multiplicity three, not an exception to discard.

The algebraic multiplicities require no global geometry: (z,u=F_q) are local holomorphic coordinates. Modulo u the second generator is a unit times (z-b)^2 or (z-b)^3. The quotient local algebra therefore has dimension 2 or 3. This is a statement about the specified frozen pair, not a degree bound for the original S or its coordinate projections.

### Original-mu coverage of the derivative hypotheses

The no-atom argument is on the original cover. For a fixed source point b0 and an interior a0, choose a constant so that

    W(z)=C+log |(z-a0)/(z-b0)| >0 on the original exterior.

The bound follows from |z-b0|<=|z-a0|+|a0-b0| and dist(a0,G)>0. W is harmonic there, finite at the cover base point and diverges at b0. Its pullback is a nonnegative harmonic function on the original disk with finite mean. Fatou's lemma makes its infinite radial-limit set null. Every actual arrival over b0 lies in that set. Hence the original source marginal has no atoms; countable source parameter sets are null. This is consistent with the old positive harmonic majorant domination and uses no conditioned-mu mean.

A smooth complex scalar zero with a first nonzero derivative has a punctured Taylor lower bound and is isolated. Its nonisolated zeros are therefore flat. Isolated zeros form a countable set. Apply this to Delta and then to P on its zero subset. Except over a countable set, the good Delta=0 arrivals have Delta_t=Delta_tt=0; those also satisfying P=0 have P_t=0. Thus (2.4) and (2.7) cover original-mu almost every point of the EXPLICIT good sector. No positive-measure set is changed into an interval, and no mass is excluded.

Nearby full histories have a genuine finite local correspondence: solve the first field equation uniformly, count the m scalar roots on a fixed small contour by the argument principle, and compute their symmetric coefficients from the contour power sums. These coefficients are holomorphic in the full H-infinity history; roots themselves have only the elementary Holder bound O(||history-history0||^(1/m)). This is not a regular lifted evolution.

## 3. Complete history invariance and the restricted interval theorem

Write C(eta)=overline(F(bar eta)), Y=(bar b,bar g), Pi=[[0,1],[1,0]], L=DF(X)(1,v). The exact boundary-coordinate state equations are

    F_z(xi)=-J((xi1-z)(xi2-Y1))L,
    C_z(eta)=J((eta1-Y1)(eta2-z))Pi L,
    DC(Y)Y_z=-Pi L,           (q/tau,bar q/tau)=2iL.             (3.1)

Here the first subscript z differentiates the history state; D is a field derivative. Until a holomorphic solution is established, derivatives along the real source mean tau^-1 d/dt. C is NOT physical # at a mixed point.

All pure-w endpoint derivatives in the first equation vanish on xi1=z. Combining with the field PDE gives

    (F_w^j(X))_z=-kappa F_w^(j-1)(X)+vF_w^(j+1)(X), j>=1.      (3.2)

More decisively the vertical trace W(z,w)=F(z;z,w) obeys

    W_z=-kappa integral_phi(z)^w W(z,s)ds-v W_w(z,phi(z)).       (3.3)

The SAME original full vector U obeys (3.3) and has the same initial vertical trace. On a fixed transverse disk the integral and derivative evaluation at phi are bounded. A short-path contraction gives uniqueness of W-U=0 independently of Y1. This explains why the complete pure-w hierarchy does not determine that missing reflected coordinate. It is an identity of an exact subsystem, not freedom to choose a physical density.

On an OPEN actual Delta-zero interval, h=bar q/q and |h|=1. Put, in the reflected history,

    R=C_1,2(Y),  T=C_2,22(Y)-h^-1 C_1,22(Y),
    P_c=C_1,1(Y), S_c=C_1,11(Y).

Differentiating C_2,2-h^-1 C_1,2=0 along that entire interval, with the endpoint eta2 derivative zero and C_12=-kappa C=0 at its root, gives

    Y2_z=-h'R/(h^2 T).                                       (3.4)

On the actual trace T=overline(Ah'/v)!=0. If P!=0, the full first zero equation supplies

    Y1_z=(-L2-RY2_z)/P_c.                                    (3.5)

If P is identically zero on the interval, differentiating P_c=0 instead retains the nonzero source-kernel term and gives

    Y1_z=kappa(Y2-z)L2/S_c,   S_c=overline(i kappa rho q/(2tau))!=0.
                                                                  (3.6)

These equations with (3.1) have bounded analytic/Lipschitz right sides on fixed H-infinity bidisks and a small state ball: only interior derivative evaluations occur, and every denominator is bounded away from zero locally. The smooth cap primitive has norm at most C epsilon; Picard then produces a holomorphic one-sided state. Actual boundary histories solve this SAME ODE on the entire assumed interval, so real-parameter uniqueness identifies Y1=bar b, Y2=bar g. The nonzero derivative of Y1 gives inverse Schwarz gluing and graph continuation exactly as in B002.

This reconstructs A004's interval theorem without an analytic-wall assumption. Its interval premise is genuinely used at the uniqueness step. At an isolated or nowhere-interior Delta-zero set, (3.4)-(3.6) are not equations for the actual trace on a whole interval. At P=0 without P identically zero the denominator argument for (3.6) is not available as an interval evolution. Neither A's result nor the following calculation discards that part.

## 4. New actual-source test: reduced scalar evolution and the fold discriminant

The following is the main's new source-specific calculation. It uses the COMPLETE J-history, not a general finite-root theorem or the polynomial nonphysical diagnostic.

### 4.1 Exact scalar reduction of the reflected full source

Near a good reflected root, C_1,2 is nonzero. For the full varying history solve

    C_1(s,psi_C(s))=0,
    E(C;s)=C_2(s,psi_C(s)),   j(C;s)=C_2,2/C_1,2 on this zero curve.

All these functions depend holomorphically on the full history in a fixed Banach neighborhood. Define

    J_s=J((s-Y1)(psi_C(s)-z)).

The source variation in (3.1), at FIXED s, gives

    (psi_C)_z=-J_s L2/C_1,2,
    E_z(C;s)=J_s [L1-j(C;s)L2].                                (4.1)

This retains the full reference through psi_C,j,L and the entire moving J factor. On the actual root s=Y1, psi_C(s)=Y2, J_s=1, so

    E_s(Y1)Y1_z + L1-j(Y1)L2=0.                               (4.2)

Use the exact quantities

    delta=E_s(Y1)=C_2,1-j C_1,1,
    V=L2-hL1=P_barq-hP,
    theta=1-hj.

Then

    delta Y1_z = jV-theta L1.                                (4.3)

On the original actual source trace,

    j=bar h, delta=bar V=-i bar Delta/(2bar tau bar A),
    theta=1-|h|^2, Y1_z=bar tau/tau.                           (4.4)

Thus the apparent pole numerator vanishes at every good singular point, for the actual source reason V=0 and |h|=1. This is more than arbitrary finite root data. But (4.3) is not yet a holomorphic/Lipschitz extension of the quotient on a neighborhood of singular STATES: V,theta and delta are distinct analytic state quantities, and the real trace relation delta=bar V is not a holomorphic divisibility statement. Smoothness of this one actual quotient along its source path does not prove such a state-space extension.

### 4.2 Fold critical point, complete source derivative and tangency

At a flat-Delta point with P!=0, section 2 gives

    S=E_ss(Y1)
      =overline(-iP q h'/(2tau A v)) !=0.                      (4.5)

The critical point c(C), defined by E_s(C;c)=0, is therefore a holomorphic function of the nearby full history. Define its critical value Dcal(C)=E(C;c(C)). Exact differentiation gives

    Dcal_z=J_c[L1-j(C;c)L2],                                  (4.6)
    c_z=-(partial_z E_s)(c)/E_ss(c).

There is no dropped dc term in (4.6), because E_s(c)=0. At the actual singular root, c=Y1 and the bracket vanishes by (4.4). The critical-value drift is tangent to zero at this point. This is the actual first discriminant tangency, not a transversal estimate.

Compute the critical-coordinate velocity rather than infer it by normalization. At the singular root let R=C_1,2=bar A, P_c=bar P and T_j=C_2,22-jC_1,22=overline(Ah'/v). The field PDE gives the mixed derivative zero, and implicit differentiation yields

    j_s=-P_c T_j/R^2,
    E_zs=-L2 j_s=L2 P_c T_j/R^2.                              (4.7)

The derivative of J in (4.1) multiplies L1-jL2=0 at this point; it is absent for that stated reason, not because J was replaced by 1. Substituting actual L2=-i bar q/(2tau) into (4.5)-(4.7) gives

    c_z=-E_zs/S=bar tau/tau=Y1_z.                             (4.8)

The nonzero frozen fold therefore travels with the actual reflected coordinate to first order at a flat singular point. It does not force a crossing away from the critical locus.

### 4.3 The exact division debt after this tangency

For nearby full histories E(C;s)=Dcal(C)+(s-c)^2 u(C,s), where u is holomorphic and nonzero. This factorization follows directly by Taylor integration at the simple critical point; no global normal form is used. Restrict to the actual incidence E(C;Y1)=0. Then, with a=Y1-c,

    Dcal=-a^2 u(C,Y1),  delta=a[2u+a u_s],
    Dcal=delta^2 U(C,Y1),  U=-u/(2u+a u_s)^2.                 (4.9)

Here U is a nonzero holomorphic unit near the fold and U0=-1/(2S). Along the actual trace delta=bar V, so the complete source discriminant vanishes quadratically in the actual mismatch, with this fixed nonzero factor. This is an exact local identity on the incidence variety, not an estimate of its original-mu zero set.

Differentiating (4.9) on the actual path gives

    Dcal_z=2U delta delta_z+U_z delta^2.                       (4.10)

Together with (4.6), this is the source-specific reduced evolution. To deduce invariance by a regular scalar ODE one would need, for example, a paid bound |Dcal_z|<=C|Dcal| on the actual neighboring trace, or a holomorphic division giving a regular lifted vector field. Equations (4.6),(4.9) have not paid either condition: (4.10) still contains delta_z/delta where delta!=0. Flat zeros of Delta do not bound that logarithmic derivative. The nonzero h' has paid S and (4.8), but not this division.

This is the exact first failed implication of the fold mechanism: pointwise source tangency plus finite frozen multiplicity implies a regular state-space lift through all actual noninterval singular arrivals. The missing conclusion is not supplied by the algebra above. No claim is made that it is false for the original source.

## 5. The cubic sector: actual first deformation, not an omitted denominator

At a good point satisfying (2.6), let C be the reflected frozen history as above. Set R=C_1,2=bar A, S_c=C_1,11=overline(i kappa rho q/(2tau)), and T_j=C_2,22-jC_1,22=overline(Ah'/v). All three are nonzero. At the root P_c=0, psi_s=0, E_s=E_ss=0 and

    E_sss=bar(h') S_c !=0.                                    (5.1)

The exact scalar source equation (4.1) still applies. At this point N=L1-jL2=0 and j_s=0. Differentiate j along the zero curve of C_1. Its mixed third derivative obeys
C_2,211-j C_1,211=-kappa(C_2,1-j C_1,1)=0. The remaining chain term uses psi_ss=-S_c/R, so

    j_ss=-S_c T_j/R^2,
    E_z=E_zs=0,
    E_zss=-L2 j_ss=L2 S_c T_j/R^2.                            (5.2)

Terms involving derivatives of the FULL J factor multiply N or j_s and vanish precisely at the stated point. They have not been deleted from (4.1) or at neighboring histories. In particular kappa rho, the nonzero source contribution that makes S_c nonzero, is retained.

Construct the monic degree-three local root polynomial by A004's contour power sums, then translate its root mean c(C) to depress it. Near the triple history,

    E(C;s)=u(C,s){(s-c(C))^3+a(C)(s-c(C))+b(C)},                (5.3)

with a,b zero at the central history and u a nonvanishing holomorphic factor. The factor is obtained by dividing by the monic root polynomial and removing its matching zeros on the fixed bidisk. This is local and parameter-holomorphic; it says nothing about global sheet number.

At the central point, (5.2) gives b_z=0 and a_z=0, and

    c_z=-E_zss/E_sss=-L2/(R bar v)=bar tau/tau.                 (5.4)

For the last equality use the ACTUAL source identity L2=-(bar tau/tau)bar L1 and P=0, which gives L1=vA. It is not a conjugacy relation between mixed physical fields.

Thus the actual first deformation of this cubic has zero transverse coefficient velocities and a center velocity matching the actual reflected coordinate. This is a stronger, explicitly source-derived calculation than merely knowing multiplicity three; it still supplies tangency rather than a regular singular inverse.

Indeed write y=Y1-c(C). On the actual incidence,

    y^3+a y+b=0,
    (3y^2+a)(Y1_z-c_z)+a_z y+b_z=0.                           (5.5)

All coefficient velocities in (5.5) are supplied by the full history through (4.1), not freely chosen. At the triple point the numerator and denominator both vanish. Conditions a_z=b_z=0 AT THAT POINT do not show holomorphic divisibility by 3y^2+a in a neighborhood of the full actual evolution. The cubic discriminant -4a^3-27b^2 is likewise flat to these first orders but need not be identically zero from that fact. Treating P=0 as negligible, or dividing by P_c, would evade this actual sector rather than solve it.

The preceding calculation is not A004's polynomial DAE counterexample. That diagnostic has nonphysical scope and only refutes an abstract implication. Here (4.1),(5.2),(5.4) are recomputed in the actual original-source system. They identify its additional tangency accurately but have not closed the regular-lift question.

Precisely where the fixed plane enters must also be stated: the initial full F histories contain the ORIGINAL p and opposite phase, and q is their actual density, never a free state chosen to fit these equations. However the local algebra (4.1)-(5.5) uses the actual Helmholtz equation, jumps and density conjugacy; it does not extract a further coefficient-one-plane asymptotic estimate. Analogous identities can hold for another physically consistent illumination. Thus their additional information relative to an arbitrary finite-root DAE is real, but it is not a newly derived plane-specific exclusion constraint. The distinct q_+ and global two-wall compatibility remain in the unchanged full source and K data, not in an invented local equation eliminating them.

## 6. Why open-arc continuation does not extend to a flat set by uniqueness

The new regular right sides (3.4)-(3.6) can be defined in a small state neighborhood of a good flat singular point. A boundary-initial Picard solution for those auxiliary equations exists. The missing step is to identify its trace with the ORIGINAL state on an interval: the actual state is known to satisfy those augmented equations only at the Delta-zero points (and for (3.6) with its P-zero derivative conditions).

The actual trace does satisfy the full source equations everywhere, but those have the singular denominator (4.3) or (5.5). Agreement of all finite jets at a nonisolated zero does not yield the real-parameter uniqueness estimate for the augmented equation on intervening intervals. For example the intended inequality for a difference would need

    ||Z_actual(t)-Z_aux(t)|| <= L integral ||Z_actual-Z_aux|| ds

on a whole interval. Direct substitution instead leaves the integral of the actual augmented-equation defect on its complement. That defect has NOT been shown zero or bounded by the displayed difference. This is the precise unmatched term, not a claim that an abstract flat function has been realized by a physical scatterer.

The singular-state test can therefore be summarized without overstating failure:

* The complete source fixes finite type and the discriminant tangencies (4.8),(5.4).
* The pure vertical hierarchy does not add a reflected-coordinate equation, by (3.3).
* The regular lifted vector field requires a division/uniqueness estimate not obtained from (4.3),(4.9),(5.5).
* Actual two-wall sources, their full physical range and original plane remain possible additional information. The calculation has not proved them insufficient, or exhausted all higher/global methods.

The unchanged complete moving-source formula also checks why the frozen ideal cannot be held fixed. With h0 fixed and m_h0(s)=bar q(s)-h0 q(s), at a flat good point

    m_h0(t0)=0, (m_h0)_t(t0)=q0 tau0 h0' !=0,
    F_q(t0;X(t))=-i/2 integral_t0^t J((b(t)-b(s))(g(t)-bar b(s)))q(s)ds,
    G(X(t))=-i/2 integral_t0^t J((b(t)-b(s))(g(t)-bar b(s)))m_h0(s)ds.
                                                                  (6.1)

If epsilon=t-t0, d1=(m_h0)_t and d2=(m_h0)_tt at t0, the exact full kernel has
J=1-kappa tau0 rho0(epsilon-u)+O(epsilon^2). Integration yields

    F_q(t0;X(t))=-iq0 epsilon/2+O(epsilon^2),
    G(X(t))=-i d1 epsilon^2/4
       -i(d2-kappa tau0 rho0 d1)epsilon^3/12+O(epsilon^4).       (6.2)

In particular the nonzero h' and complete J correction describe the actual root's motion away from the frozen ideal. They do not trap it in its finite root fiber. All remote references, periods and p^-1-h0p remain in G.

## 7. A separate global test: continuation redistributes boundary mass

This section tests the global inference even conditional on a successful regular lift. It is not a new source-exclusion theorem, and it does not introduce a new measure in place of the original mu.

### 7.1 An explicit local comparison kernel after a legitimate crossing

Assume a specific collar has been continued by an actual theorem. Its Schwarz coordinate identifies a smaller piece of the continued zero germ with the disk |zeta|<R, and its OLD exterior piece with the upper half disk. Denote the diameter by Sigma and the upper semicircle by A. Both domains are local charts of this specified germ; no compact filling, global continuation, second uniformization or finite degree is assumed.

For a continuous real function f on the circle, let H_f be its ordinary disk Poisson integral. Restricting to the upper half disk and using uniqueness of the Dirichlet problem gives

    H_f(x)=integral_Sigma H_f(y)d omega_half^x(y)
                      +integral_A f(y)d omega_half^x(y).       (7.1)

For this elementary cap no abstract boundary regularity is hidden: w=(R+zeta)/(R-zeta) maps it to the first quadrant, w^2 to the upper half-plane, whose Poisson formula supplies omega_half; disk Poisson supplies H_f. Their continuous boundary traces and the maximum principle verify (7.1). Approximating continuous f justifies the measure identity

    omega_disk^x =
       integral_Sigma omega_disk^y d omega_half^x(y)
                          +omega_half^x restricted to A.      (7.2)

The old diameter mass is not zero. Explicitly

    omega_half^x(Sigma)
       =1-(2/pi) arg((R+x)/(R-x)) in (0,1).                   (7.3)

It is redistributed by the positive probability kernels omega_disk^y, each of total mass one. These are elementary consequences of a paid crossing, not estimates for the physical source.

For any finite submeasure nu consisting of ORIGINAL angular arrivals on a specified continued collar, one may define

    new_exit_nu(B)=integral_Sigma omega_disk^y(B)d nu(y).

Its total mass is EXACTLY nu(Sigma). This does not assert that it equals the stopping distribution of any actual global continued S: that would require a separately constructed global path/cover and proof of its exits and returns. It simply shows that local continuation, by this most natural legitimate positive kernel, preserves rather than annihilates the old boundary contribution. We do not replace nu by a normalized conditional disk mean.

### 7.2 The complete jumps and path balances survive the comparison

On an actually analytic source arc the continued arriving phase has its exact expression

    U_f,n^cont(z,w)=X_f(z,w)-i/2 A_f(t(z);z,w)+in B_f(z,w)/2.   (7.4)

The other original source branch is X_f in the indicated mixed chart, so the defect is the full arc and integer in (7.4), NOT zero. A second crossing carries its actual new endpoint and lift. For two compatible source parameters t1,t2,

    A_f(t1;z,w)-A_f(t2;z,w)
        =integral_t1^t2 J((z-b(s))(w-bar b(s)))f(s)ds.           (7.5)

Additional full turns add their determined B_f multiples, for BOTH phases. Outside a paid analytic source arc one cannot extend the source endpoint t(z) by wish; (7.4) then has only its old one-sided meaning. All E remainders remain in X_f and the actual two-wall transition retains MAIN003's connector remainder. No substitution of p-S_+q_+ for the inner physical field in hidden fluid is made.

For an entire homogeneous test T the previously paid open-path identity is

    integral_c T omega = W_T(c(1))-W_T(c(0))
          -(i I_T/(2pi)) Delta_c log(z-a0),
    I_T=integral_Gamma- q_- T ds=integral_Gamma+ q_+ T ds.       (7.6)

Equations (7.4)-(7.5) specify the additional source transitions when expressions from distinct sides are compared; their periods cannot be removed by declaring c closed on a different refined lift. Integrating a local crossing balance against the original incoming submeasure would still require integrability of its endpoints, actual sheet increments and exits before exchanging integrals. No such uniform bound follows from the local radii or frozen multiplicities.

The full forced identities remain separate: (partial_z partial_w+kappa)(U#-hU)=-h'U_w, L(ph)=4 eta p h', and d alpha(U,ph)=2 eta p h'U dz wedge dw in the inherited convention. Neither restricting to a zero graph nor using a continuation kernel erases their ambient volume, cut or endpoint terms.

Thus the global test also stops at a precise unpaid implication: a legal source-compatible crossing plus its inherited path balances implies zero contribution of the old SAME-S angular ends. The local comparison (7.2) instead retains their mass, while the original-source terms needed for an incompatibility remain (7.4)-(7.6). No positive difference is obtained from the equal two-wall radiation quantities or the compact physical source-difference identity.

## 8. Actual C feedback received after the initial derivation

The first working draft through Section 7 and its pending-review wording were saved to native memory before the newly delivered C proof bodies were read. That complete public draft text remains in runtime/R007_PROOF_MEMORY_RETURN_004_INITIAL.json; this is a preserved API response, not an attestation that shell text transport retained the original file's line-ending bytes. The update here is prospective.

The C packet is now FROZEN_READY. All 50 bound files matched their supplied hashes and byte counts. The report FIRST_REPORT_004.md, SHA256 7a1ad3b659e18a5fcf26481ea98dfa1429b46e81746a851d2c0e02396c1125fa, was frozen at 2026-10-18T17:19:46.3830054Z, before C read MAIN003 and before any later A004 response/review. This main subsequently fully read its report, exact scope, read ledger and separately frozen route challenge. No model call was made to C from this role.

C found no unsupported implication within the exact qualified A004 local statements. Its AUDIT_FINDING_ONLY scope is: the quadratic/cubic jets; original-mu coverage only on the explicitly good regular Delta-zero restrictions; local finite history correspondence; vertical-history and projected singular equations; the two OPEN-ARC sectors and their prescribed-lift full-field consequences; the polynomial diagnostic only in its nonphysical setting. The original report explicitly leaves measurable noninterval singular sets and noninterior P-zero contacts unremoved. It does not newly audit all good-factor exceptional sets or the R005 C chain.

This main agrees with those qualifications for the reconstructed formulas (2.1)-(3.6). No new repair was needed to those statements. The report does NOT review this main's subsequent scalar discriminant calculations (4.1)-(5.5) or mass comparison (7.1)-(7.3). They remain AUTHOR_RESEARCH, with the displayed local hypotheses and open steps. R1's exact B002 finding remains a distinct local AUDIT_FINDING_ONLY object.

The separate NONLEADING_ROUTE_CHALLENGE_004.md, SHA256 2267899b70f7cc8c9b835838d1669b4fd603287e28761b3610ebea90386c31d7, was written after C froze its first report. It reconstructs MAIN003's cut connector, plane coefficient, full source pairing and actual-tangent prolongation. It identifies their actual cancellations rather than inferring failure from the end of an author turn. It recommends a bounded freeze of those exhausted mechanisms, leaving open any genuinely different source input.

This main's response adds the concrete source-specific test C requested: (4.1) computes the full state drift; (4.8) and (5.4) compute the nonzero critical-center speeds; (4.9)-(4.10) and (5.5) exhibit the remaining division. The independent route challenge's global objection is also paid as a diagnostic calculation by (7.1)-(7.3), without equating the auxiliary exit kernel to the original global harmonic measure. Thus the new calculations sharpen, rather than remove, the two actual debts.

No full M/N2 or original CB2D candidate exists. Exactly one larger first open arrow is retained: the complete original two-wall source system excludes the positive-mass mixed witness on the SAME S and ORIGINAL mu, with the singular, continuable and other unremoved endpoint sectors all accounted for.

The proposed next decision is to freeze the now tested connector/reanchoring and finite-type-to-regular-lift mechanisms at these exact limits, unless a separately supplied actual-source input pays a specific term in (4.3),(4.10),(5.5) or (7.4)-(7.6). This is a bounded mechanism decision, not a whole-round control action or an automatic next round. The readiness metadata also records B_SOURCE_CLASS_003 as PENDING; its mere task description is not a new result, and no conclusion about its eventual proof is made here.

## 9. Reproduction and dependencies

Recompute the explicit J history first, at fixed field variables, then restrict to the moving root. The displayed PDE, endpoint derivative, and two phase equations suffice for Sections 2-6; the original log/reference/period data remain in the initial full histories. The finite scalar factors use only interior implicit-function contractions, contour root counts and Taylor division on fixed smaller field disks, not a global algebraic curve or proper map.

The same-source/S/mu entrance and its regular-collar restrictions are reused by exact hashes in READ_LEDGER_004.json. The local full-field consequence depends on exact A001 and final A002 at their scoped review boundaries, not on an assumed analytic inner wall. The historical period identity (7.6) is used only for its paid entire homogeneous tests; the ph forcing is displayed separately. The elementary Poisson comparison is derived in Section 7 rather than imported as an unexamined global theorem.

Native theorem retrieval and one primary-source web query were saved as their actual returns. Their snippets do not supply a theorem for the complete source DAE, and no external result or unseen external proof is imported. The returned finite-dimensional or already-holomorphic-parameter descriptions cannot replace the missing regular lift established here as an unpaid step.

All good-factor failures, possible corners and nonregular arrivals are retained. The argument produces no radiation sign on a mixed graph, no equality of the distinct q densities, no deletion of the connector K, and no removal of resonant kernels or hidden fluid. Main author calculations and review findings remain separately labelled in CONFLUENCE_003.md and RESULT_004.md.
