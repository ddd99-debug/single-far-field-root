from pathlib import Path
import re,time,json,hashlib
gen=Path("upstream-rethlas/agents/generation")
mem=gen/"memory/cb3d/original"
refs=gen/"data/cb3d/original.refs"
sha=lambda b:hashlib.sha256(b).hexdigest()
def rec(p):return json.loads(Path(p).read_bytes())
def textof(p):return Path(p).read_text(encoding='utf-8-sig')

EG={r["id"]:r["attempt_summary"]for l in (mem/'proof_steps.jsonl').read_bytes().splitlines() if b'75-EG' in l and (r:=json.loads(l)['record']).get('id') in {'75-EG1','75-EG2','75-EG3'}}

main=r'''# An exponential trace obstruction to meromorphic continuation of a finite axial graph

## Statement

Fix \(k>0\), a unit direction \(d=e_3\), and the incident wave \(e^{ik Z_3}\) with coefficient one. Take a nonempty bounded path connected open sound-soft material with a connected complete compact smooth one-sided embedded boundary, connected exterior and arbitrary allowed topology. Use Helmholtz in the exterior, Sommerfeld radiation and the outgoing term \(e^{ikr}F/(4\pi r)\). As in the appended two-marking theorem, use the continuation of the total and of its physical conjugate, with the same determination of the distances. Put
\[
 Z_1-iZ_2=t^2,\qquad Z_3=t u,\qquad Z_1+iZ_2=b-u^2 .
\]
Assume exactly the centered nonzero graph hypothesis there. In detail, on a disk of \(b\ne0\) missing the projection of the closed material under \(y\mapsto y_1+i y_2\), take a continuous leading square root on that material and the corresponding near-one corrections. On this determination both totals vanish on a graph \(u=G(t^{-1/h},b)\) for all large complex \(t\) on a finite cover. Here \(G\) is holomorphic through the zero parameter locally over the disk, \(h\ge1\) is an integer, and \(g(b)=G(0,b)\) satisfies \(g^2=b\).

Introduce
\[
 x=1/b,\qquad w=ikt/g,\qquad Y=u/g,\qquad
 Y_g(w,x)=G((wg/(ik))^{-1/h},b)/g .
\]
Thus \(Y_g=1+O(|w|^{-1/h})\) on the initial disk in the new coordinates. By a continuation at zero parameter we mean continuation in \(x\) by joint holomorphic germs in \(x,s\) near \(s=0\), with \(s=w^{-1/H}\) for any fixed positive multiple \(H\) of \(h\). One may take any initial branch.

**Conclusion.** No such continuation along a fixed path in \(x\ne0\) can arrive at a punctured neighborhood of zero on which \(Y_g\), after \(x=q^\ell\) for any integer \(\ell\ge1\), is a meromorphic germ in the two variables \((s,q)\) at \((0,0)\). More precisely, even agreement after the path on one open subdisk of the meromorphic representative, at a regular patch of \(s=0,\ q\ne0\), is impossible. The representative is taken on a sufficiently small bidisk so that it is regular at \(s=0\) for every \(q\ne0\) there. Poles depending on \(s\) and indeterminacy at \((0,0)\) are allowed.

This is a restriction on the continuation of the graph itself. We make no claim that every pair of equal columns gives such a graph or that continuation to the reciprocal origin is automatic. The general uniqueness problem remains open.

## Proof

### What is needed from the physical fields

Choose any point \(x_0\) on the initial disk, put \(w=\omega R\) with \(\omega=x_0/|x_0|\), and let \(R\) tend to positive infinity. For any fixed sufficiently large disk \(|x|<K\) containing the continuation path with margins there are holomorphic functions \(B_R(x,Y)\) on this disk times the whole \(Y\)-plane such that
\[
 \begin{split}
 &B_R(0,Y)=0,\qquad
 \sup_{x\in K',\ |Y|\le R^{1/2}}\log^+|B_R(x,Y)|=o(R),\\
 &B_R(x,Y_g)=\exp\{w(Y_g-1)/x\}+O(e^{-cR})
                     \quad\text{near }x_0 .                          \tag{1}
 \end{split}
\]
Here \(K'\) is any compact subdisk, the last estimate is on a fixed open neighborhood, and \(c>0\) may depend on the disk and history. Appendix A proves (1) using the transform estimates of Appendix B. No agreement of physical determinations at newly occupied offsets is used.

We first prove an elementary obstruction to an exponentially accurate monic equation, then use it with a finite product over all inverse images of a rescaled height. This avoids following any moving pole of the graph.

### A monic equation on a shrinking circle

Suppose \(N\ge1,\ 0<b_0<b_1,\ d_0>0\) are fixed. On a neighborhood of the annulus \(R^{-b_1}\le|v|\le R^{d_0}\) let \(a_{j,R}\), \(0\le j<N\), be holomorphic with \(\log^+|a_{j,R}|\le o(R)\) uniformly there. Then for \(|\omega|=1\)
\[
 P_R(v)=e^{N\omega R v}+\sum_{j=0}^{N-1}a_{j,R}(v)e^{j\omega Rv}
\]
cannot satisfy
\[
               \sup_{|v|=R^{-b_0}} |P_R(v)|\le e^{-cR}              \tag{2}
\]
on an unbounded sequence for a fixed \(c>0\). All arguments below may be restricted to such a sequence.

Choose a small fixed \(\gamma>0\) with \(\gamma<b_0/2\). On \(|v|=R^{-\gamma/2}\) the upper logarithm is \(o(R)\). By the maximum principle on the annulus, interpolating in log radius with (2), on \(R^{-\gamma}/2\le|v|\le 2R^{-\gamma}\) one has for all large \(R\)
\[
                  \log |P_R|\le -c_1\gamma R ,
\]
where \(c_1>0\) is independent of sufficiently small fixed \(\gamma\). This follows since the weight of the small circle is at least \(\gamma/(3b_0)\). Truncate the Laurent series of all coefficients to powers from \(-m\) to \(m\), with
\[
             m=\left\lceil C_1\gamma R/\log R\right\rceil .
\]
Choose \(C_1\) large depending only on \(b_1,d_0,c_1\). Cauchy at the two original coefficient radii bounds the discarded tails on this middle annulus by
\(\exp(o(R)-m\min(b_1,d_0)\log R/3)\). Thus the truncated expression is bounded by \(\exp(-c_1\gamma R/2)\), absorbing the \(o(R)\) cost of the exponentials there. These constants can be fixed before taking \(\gamma\) smaller.

Change variables to \(z=\omega Rv,\ L=R^{1-\gamma}\), and multiply the truncated expression by \((z/L)^m\). The result \(P\) is
\[
              (z/L)^m e^{Nz}+\sum_{j<N}p_j(z)e^{jz},
                 \qquad\deg p_j\le 2m.
\]
On the disk \(|z-L|\le L/4\) its upper logarithm is \(\le -c_1\gamma R/3\), since \(m=o(R)\). Apply
\[
              \mathcal D=\prod_{j=0}^{N-1}(\partial_z-j)^{2m+1}.
\]
Only the first term survives. At \(z=L\) the value is at least \(e^{NL}\), by expanding the shifted factors \((\partial_z+N-j)^{2m+1}\) on the monomial, all contributions being nonnegative. On the other hand with \(n=N(2m+1)\), Cauchy and the absolute coefficient sum give
\[
 |\mathcal D P(L)|\le
 e^{-c_1\gamma R/3}(1+N)^n\max(1,4n/L)^n .
\]
Here \(n\le 3NC_1\gamma R/\log R\) eventually and \(\log^+(4n/L)\le2\gamma\log R\). For sufficiently small fixed \(\gamma\) this tends to zero. This contradiction proves the obstruction.

### The reciprocal origin

Suppose the forbidden continuation exists. In the final chart write
\[
             f(s,q)=\frac{Y_g(s,q^\ell)-1}{q^\ell} .
\]
This is a meromorphic germ at \((0,0)\), \(f(0,q)=0\) for \(q\ne0\). In (1) take \(s=(\omega R)^{-1/H}\) with the fixed choice of branch. For any fixed sufficiently small \(r_0>0\), on \(|q|=r_0\) we have
\[
 \big| B_R(q^\ell,1+q^\ell f(s,q))-e^{w f(s,q)}\big|
                  \le e^{-c_2 R},                                  \tag{3}
\]
with a possibly smaller \(c_2>0\). Indeed on all fixed compact continuation charts away from the reciprocal origin the graph remains \(1+O(|s|)\) by the identity theorem at \(s=0\). Both terms are bounded by \(e^{o(R)}\). A small disk of exponential accuracy propagates to any fixed finite chain of overlapping disks by the three circles inequality, using a larger disk of this subexponential bound at each step. This applies in the \(x\)-coordinate along the path and then the \(q\)-coordinate on any fixed closed subannulus of the final regular patch. Use finitely many disks for the circle. The parametrization \(q\mapsto q^\ell\) need only be locally invertible there.

If \(f\) is holomorphic at \((0,0)\), both functions in (3) are holomorphic inside the circle and \(f(0,0)=0\). At \(q=0\) the first term vanishes while the second has modulus at least \(e^{-o(R)}\). This is impossible by the maximum principle.

Otherwise write \(f=A/D\) with holomorphic germs and \(D(0,q)\) not identically zero, cancelling any common powers of \(s\). Such cancellation suffices by regularity at generic \(q\ne0,\ s=0\). In the expansion
\[
                       f(s,q)=\sum_{j\ge1} f_j(q)s^j
\]
at fixed \(q\ne0\), the coefficients are meromorphic at zero by division of series. At least one has a pole. Indeed, if all were holomorphic at zero, Cauchy bounds on a fixed small \(q\)-circle and the maximum principle would give normal convergence on a bidisk about \((0,0)\) with that same \(q\)-radius. The resulting equality after multiplication by \(D\) would make \(f\) holomorphic as a germ.

Take the first pole index \(j\), and put
\[
 f_0(s,q)=\sum_{1\le i<j} f_i(q)s^i,\qquad
 f(s,q)=f_0(s,q)+s^j\,N_0(s,q)/D(s,q).
\]
The numerator \(N_0\) is holomorphic by the vanishing of the first \(j\) coefficients of \(A-D f_0\) for \(q\ne0\), hence also at zero. Let \(d=\operatorname{ord}_{q=0}D(0,q)\). Then \(d\ge1\), and
\[
        N_0(0,q)/D(0,q)=C q^{-m}(1+O(q)),\qquad C\ne0,\quad
                       1\le m\le d .
\]
Shrink \(r_0\) so \(D(0,q)/q^d\) is nonvanishing on the closed disk and all the available holomorphic germs are defined with margins.

Fix \(0<\alpha'<1/(H(d+1))\) small. Throughout
\(R^{-\alpha'}\le|q|\le r_0\) the denominator stays bounded below by \(c_3|q|^d\), since its change is \(O(R^{-1/H})\). Hence \(f=o(1)\) there. By (1), the difference in (3) on the smaller circle has upper log \(o(R)\). For a fixed \(0<\alpha<\alpha'\), interpolation in log radius with (3) gives the same exponential accuracy, with smaller constant, throughout
\[
             c_4 R^{-\alpha}\le|q|\le C_4 R^{-\alpha}              \tag{4}
\]
for every fixed \(0<c_4<C_4\). On this ring, \(N_0(s,q)/D(s,q)=C q^{-m}(1+o(1))\) uniformly, using the orders \(d-m,d\) and the same perturbation estimate.

Define
\[
     b_0=j/H-\alpha m>0,\qquad b_0<b_1<j/H,\qquad d_0=1/4 .
\]
For \(R^{-b_1}\le |v|\le R^{d_0}\) the holomorphic equation in \(q\)
\[
                   vD(s,q)-s^j N_0(s,q)=0                         \tag{5}
\]
has exactly \(d\) roots inside \(|q|<r_0\) counting multiplicities and none on its boundary. Indeed after division by \(v\) it is a uniform perturbation of \(D(0,q)\) on the circle. For \(|v|=R^{-b_0}\) at least one root lies in (4), with \(D\ne0\) there. To see this, on scaling \(q=R^{-\alpha}Q\), the ratio \(s^j N_0/(vD)\) is a nonzero coefficient of modulus \(|C|\) times \(Q^{-m}(1+o(1))\). Choose the two fixed radii so that the leading modulus is greater than two on the inner circle and less than one half on the outer. The change of winding of the ratio minus one gives \(m\) roots in the ring.

Use all \(d\) roots of (5), including any coincidences, in
\[
  P_R(v)=\prod_{q_i}
  \left[e^{wv}-
       e^{-w f_0(s,q_i)}
       B_R\big(q_i^\ell,\,1+q_i^\ell(f_0(s,q_i)+v)\big)\right].       \tag{6}
\]
Each expression following the minus sign has modulus \(\le e^{o(R)}\) on the entire specified annulus since \(f_0=O(|s|)\) and the height argument lies within \(R^{1/2}\). Thus (6) is a monic polynomial in \(e^{wv}\) of degree \(d\) with all other coefficients holomorphic in \(v\) and bounded by \(e^{o(R)}\). For holomorphy, each power sum of the second expressions is the integral of its corresponding holomorphic power times the logarithmic \(q\)-derivative of the left side of (5), on the fixed \(q\)-circle divided by \(2\pi i\). Apply Newton's identities. This argument requires no choice of labels or generic splitting.

On \(|v|=R^{-b_0}\) the root in (4) has \(f=f_0+v\), so (3) propagated to (4) makes its factor in (6) exponentially small. Every other factor has upper logarithm \(o(R)\) there. This contradicts the monic obstruction with \(N=d\), completing the proof subject to (1). In particular the loss from angular truncation in the monic argument is handled even when there is no power saving in the subexponential bound of (1).

### Appendix A. The sectorial amplitude in (1)

We give the needed version of the endpoint calculation of the native author records 75-EG1 to 75-EG3. Only the outgoing sign and one fixed ray \(w=\omega R\) are needed. In this appendix \(F(\lambda,b,u)\) denotes the coefficient transform of the correction, distinguished by its arguments from the far pattern. All references to the two-marking theorem below refer to the full text in Appendix B (R2425), including its internal appendices. In this notation \(T=ikt,\ W=T/g=w,\ x=1/b,\ Y=u/g,\ U=Tg=W/x\).

#### Order of the continued transform
'''
sine=r'''For the sine part use the plane integral at the end of the main proof in R2425. Here are details of the finite harmonic formula. Up to a fixed scalar the degree \(n\) radial multiplier is obtained by applying \(H_n(\partial_Z)/(ik)^n\) to \((e^{ikr}-e^{-ikr})/r\), where \(H_n\) is a normalized degree \(n\) harmonic and \(r^2=Z\cdot Z\) (use the chosen root \(r=t\sqrt b\)). This follows by differentiation of the integral of the constant angular density. Trace freeness gives \(H_n(Z)(r^{-1}\partial_r)^n\) for the action of the differential polynomial on radial functions. On writing the result as \(H_n(Z/r)\) times a sum of the two exponentials divided by \(r\), the multiplier on the positive exponential is
\[
            \sum_{p=0}^n \left(\frac{i}{2kr}\right)^p
                      \frac{(n+p)!}{p!(n-p)!}.
\]
This follows by starting at \(1\) and taking the recursion \(B_{n+1}=B_n+(B_n'-(n+1)B_n/r)/(ik)\). The other exponential has the same coefficient bounds by changing the sign of \(k\) and taking the parity factor. Thus the coefficient for power \(p\) costs at most \(C^{n+1}n!/(n-p)!\) by \(\binom{n+p}p\le 4^n\).'''
last=r'''#### The endpoint integral

Use a fixed slit for \(s'=g(\lambda-g)\) at the endpoint (this \(s'\) differs from the small graph parameter \(s\)). We have \(p=-2s'-x(s')^2\) and \(r=Y/(1+xs')\) in the preceding calculation. Near \(x_0\) start with \(\lambda/g>1\) and continue from the large-\(\lambda\) germ. Choose the corresponding determination of \(H^0\) in (2) of this appendix, initially with the contour entering from one side of the slit, and keep that lift in the following integral. Take a small finite Hankel contour \(\Gamma\) about zero in \(s'\), running in from a fixed small point in the direction of \(-1/x_0\), around zero once counterclockwise, and back to that same point on the next determination. Its radii are so small that \(p\) is on the indicated punctured disk and \(|xs'|<1/2\) throughout the whole \(x\)-disk. The lift of \(p\) along the contour extends holomorphically in \(x\) by the nonvanishing of \(1+xs'/2\). Define
\[
 B_R(x,Y)=\frac{x}{2\pi i}
       \int_\Gamma e^{w s'} H^0(-2s'-x(s')^2,x,Y/(1+xs'))
                      \frac{ds'}{1+xs'} .
\]
This is holomorphic in \(x,Y\) and vanishes at \(x=0\). The contour's inner radius can be reduced to any smaller fixed positive number \(\rho\), keeping the two radial segments on their specified lifts. The upper logarithm is at most \(\rho R+o(R)\) on the stated height range, since the order bound of this appendix with e.g. exponent \(3/2\) costs \(O(1+R^{3/4})\) on every such fixed compact contour family. The segments are in a decaying direction. Letting \(\rho\) decrease proves the bound in (1).

On the initial chart, near \(x_0\) and at bounded \(Y\), the nonnegative Laurent part of the correction \(S_+\) is
\[
                  (2\pi i)^{-1}\oint e^{T\lambda}F(\lambda,b,u)\,d\lambda
\]
on a large positive circle by its definition. The negative Laurent part is \(O(1/R)\) there locally uniformly. Deform the large circle in \(\lambda/g\) around \([-1,1]\), outside which the continuation from infinity is single valued since one large circle generates the fundamental group and fixes the germ. Continuation off \(0,\pm1\) is supplied by Appendix B. Isolate a small loop around \(1\) based at a point just below \(1\) on the real axis, entering from the two banks of the slit in succession. More precisely take the remaining path along the two sides of the segment with detours around \(0,-1\), with the ends tending to that base point on the two continuations. Both determinations are regular at the base point. This deformation is obtained by first keeping the bank endpoints separate and then taking their limit. On the remaining compact paths \(\Re(\lambda/g)\le 1-c_0\) for some \(c_0>0\), with bounded imaginary part. Since \(Tg=w/x\) is positive real for \(x=x_0\), the remainder after division by \(\exp(Tg)\) is \(O(e^{-cR})\), also in a smaller neighborhood of \(x_0\) and including the negative Laurent part.

In the loop integral use \(F\,d\lambda=x H\,ds'/(1+xs')\) and \(T\lambda=Tg+w s'\). Replacing \(H\) by \(H^0\) integrates a holomorphic germ around a closed small loop and makes no change. At \(x_0\) the loop is exactly of the form chosen for \(\Gamma\). For nearby \(x\) the base point in \(s'\) stays in the decaying half-plane at uniform distance from its edge. Joining it to the fixed one on the two determinations costs \(O(e^{-cR})\) after the same normalization. Hence on that neighborhood
\[
                    e^{-Tg}S_+ = B_R(x,Y)+O(e^{-cR}).
\]
On the exact graph \(S_+=e^{Tu}=e^{TgY_g}\). This proves (1). No estimate on a whole fixed-tilt continuation through the material has been invoked.
'''

