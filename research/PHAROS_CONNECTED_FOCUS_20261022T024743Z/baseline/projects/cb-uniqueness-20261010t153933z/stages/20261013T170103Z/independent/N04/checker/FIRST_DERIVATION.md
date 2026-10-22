# N04 first full reconstruction — UNVERIFIED advice

Recorded after the complete frozen N04 candidate (all 501 lines) and the complete
2abf707933a28273 baseline statement/proof (proof lines 1–762, including addenda
A–D) were read, and BEFORE opening either MAIN11 or MAIN12. Clock immediately
before recording: 2026-10-13T20:04:17Z. This is not blind: N04 itself names and
reproduces the alternative Main12 converse at lines 276–299. No standalone N03,
MAIN11 or MAIN12 body has yet been read by this checker.

Frozen candidate SHA256:
852a4eb63fffbb693e708e0da45762f55d635b1ca3e5734b7e5c90ccb431003b.
The live fact_get attempt returned `Error executing tool fact_get`; the explicitly
permitted stage baseline/native/2abf707933a28273.json was used in full instead.
This note neither reaccepts the carrier nor accepts N04.

## Reconstruction

All pairings are linear first. X_j=H^{-1/2}(Gamma_j), Y_j=H^{1/2}(Gamma_j).
N_j^±:Y_j→X_j, P:Y_-→Y_+, P^dagger:X_+→X_-, Lambda_j:X_j→Y_j.
J:X_+→Y_+ is the positive imaginary-frequency isomorphism; no real layer
inverse is used. The shell normals are -nu_- and +nu_+.

1. Dirichlet regularity makes every e∈E smooth up to the complete shell
boundary. The identity ||grad e||²=k²||e||² and compact H¹_0→L² embedding
make E finite dimensional with all multiplicities. For the zero extension,

    L(1_Omega e)=q_e delta_Gamma_- - r_e delta_Gamma_+.

Since L S_j^+rho=-rho delta_Gamma_j, subtraction from
S_+^+r_e-S_-^+q_e gives an entire outgoing homogeneous field, hence zero.
This proves S1 on every component and both complementary regions.

2. Green's identity on the entire Omega, with the outgoing complete inner
Dirichlet solution w_-^+[f], gives

    <r_e,Pf>-<q_e,f>=0, hence P^dagger r_e=q_e.

The outer trace of S1 gives Lambda_+r_e=P Lambda_-P^dagger r_e.
The J-adjoint is B*=J^{-1}(Lambda_+-P Lambda_-P^dagger), so r_e∈ker B*.
If r_e=0, the displayed pairing gives q_e=0, and S1 gives e=0. This is
component-safe and does not suppose a component reaches Gamma_+.

3. Conversely let B*rho=0, sigma=P^dagger rho, and
w=S_+^+rho-S_-^+sigma. Its outer trace is zero and exterior uniqueness
makes w=0 in G_+. Single layers have exterior-minus-interior derivative
jump minus their density. Hence the shell outer derivative is rho. At
Gamma_- write t for the common trace, a for its shell derivative in nu_-,
and b for its material derivative. Then a-b=sigma. Green against the
complete inner outgoing solution gives

    <rho,Pf>-<a,f>+<t,N_-^+f>=0,
    <b,f>=<t,N_-^+f>.

The DtN dual adjoint is (N_-^+)^dagger=N_-^-: Green between an incoming
solution with trace t and the conjugate of an outgoing solution with trace
f has two incoming factors at infinity, whose Wronskian tends to zero.
The exterior-boundary normal is -nu_-. Thus b=N_-^-t. Glue the actual
material restriction w|D_- to the incoming exterior solution w_-^-[t].
BOTH trace and normal agree. The result is locally H¹, globally solves
Lz=0, and is incoming. Entire incoming uniqueness gives z=0. Consequently
t=b=w|D_-=0, the shell restriction lies in E, and q_e=sigma, r_e=rho.
This proves the asserted inverse and smoothness of the kernel density;
an inner Dirichlet eigenmode has not been discarded on its trace alone.

4. The candidate's alternative can also be reconstructed. The separated
kernel identity P Lambda_-sigma=(S_-^+sigma)|Gamma_+ has dual adjoint
Lambda_-^dagger P^dagger rho=(S_+^-rho)|Gamma_-. If R is the FF4 far
field of w, R=0 by the exterior result, and

    (S_+^+-S_+^-)rho-(S_-^+-S_-^-)sigma=i alpha H R=0.

Thus w has zero inner trace. Its material restriction remains a POSSIBLE
Dirichlet eigenmode z. The already proved forward map for the shell gives
q_e=P^dagger r_e=sigma, while the jump gives q_e-partial_nu_-z=sigma.
Therefore the full normal derivative of z vanishes too. Zero extension
then kills z. This is the complete resonance compensation.

5. The FF4 outgoing representation has kernel
f partial_nu e^{-ik theta.y}-(N_j^+f)e^{-ik theta.y}. Its angular dual
gives G_j^dagger g=(partial_nu_j-N_j^-)Hg. Exterior flux gives

    Im<N_j^+f,f>=k||G_jf||²/(16 pi²)=gamma||G_jf||²,
    N_j^+-N_j^-=i alpha G_j^dagger G_j,
    q_j[g]=(partial_nu_j-N_j^+)Hg
          =G_j^dagger(g+i alpha mathcal F_jg).

