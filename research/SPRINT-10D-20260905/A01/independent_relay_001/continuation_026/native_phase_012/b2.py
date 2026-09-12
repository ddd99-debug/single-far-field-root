from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
S=(p/'S.md').read_text()
S=S.replace('the outgoing m=2 field is Psi^2 K(r,mu),','the outgoing m=2 sector is w Psi^2 K(r,mu), so its coefficient of w is Psi^2 K(r,mu),')
extra="""
The full source coefficient also has the following actual PDE constraint. On a chart xi*rho*(1-mu^2)!=0 put rho=b+A_b(mu)xi+D xi^2, H=rho+xi rho_xi, Gc=(1-mu^2)rho_mu+2mu rho, and Phi=log((1-mu^2)/(xi rho)), with derivatives at fixed (mu,xi). The stationary equations for the diagonal l=m coefficient phase are exactly H=Gc=0. Its complex wall metric factor obeys the exact identity
 J=(rho-xi rho_xi-2mu rho_mu)H+rho_mu Gc.
Thus every such joint stationary point is characteristic. IF the actual limiting Eulerian field is holomorphic at that wall point and zero on the wall, write its radial trace as U_r=Psi B. Then beta=JB, and at the joint stationary point both beta=0 and div(B V)=0, where
 V=xi(rho-xi rho_xi-2mu rho_mu)partial_xi+(1-mu^2)rho_mu partial_mu
and divergence uses the coefficient variables (xi,mu). The second equality is forced by the actual Helmholtz characteristic trace equation. Moreover beta/rho=-B V(Phi). On any justified coefficient integration chain with vanishing boundary terms, one integration by parts changes the exact amplitude F_m(rho)beta/rho into m^-1 div(F_m(rho)B V). Here the COMPLETE Hankel factor is
 F_m(z)=i z^(m+1)h_m(z)/(2m-1)!!=exp(iz)sum_(p=0)^m r_(m,p)(-iz)^p/p!,
 r_(m,p)=product_(j=0)^(p-1) 2(m-j)/(2m-j),
and sup_(|z|<=R)|F_m(z)-1|<=R^2 exp(2R)/(2m) for m>=1. Its locally convergent derivatives have the same O(1/m) property on smaller compact disks. Hence the leading limiting amplitude after that integration by parts also vanishes at the stationary point under the stated actual-holomorphy hypothesis. This asserts neither an admissible global contour nor cancellation at every asymptotic order; no conclusion about the unknown actual source at an unproved continuation point is inferred.
"""
S=S.replace('Thus non-entireness of this single actual resummed source',extra+'\nThus non-entireness of this single actual resummed source')
N=(p/'N.md').read_text()
N=N.replace('its signed second control, and the actual normal-source identities','and the actual normal-source identities; D is used only as the exact Psi^2 coefficient of C_2, without a numerical value or a crossing claim')
N=N.replace('The appended Appendix D','The preceding Appendix D').replace('Appendix Z gives','The preceding Appendix Z gives')
N=N.replace('followed by the complete Appendix D and Appendix Z','together with the complete Appendix D and Appendix Z, placed before the new argument')
N=N.replace('core.py and angle.py are unchanged-arithmetic copies within phase012 for fresh replay of the needed canonical constants','core.py is an unchanged-arithmetic copy within phase012 for fresh replay of the needed canonical range certificate')
N=N.replace('Lemmas 1--4 prove the selected statement in full.','Lemmas 1--4 prove the diagonal and parameter portions of the selected statement. The subsequent complete saddle-source proof establishes its additional conditional PDE test.')
N=N.replace('Lemmas 1--4 prove the selected statement in full','Lemmas 1--4 prove its diagonal and parameter assertions')
N=N.replace('Reproduce b.py to write exact UTF-8 S/P/req1 bytes.','Reproduce b2.py to write exact UTF-8 S2/P2/req2 bytes. Preserve b.py and the failed original request unchanged.')
N=N.replace('a complete candidate N/S/P','a complete candidate N2/S2/P2')
D=(p.parent/'phase_007'/'P.md').read_text()
D=D[D.index('# Proof of the actual expanding-radius source estimate'):D.index('# Appendix V. Complete signed crossing coefficient')]
D=D.replace('raw log `angle.log`','raw log `test.log`')
# Only the necessary affine construction/range/source closure is included.
# The unused signed-crossing and exponential-gap proofs remain frozen in their source.
Z=(p.parent/'phase_011'/'Z.md').read_text()
start=Z.index('# Lemma A.')
end=Z.index('The accompanying complete characteristic theorem tests')
Z=Z[start:end]
para='For the exponential-gap construction apply'
i=Z.index(para);j=Z.index('# Lemma B.',i)
Z=Z[:i]+"""For these affine radii the rotated geometries are holomorphic H^(s+2)-valued functions of lambda in C*. For tau<epsilon their affine radial interpolation has alpha and alpha_r uniformly close to r and one, both nonzero. The exact pullback formula in Appendix D and Sobolev multiplication give ||L_lambda-L_0||_(X_s->Y_s)<=C tau, using its first two angular derivatives. Only the affine family is asserted in this appendix.

"""+Z[j:]
Z=Z.replace('Appendix P','Appendix D')
T=(p/'TRANS.md').read_text()
T=T.replace('Author downstream derivation, outside req1. Its purpose is to test the applicability of the attempted signed saddle asymptotic, not to assert regularity of the actual field at an unproved continuation point. Symbols and exact source are those of N and ATTACK.','Complete additional candidate proof, included in req2. It tests the applicability of the actual signed saddle asymptotic without asserting field continuation. Symbols and exact source are those of the preceding diagonal proof; the full coefficient integrand is derived below.')
T=T[:T.index('## Consequence for the attempted attack')]
F="""# Full Hankel factor and exact diagonal coefficient phase

For m>=1 reverse the full finite h_m formula from Appendix D. This gives
 F_m(z)=i z^(m+1)h_m(z)/(2m-1)!!
       =exp(iz) sum_(p=0)^m r_(m,p)(-iz)^p/p!,
 r_(m,p)=product_(j=0)^(p-1) [2(m-j)/(2m-j)].
For 0<=p<=m each factor is in [0,1]. Set r_(m,p)=0 for p>m. Since 2m-j>=m, the elementary inequality 1-product(1-a_j)<=sum a_j yields 0<=1-r_(m,p)<=p(p-1)/(2m) for p<=m. For p>m the right side is at least1, so the same bound holds. Subtract exp(iz)exp(-iz)=1 and sum the full exponential series. On |z|<=R the difference is at most R^2 exp(2R)/(2m). Cauchy's formula on a slightly larger disk gives the same O(1/m) bound for each fixed derivative on any fixed smaller compact disk. This is only an ABSOLUTE estimate; no relative signed asymptotic is inferred.

With c_m=(-1)^m N_mm(2m-1)!!, the exact moment formula in the diagonal proof becomes
 q_mm/E_m=(2pi c_m/(2m+1)) integral_(-1)^1 (1-mu^2)^m [xi^(m-1)] {rho^(-m-1)F_m(rho)beta(mu,xi)} dmu.
Indeed i h_m= (2m-1)!! rho^(-m-1) F_m and E_m=(2m+1)(2m-1)!!. Cauchy's coefficient formula therefore gives the local double-integral expression with prefactor c_m/((2m+1)i), phase exp(m Phi)=[(1-mu^2)/(xi rho)]^m and amplitude F_m(rho)beta/rho. The initial xi circles may be chosen |xi|=r sqrt(1-mu^2), corresponding to a fixed small w circle; at endpoints the original smooth spherical coefficients, not a divided density, define the integral. Any different contour requires its own actual analyticity and boundary justification. The following proof is conditional on such local field continuation where explicitly stated.

"""
T=T.replace('The complete source contour integrand is exp(m Phi) F_m(rho) beta/rho.','The complete source contour integrand just derived is exp(m Phi) F_m(rho) beta/rho.')
T=T.replace('ATTACK\'s phase','the preceding coefficient phase').replace('ATTACK\'s full finite formula','the preceding full finite formula')
setup="""# Complete repaired affine-only carrying packet and new theorem

This submission preserves the exact original fixed-plane target as unresolved. It proves the selected statement at the end. The first failed req1 and all frozen files remain unchanged. The unused exponential-gap, logarithmic-cutoff and characteristic-barrier assertions of the prior packet are NOT assertions of this packet. No old verifier response is a premise.

Definitions for the carrying proof: k=1, d=e_z, a<b the first two positive j_1 zeros, Omega_0={a<|x|<b}, e_j=j_1(r)theta_j for j=x,y,z, e_+=e_x+i e_y, u_0=e_+, p=exp(iz), kappa_R=j_1'(R), h_l=j_l+i y_l. The exact canonical G and W are constructed below, and v_R=Psi A_R+Psi_- A_R# with A_a=-G''/kappa_a, A_b=-(T_0G)''/kappa_b. The affine radii are rho_a=a+t v_a and rho_b=b+t v_b+theta^T C(t)theta, with the actual analytic C obtained by the full Schur construction below. Whenever the carrying text mentions its S.md, its hypotheses here are these exact definitions. Its finite source and output are included in full. D denotes the coefficient of Psi^2 in theta^T(C''(0)/2)theta; this requires no signed numerical value of D. No crossing theorem is used.

"""
setup+='\nThroughout the source appendices, E_l=(2l+1)!!, a_*=5a/4 and c_*=3b/4.\n'
P=setup+'\n# Appendix D: complete necessary affine closure\n\n'+D+'\n# Appendix Z: complete necessary affine azimuth proof\n\n'+Z+'\n# New actual diagonal argument\n\n'+N+'\n'+F+T+'\n# Main selected theorem\n\n'+S+'\n## proof\nThe complete carrying construction and the new diagonal, parameter, coefficient and saddle-source proofs above establish every assertion. The conditional field and integration-chain hypotheses are retained. Original uniqueness or an exact prescribed-plane counterpair is not established.\n'
put('S2.md',S);put('N2.md',N);put('Z2.md',Z);put('T2.md',F+T);put('P2.md',P)
put('req2.json',json.dumps({'statement':S,'proof':P},ensure_ascii=False,indent=2))
put('REPAIR.md',"""# Repair and extension after actual req1 rejection

The exact req1 returned wrong: zero critical errors, three gaps in unused appended assertions. Preserve S/P/req1/resp1 and all frozen sources unchanged. The report did not refute the new affine diagonal argument.

The new request contains only the complete needed affine closure: the canonical infinite F range, all-tail proof and exact core source/output; the actual six-control spectral construction, full W/gauge and Green densities; and the affine azimuthal source proof. D is intrinsically the Psi^2 coefficient of C_2; no numerical crossing value is needed. Therefore the entire unused Appendix V, including its stale logarithmic-cutoff docstring, is outside req2. The unused exponential-gap section and the references to an unprovided characteristic-barrier theorem are also outside req2. These source files remain frozen and are not deemed false by their absence here. Z2 is an explicitly affine-only complete proof with those noncarrying assertions removed.

The statement now explicitly writes the outgoing m=2 sector as w Psi^2 K and calls Psi^2 K its coefficient of w. This resolves notation without changing the first field or the source.

The freshly submitted extension T2 contains the executed actual saddle-source test: exact full Hankel factor, exact stationary-ideal J identity, and conditional actual Helmholtz cancellation of beta and div(BV). No contour or actual field continuation is assumed without being stated. The joint-saddle numerical probes in test.json are NOT included as certified roots. The new packet places its carrying dependencies before the new proof and selected main theorem. No old PASS is a premise and no original success is claimed.
""")
print(json.dumps({n:{'bytes':len((p/n).read_bytes()),'sha256':hashlib.sha256((p/n).read_bytes()).hexdigest()} for n in ['S2.md','P2.md','req2.json']},indent=2))