p=EG['75-EG1'].split('\nDependencies')[0].rstrip()
p=p[:p.index('For the sine part use')]+sine+'\n\n'+p[p.index('In variables r=t√b'):]
p=p.replace('Y=u/√b, W=t/√b and V=(1−Y²)/W','Y=u/√b, W₁=t/√b and V=(1−Y²)/W₁').replace('pairing W,V','pairing W₁,V')
p=p.replace('order ≤1 in u in the following sense.','order ≤1 in u in the following sense (take ε=+1 below).')
q=EG['75-EG2'].replace('Use 75-EG1.', 'Use the preceding order estimate.')
q=q.replace('order ≤1 in r in the sense of (1) in EG1','order ≤1 in r in the sense of (1) in the order calculation of this appendix')
q=q.replace('of 75-EG1','of the preceding order estimate')
q=q.replace('from (1) therefore','from the preceding order estimate therefore')
ap=next(refs.glob("2425_*.md"))
assert rec(next(refs.glob("2426_*")))["proof_sha256"]==sha(ap.read_bytes())
body=main.strip()+'\n\n'+p+'\n\n#### Continued singular germ through zero reciprocal offset\n\n'+q.strip()+'\n\n'+last.strip()+'\n\n### Appendix B. '+textof(ap).splitlines()[0][2:]+'\n\n'+re.sub('^(#+) ',r'##\1 ',textof(ap).split('\n',1)[1].strip(),flags=re.M)+'\n'
print(len(body),sha(body.encode('utf8')))
print([l for l in body.splitlines() if l.startswith('## ')])
print('check',[(i,body.count(i))for i in [r'\begin',r'\end','\\[','\\]','\\(','\\)']])
print(time.strftime("%H:%M:%S",time.gmtime()))

f=Path('an-exponential-trace-obstruction-to-meromorphic-continuation-of-a-finite-axial-graph.md')
if f.exists(): assert f.read_bytes()==body.encode('utf8')
else:
 with f.open('xb') as s:s.write(body.encode('utf8'))
