# B2-SOURCE/v2: actual finite forcing, full tube bound and failed exact transport

Object: exactly DERIVATION_004_FINITE_REPROFILE.md, normalized k=1, d=e3, coefficient-one p=exp(i z), fixed Sigma=partial B10. This is a construction attempt with a precise failure, not a correction theorem. Both complete own-domain fields U_j=p+s_j are retained. No field is evaluated in the opponent's solid.

## 1. Actual chamber, both finite tunnels, both exterior problems

Cut each bore at z=+/-2 and +/-4. The chamber is its own fluid bore |z|<2; each tunnel is its own bore 2<|z|<4. The remaining exterior includes EVERY outer wall, both remaining bore pieces, all transitions, the whole cap rounding and infinity. All these regions are connected, with transverse disk edges on the real wall. The trace spaces at each port are the true quotient energy spaces X=H00^(1/2)(disk), including integral |f|^2/dist(f,edge). No full-disk constant is silently treated as a zero-edge trace.

Let C_j be the full chamber Cauchy relation on its two inner disks; at k^2=1 it retains the entire Dirichlet kernel and compatibility annihilator. Let T_j be the full two-end tunnel conormal matrix, direct-summed for upper and lower tunnels. Its blocks T_j^{ff},T_j^{fg},T_j^{gf},T_j^{gg} are maps of the actual edge spaces, never finite matrices of selected transverse modes. Let Lambda_Ej^+ be the complete outgoing exterior conormal map, and b_j the conormal of the exterior's actual unit-p solution with zero values at its ports and real walls. The two b_j and exterior maps are different, fixed by their own geometry; neither is an adjustable load.

The exact source problem is

    (f_j, -T_j^{ff} f_j-T_j^{fg}g_j) in C_j,
    T_j^{gf} f_j+(T_j^{gg}+Lambda_Ej^+)g_j+b_j=0.       (F1)

Conormal signs are outward from each subdomain. All-port equality and cancellation glue in H1, including the edges, by the local energy proof in C096 P1-P4; only that gluing mechanism is reused, not its nesting/shared-wall emptiness conclusion. Reconstruction of (F1) is the actual U_j, with the full nonhomogeneous outer-sphere condition. Physical equality is ONLY TrSigma(U1-U2)=0, not equality of unrelated port traces.

This exact relation alone is OLD interface mathematics. The finite coefficients and the all-mode bound in section 2 are actually computed for this changed object; the source-specific test follows in sections 3-4.

## 2. The tapered tube is paid on its full energy space

For z in [2,4] the actual radii are

    a_j(z)=a_j^0+e^(-z^2)/8,  a_1^0=1/2, a_2^0=9/2.

