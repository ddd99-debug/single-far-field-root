from serve_review import O,stage,digest
from assemble_direct import read,material
from assemble_seam import cost
def chapter(n):return (O.parent/"mt-cost-20261221"/(n+".md")).read_text("utf8")
def lemma():
 p=material("review-sharp")[1].replace("The relevant finite prescription will be specified in §1 of sharp-close.md.","The local comparison and its finite-order prescription are specified in the Airy chapters below. The preliminary data here illustrate the finite receiver mechanism only.")
 d=chapter("cost9-start").split("这里可同时要求任意固定有限精度")[1].split("若同时指定任意的外弧")[0]
 q=chapter("cost10-light").split("## 2. 控制这些局部场")[1].split("用固定的一小组额外代数照射列")[0]
 rel=chapter("cost10-light").split("2. 对在固定中央棱管内的实或复 Dirichlet 数据")[1].split("以后所用的量词如下")[0]
 rel=rel.replace("第 1 项是 illumination 在固定接收球上的传递和 receiver 在加厚时的局部收敛，再把准确度选足。有限坐标的雅可比及逆界也由同一 \\(C^1\\) 小扰动保留。下面详细核对第 2、3 项以区分实际局部有界逆与全域常数的潜在增长。","下面核对第 2、3 项。").replace("对 (D4)–(D5) 采用的隔离谱簇","对 receiver 采用的隔离谱簇").replace("故 (D4)–(D5) 直接适用于真实加厚族。","")
 rel=rel.replace("是 (D2) 用的固定中央体算子","是固定中央体的出射 Dirichlet 解算子")
 post=chapter("cost10-pay").split("特别是可以保留远板中心的独立反证。")[1].split("故允许取到原 (F6)")[0]
 dyad=chapter("cost11-profile").split("为明确长周期一致性")[1].split("故阶")[0]
 return r"""
All proofs below concern real physical shape variables. The notation in the preliminary chapters is local to each chapter. Only the finite geometry, exact central doublet, attainable auxiliary columns, separated-support and thickening arguments are needed from the preliminary chapters. The early radial shape check is not used as the final receiver. In the Airy chapters $N$ denotes the top transverse pressure derivative, regardless of the number of sampled pairs. The pressure $P(U)$ in (AR6) belongs to the comparison field, and the true pressure will be matched to it through the specified finite order. There is no assertion that the comparison field is globally physical.

**mirror.md**
"""+p.split('**mirror.md**')[1].split('**induction.md**',1)[0]+r"""
**Preliminary details for the application of the receiver lemmas.** 

The real variable $A$ in the new chart below is a fluidward transverse coordinate, not the symbol for the whole obstacle. For the preliminary lemmas we use the letter names of the corresponding chapters. We spell out the portions needed for the new proof. The open cap referred to is the one in illumination. The imposition of auxiliary data is at the algebraic-superposition stage only. 

**cost9-start §1, density.** 这里可同时要求任意固定有限精度"""+d+r"""
**cost10-zone §1, two-wall stability (also used in cost11-real §5).** In a smooth crossing band, paired defining functions for the two transverse walls form two independent coordinates with the third coordinate along the seam. The new defining functions, normalized close to the original ones and taken together with that third coordinate, give a single inverse change in these coordinates, with small $C^1$ cost when their differences are small in that norm. Use it on a smaller tube, interpolate the defining-function changes to zero in the normal variables off the two walls and extend the regular normal changes on the disjoint remaining pieces. For clarity, in the original defining coordinates $(a,u,S)$ the two perturbed walls are graphs $a=H_1(u,S)$ and $u=H_2(a,S)$ respectively. Subtract these graph functions with cutoffs equal to one at their respective sheets, and keep $S$. Outside the overlap only the corresponding single equation needs to be preserved. On the collar ends the transverse supports of the two extensions can be taken disjoint. These maps are small perturbations of the identity, continuously differentiable in the variables of the proof with at least two derivatives to spare. The same construction applies in a collar of a fixed prescribed width, with the implicit constants depending on that width. Thus one can use the same chamber coordinates, the same two spectral projection seeds and Gram normalization, and the convergence proof in receiver for the pulled-back metrics, including first derivatives as explained below. No fixed natural eigenfunctions are followed separately.

**cost10-light §§2–3.** Use smooth local zero-Dirichlet solutions in the wall tube and near the remote controls ($F_{\rm loc}$ denotes the prescribed local solution in the tube, allowed to be complex). The width $\delta$ here can be any sufficiently small fixed width. The displayed derivative order 40 can be replaced by any prescribed fixed finite order by local estimates on a slightly smaller collar. 
"""+q.replace("逼近 \\(F_{\\rm loc}+i0\\) 而不是分别使用两个入射。","逼近同一个复局部解。")+r"""
For the transfer of the finite algebraic illumination the first estimate is convergence in the measured local smooth orders on the control box, with one derivative, by illumination and receiver. Here are two additional estimates. $A_z$ is the actual array with positive thickness and finite controls, $C$ the central obstacle.
 
2. 对在固定中央棱管内的实或复 Dirichlet 数据"""+rel+r"""
**cost10-pay, distant reflected reading.** """+post+r"""
**Dyadic argument used for (J4).** 为明确长周期一致性"""+dyad+r"""Hence a symbol of order $l$ maps exponent $a$ continuously to $a-l$ for the noninteger positive exponents used below, by applying a slightly wider cutoff to each input band. 
"""
def prepare(tag="review-airy",physical=True):
 st0=material("review-sharp")[0].split("Use a real projection")[0]
 st=st0+r"""
**Finite order along a full closing seam.** There are fixed $b,D>0$ and a fixed analytic local comparison (AR3a), with the following property. For each $N\ge1$ and finite prefix length $J_{\rm pre}$ there is a single legal physical material $A$ with all the following properties.

* $A,MA$ have positive symmetric difference volume and connected common exterior. Their entire boundaries meet just along the circle $\Gamma$ given by $x=0$, $\rho=\sqrt{y^2+z^2}=b$, orthogonally and transversely. The full connected room $MA\setminus\overline A$ has the exact isolated eigenvalue one of multiplicity two in the full real Dirichlet space. Both open sides of the physical wall, $x>0$ and $x<0$, are real analytic. The wall agrees to all orders along $\Gamma$ with the reference sheet of (AR3a) tangent to $\rho-b=x$.
* At **every point** of $\Gamma$ the full physical total has exactly the same jet through order $N+1$ as the analytic comparison $\mathcal T=e^{i\theta}V(x,\rho-b)/\sqrt\rho$ of (AR3a), where $\theta$ goes around the circle from $e_z$ towards $e_y$. In particular the complex pressure vanishes on the entire closed seam and its transverse derivative in physical arclength towards the positive side equals $e^{i\theta}$. The complex mirror derivative rows through order $N$ all vanish there. The chosen comparison is even under $M$ and a true local Helmholtz germ. It is never imposed as a global solution.
* The real and imaginary parts of $\partial_x U(X_j^v)$ vanish simultaneously for both endpoints of every $1\le j\le J_{\rm pre}$ in the visible cone. The complete complex far fields are **different**. In fact an independent exposed point of the reflected wall has $|U|>1/2$.
* One may use the freely prescribed additional term of (AR24) in this construction, with the respective small parameter chosen afterwards.

Prove the loss $d_N=\lfloor N/2\rfloor+1$ in the two-family comparison calculation, including (AR11) and the lower test (AP2). This is a bound for arbitrary normalized rows, not a lower bound on a particular correlated defect.
"""
 if physical:
  st+="\n"+read("airy-physical-statement")+"\n"
 st+=r"""
There is no assertion of uniform geometry, inverse norm or positive margin in $N$ or the prefix length. This gives no equal-field example and no general uniqueness result. The true plane remains the sole incident wave throughout the realizations. The model scales to every fixed positive frequency and incident direction.
"""
 pr=lemma()
 for n in ["airy-rank","airy-collar","airy-return","airy-glue"]:
  pr+='\n**'+n+'**\n\n'+read(n)
 pr+=cost("cost14-price")
 if physical:pr+=cost("cost14-physical")
 p='# theorem thm:airy-seam-true-two-phases\n\n## statement\n'+st+'\n## proof\n'+pr
 stage(tag,'True plane, arbitrary finite complex pressure and mirror jet on the entire closed circle with winding one, all-order comparison wall jet, analytic open sides, exact doublet, finite prefix and independent mismatch. Airy determinant, normalized upper and lower costs. Complete chain.',st,p.rstrip()+'\n')
if __name__=='__main__':prepare()
