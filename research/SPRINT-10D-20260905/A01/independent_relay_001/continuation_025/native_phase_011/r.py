from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s):(p/n).write_bytes(s.encode())
old="If a global smooth pullback operator is defined on the fixed shell, let P be its fixed L^2 projection onto ANY finite-dimensional smooth subspace, including the three base eigenfields. Finite dimensionality gives ||P u_h||_{X_s}+||L P u_h||_{Y_s}<=C||u_h||_{L^2}->0. Hence v_h^perp=(I-P)u_h has X_s norm tending to one and ||(I-P)L v_h^perp||_{Y_s}->0. A bounded complemented inverse Y_s->X_s would force its X_s norm to tend to zero, a contradiction. This is an explicit actual-operator high-frequency test; it does not replace the actual source by an arbitrary load when making a claim about the source. We claim failure of the full inverse only. A selected right-hand side, including the actual normal source, may still have an analytic solution."
new="""If a global smooth pullback operator is defined on the fixed shell, let P be the L2 projection onto any fixed finite-dimensional smooth subspace E1. A general P need NOT preserve zero Dirichlet trace. We therefore enforce orthogonality by compactly supported moment corrections, rather than by subtracting P u_h.

Choose an L2-orthonormal basis e_1,...,e_N of E1, using an inner product linear in its first argument. Since C_c^infinity(shell) is dense in L2, choose fixed psi_j in C_c^infinity(shell) sufficiently close to e_j in L2 that the matrix M_ij=<psi_j,e_i> has ||M-I||<1/2. The usual geometric series gives an inverse with norm at most two. Density here can be proved by first cutting off an L2 function away from the boundary and then convolving with a smooth compactly supported approximate identity; both approximations converge in L2. If E1 is zero dimensional no correction is necessary.

Put m_h=(<u_h,e_i>)_i and d_h=M^-1 m_h. Define z_h=u_h-sum_j(d_h)_j psi_j. Then z_h belongs to C_c^infinity(shell), has EXACT zero Dirichlet trace and is EXACTLY orthogonal to every e_i. Bessel's finite inequality gives |m_h|<=||u_h||_2, so, since all psi_j are fixed smooth compactly supported functions and the coefficients of L are globally smooth,
 ||z_h-u_h||_{X_s}+||L(z_h-u_h)||_{Y_s} <=C||u_h||_2 ->0.
Thus ||z_h||_{X_s}->1 and ||(I-P)L z_h||_{Y_s}->0. Projection is bounded in Y_s since it is finite rank with smooth range. Normalizing z_h gives a sequence in the EXACT complemented Dirichlet domain contradicting a bounded inverse of (I-P)L from that domain onto its complemented Y_s range. This preserves the arbitrary-smooth-subspace quantifier without assuming its elements vanish on the wall.

This is an explicit actual-operator high-frequency test; it does not replace the actual source by an arbitrary load when making a claim about that source. We claim failure of the full inverse only. A selected right-hand side, including the actual normal source, may still have an analytic solution."""
for src,dst in [('N.md','Nr.md'),('P.md','Pr.md')]:
 s=(p/src).read_bytes().decode();assert s.count(old)==1
 put(dst,s.replace(old,new))
put('REPAIR.md',"""# Repair of actual req1 rejection

The fresh actual resp1 verdict is wrong: critical_errors=[], one gap. Its precise reason is that subtraction of a projection onto arbitrary smooth functions need not preserve the Dirichlet domain. The original S/P/req1 and complete response remain unchanged. This is missing proof, not a demonstrated false physical claim.

Nr.md and Pr.md replace exactly that paragraph with a complete compactly supported moment correction. L2 density produces fixed compactly supported test functions whose moment matrix against any finite-dimensional orthonormal basis is invertible. Subtracting their small linear combination makes the high-frequency sequence exactly orthogonal and exactly zero on the boundary. Its X_s norm still tends to one while its complemented L image tends to zero. The original statement's quantifier is retained.

The proposed positive actual-source estimate, drafted while req1 ran, is combined with this repaired proof in the forthcoming req2. Its complete derivation is Z.md. It extends the ACTUAL full moments for |t|(|lambda|+|lambda|^-1)<epsilon and tests its limit using the repaired characteristic barrier. This is neither a repeated unchanged submission nor original Goal completion.
""")
for src,dst in [('S2.md','S2d.md'),('P2.md','P2d.md'),('req2.json','req2d.json'),('bind2.json','bind2d.json')]:
 (p/dst).write_bytes((p/src).read_bytes())
zs=(p/'z.py').read_bytes().decode().replace("(p/'P.md').read_bytes().decode()","(p/'Pr.md').read_bytes().decode()").replace('z.py materializes exact','z1.py materializes exact')
put('z1.py',zs)
exec(compile(zs,str(p/'z1.py'),'exec'),{'__file__':str(p/'z1.py'),'__name__':'__main__'})
print('preserved req1; repaired exact domain membership; req2 ready')