Pull the tube back by (xi,z)->(a_j(z)xi,z), |xi|<1. In the full weak form the exact metric and mass are

    int [grad_perp u.grad_perp bar(v)
          +a_j^2 (u_z-(a_j'/a_j) D u)
                    (bar(v)_z-(a_j'/a_j)D bar(v))
          -a_j^2 u bar(v)],                         (F2)
    D=xi dot grad_perp.

Equivalently C=[[I+a'^2 xi xi^T,-a a'xi],[-a a'xi^T,a^2]], J=a^2. The mixed metric entries and the mass are both essential. Expanding in the COMPLETE Dirichlet disk basis couples radial indices through D; there is no diagonal truncation. The azimuthal blocks are all retained. Axisymmetry of these actual geometries and p makes their nonzero-m physical coefficients vanish by exterior uniqueness, not by discarding modes in T_j.

An exact all-mode Dirichlet estimate is available. For zero trace on the entire unit cylinder, set

    E0(u)=||grad_perp u||_2^2+(a_j^0)^2||u_z||_2^2.

Axial zero extension and the one-dimensional interval inequality on length 2 give ||u||_2^2 <= (4/pi^2)||u_z||_2^2. The constant-radius form A0 therefore satisfies A0(u,u)>=(1-4/pi^2)E0(u)>(5/9)E0(u).

For 2<=z<=4,

    0<a_j-a_j^0<1/128,
    |a_j'|<1/32,
    a_j/a_j^0<=65/64,
    |a_j^2/(a_j^0)^2-1|<=129/4096.

The first inequality uses e^4>16. The derivative bound uses monotone z e^(-z^2) for z>=2. With |xi|<=1, the transverse, mixed and axial metric differences in the E0 norm are bounded by

    1/1024 + 2(65/64)(1/32)+129/4096 =393/4096.

The mass difference contributes at most (129/4096)(4/pi^2)<516/36864. Thus the ENTIRE difference form has bound

    |(A_j-A0)(u,v)| < (4053/36864) E0(u)^(1/2)E0(v)^(1/2)
                     < (1/8)E0(u)^(1/2)E0(v)^(1/2).

In particular

    Re A_j(u,u) >=(31/72) E0(u).                     (F3)

This pays the full finite tube Dirichlet inverse by <=72/31 in this energy norm. It applies to all transverse and azimuthal modes and to the actual nonconstant radius; no limiting tube or finite modal solver is used. For a common lifted pair of actual port traces, the difference from the cylinder lift has zero boundary and is bounded by (72/31)(1/8) times the comparison solution's E0 norm. Port conormals are then obtained with energy lifts, with their genuine edge norms. The changed physical port areas and conormal pullbacks remain part of (F1).

What (F3) DOES NOT pay: neither chamber inverse at resonance nor the two whole exterior inverses/loads, nor a joint real control range. A prescribed finite set of port amplitudes cannot be inferred from it. It is a standard energy estimate explicitly applied here, not a newly established global feedback gain.

## 3. Exact p-preserving finite coefficient defect

Let Phi(x_perp,z)=(F(x_perp,z),z) be any real orientation-preserving ambient diffeomorphism, identity near Sigma, taking this D1 onto this D2. Radial versions exist as explained in 004. Write M=D_perp F, v=F_z, J=det M, C=J DPhi^-1 DPhi^-T. Direct multiplication and the cofactor divergence identity give

    C e_z=J(-M^-1 v,1),    div(C e_z)=0.

Since p=exp(i z), div(C grad p)+Jp=0. Subtracting the ordinary identity and integrating against whole-domain tests zero on all true material walls gives

    (A^0-A^Phi)p=0.                                 (F4)

Boundary terms cancel at Sigma because Phi is identity there. Tests vanish at the actual wall. This is a WHOLE-domain identity. If one splits into chamber/tube/exterior subdomains, the transformed port conormals and area factors must be retained; one cannot separately delete b_j using (F4).

Take the ACTUAL U1=p+s1, and pull back the ACTUAL U2 by Phi. On D1's reference fluid the full, exact finite difference is

    w=U2 composed with Phi-U1
      =(A^Phi)^-1(A^0-A^Phi)s1,
    TrSigma w=TrSigma(U2-U1)=-R.                     (F5)

The inverse in (F5) is the full fixed-geometry forward inverse with the exact outgoing DtN. It contains all chamber resonances through the complete exterior problem. The field s1 has fixed trace -p on the whole old wall. It is not a chosen complex volume source; (A^0-A^Phi)s1 is generated by the same real Phi that sets the walls and the metric.

Where F=a(z)x_perp, the complete strong pulled Helmholtz operator is

    L_a=Delta_perp+a^2(partial_z^2+1)
        +a'^2(D^2+D)-a a''D-2a a'D partial_z.         (F6)

Its defect from L0 annihilates p. On an actual Helmholtz scattered field it is

    (L_a-L0)s1=-(a^2-1)Delta_perp s1
        +a'^2(D^2+D)s1-a a''D s1-2a a'D(s1_z).      (F7)

This explicitly displays the correlated transverse curvature, shear, second-profile-derivative and mass effects. None has a source-independent sign against the full outer residual. Omitting the last two terms or replacing s1 by a freely loaded separated mode changes the actual finite response.

## 4. A genuine attempted finite matching mechanism and its exact failure

Attempt: exploit p invariance by transporting the whole ACTUAL field through a radial z-preserving Phi, putting V2=U1 composed with Phi^-1. This automatically gives zero on ALL D2 walls, the same coefficient-one incident p, an outgoing scattered remainder and equality outside Sigma. If the coefficient defect in (F5) vanished, it would produce a complete finite matching pair. This proposal was tested on the actual full field, not on a prescribed chamber mode.

It fails for this radial transport class, for a reason involving the source and all radial orders. The supporting argument is:

1. Any smooth axisymmetric Helmholtz solution near the axis has a convergent expansion U(rho,z)=sum_(n>=0) u_n(z)rho^(2n). Its equation gives 4(n+1)^2 u_(n+1)=-(u_n''+u_n). Thus its values on an open axial interval determine ALL transverse Taylor coefficients and the solution on a neighborhood. Analyticity then continues equality through connected common fluid.
2. A radial z-preserving Phi fixes the axis. If V2 were an actual Helmholtz solution, its axis values would equal U1's. Therefore V2 and U1 agree in the common bore. In particular, for fixed z, writing the increasing radial map as F_z, on 0<=rho<b1(z) one has V2(F_z(rho),z)=U1(rho,z)=V2(rho,z). Both arguments of V2 lie in its own disk 0<=rho<b2(z).
3. A nonconstant real-analytic complex-valued function g of rho cannot satisfy g(F_z(rho))=g(rho) for an increasing map fixing zero and mapping the interval endpoint b1 to the different endpoint b2. Near zero choose a real component after multiplication by a constant phase with a nonzero first Taylor coefficient; it is strictly monotone on one side, giving F_z(rho)=rho there. The interval of fixed points cannot stop: at a putative stopping point the first nonzero Taylor term again makes that real component strictly monotone on the right, and monotonicity of F_z puts both arguments on that right side. This extends identity up to b1, contradicting F_z(b1)=b2=b1+4.
4. If the radial function were constant for EVERY z in an open bore interval, the recurrence would make U1 independent of rho there, with U1=A exp(i z)+B exp(-i z). Unique continuation through its own connected exterior and its outgoing remainder force A=1,B=0. Then U1=p, which contradicts its nonempty complete zero wall. Therefore some z has the nonconstant radial function needed in step 3.

Consequently the actual functional (A^0-A^Phi)s1 is NOT zero for every such radial transport of this v2 pair. The exact p cancellation in (F4) does not make the whole physical response invariant. This is a scoped failure of the attempted finite source-transport construction; it is not a theorem that R!=0.

## 5. Exact first unpaid arrow after that failed attempt

To obtain full matching by this finite real geometry one still needs the NONZERO, ACTUALLY GENERATED source in (F5) to be nonradiating after the complete D2 solve:

    TrSigma (A^Phi)^-1(A^0-A^Phi)s1 = 0.              (F8)

Nonzero forcing does not imply nonzero radiation. The trace of a full source solve has a large nonradiating kernel, so section 4 cannot be promoted into an exclusion of (F8). Conversely, its existence as a kernel does not supply this particular correlated source. No estimate shows that the actual b1,b2, chamber relations and all-mode metric terms produce (F8), or a finite contraction toward it. This is the first unpaid physical arrow, not an assumed matching base or generic inverse.

The tube estimate (F3) controls a genuine part of the feedback but cannot bridge (F8): it only bounds the response to KNOWN endpoint data, while the endpoints are jointly generated by (F1) and its two unknown actual exterior loads. The source test here therefore ends as a specific failed finite mechanism plus a paid local operator bound; it has not changed the CB terminal state. Further radius tuning or a finite Schur matrix would not pay the missing arrow.

## Scope and reproduction

All calculations use the exact v2 material, its complete original source, true port spaces and full outgoing scattered part. No floating computation, mode scan, optimization, numerical continuation, eigenvalue tuning, inherited degree or material extension was used. Reproduce (F2)-(F3) from the radial Jacobian and axial interval inequality, (F4)-(F7) from DPhi and Piola, and the transport failure from the full axis Taylor recurrence. The general fixed-domain/gluing principles are reconstructed in the fully read C096 P1-P4 portion; no paper theorem is used without that local derivation. These are author calculations, NOT_SUBMITTED and NOT_FORMALIZED.