These identify the complete conormal source, not just an underdetermined
real-layer trace equation. They retain real-frequency interior resonances.
The far-field kernels and angular derivatives of G_jf are smooth with
bounded trace-space estimates. H sends angular distributions continuously
to smooth Helmholtz fields on compact spatial sets. These facts extend
the identities, including all factorizations at delta_d, without treating
delta_d as L² or requiring bounded L² cap norms.

6. With U=i alpha T*, V=T A, I-UV=M and I-VU=mathcal S_+. Hence

    M^{-1}=I+U mathcal S_+^{-1}V.

M and M* are boundedly invertible. For K=mathcal S_+*Delta=T B_c T*,
both unitary identities give

    B_c-B_c*=i alpha B_c*T*T B_c=i alpha B_c T*T B_c*.

Here cancellation uses injectivity of T and density of range(T*), not
surjectivity. The two identities imply ker B_c=ker B_c*. Since B_c=M*B,
ker B=ker B_c=M^{-1}ker B*, proving M ker B=ker B*=N and dim ker B=m.

7. For the prescribed matching unit plane, Rellich gives the common field
on G_+. Its shell restriction e is nonzero by continuation on connected
G_- and entire outgoing uniqueness. The physical sources are q=q_-[delta_d]
and r=q_+[delta_d]. The full extensions satisfy

    L(1_{G_-}U_-)=q delta_Gamma_-,
    L(1_{G_+}U_+)=r delta_Gamma_+,
    U_j[delta_d]=p-S_j^+q_j in G_j,
    S_j^+q_j=p throughout D_j.

These follow from global distributional source cancellation and entire
outgoing uniqueness, not interior Dirichlet uniqueness. The FF4 source is
F(theta)=-integral exp(-ik theta.y)q_j(y)dS_y. Since
Phi^+-Phi^-=i alpha integral exp(ik theta.(x-y))dtheta, one gets
HF=-(S_j^+-S_j^-)q_j/(i alpha). Consequently b=p+i alpha HF and
U_j=b-S_j^-q_j. The same q_j is the incoming source of b.

At the outer wall z_d=T*delta_d is the incoming source of p, whereas

    r=z_d+i alpha T*F=M z_d, Bz_d=0, F=-T A z_d.

F≠0 by the nonzero plane on the wall; injectivity of T* on L² then gives
r≠z_d. From P^+p_-=p_+ and P^-b_-=b_+,
i alpha c=(P^--P^+)b_-. Finally H_+-PH_-=JBT* gives

    c=JBT*F=JBr/(i alpha), Delta F=TBr/(i alpha).

No step gives Br=0 from B*r=0.

8. For the next entire incident a=HF retain both outgoing sources

    r_a=T*(F+i alpha mathcal F_+F),
    q_a=G_-^dagger(F+i alpha mathcal F_-F).

The shell field v has traces (0,c) and nu-conormals
(q_a,r_a+N_+^+c). Its complete Green representation is
S_+^+(r_a+N_+^+c)-D_+^+c-S_-^+q_a. Testing with any f∈E gives
integral c conjugate(r_f)=0. Shell and outgoing exterior energy give

    gamma||Delta F||²=-Im integral conjugate(c)r_a
                    =Im(Delta F,mathcal S_+F).

The last identity uses <r_a,c>=(mathcal S_+F,Delta F) and is exactly the
expansion of ||mathcal S_-F||²=||mathcal S_+F+i alpha Delta F||².
Using r instead of r_a would delete the repeated full response.

9. For every g with Delta g=0 the common shell restriction is in E.
If it vanishes, continuation gives Hg outgoing, hence Hg=0. All spatial
derivatives at zero are polynomial moments of g; spherical harmonics span
the smooth tests in their C-infinity topology. Thus H is injective on
distributions, and K_dist injects into E. The sine identity rewrites U_j[g]
as an incoming response to H mathcal S_jg. Conjugation gives
U_j[C mathcal S_+g]=conjugate(U_j[g]) for common g. It also proves
invariance of K_dist; injectivity gives Theta²=I. Since F_j is smoothing,
Theta preserves K_2. Its values delta_d and delta_-d-i alpha C F are
independent modulo L², giving dim K_2+2≤dim K_dist≤m. Nonzero smooth F
then gives m=2⇒Delta F≠0 and Delta F=0⇒m≥3. No uniqueness follows.

10. The final matrix check is algebraically consistent by hand: with
T=J=I, B=Delta, M=S_+, z=e_1, r=e_2, B*r=0 but Br=(2i/alpha)e_1≠0;
Delta F=(2/alpha²)e_1. It is explicitly outside the physical proposition.

First-pass outcome: no substantive gap identified in the full printed
proposition. Remaining audit work: compare the two named main notes only
after saving this record; verify exact source hashes and record all exposure,
dependencies and unread sources in the final report. All conclusions here
remain nonauthor UNVERIFIED advice.
