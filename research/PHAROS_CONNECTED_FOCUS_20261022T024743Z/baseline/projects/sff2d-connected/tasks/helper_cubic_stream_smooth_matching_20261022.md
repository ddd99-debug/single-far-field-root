# U1 — 三次流函数商的光滑匹配：精确加权方程来源筛查

上一481行 actual_trace_source_sensor_transport_audit.md 已由main全文读完，final及原生wrapper自然结束已核对。有限换图不能运输正余量的消费者已结束，不再重复谱簇审计。本任务用同一释放U1份额，仍3C+3U，不新增角色/gate。读根PROBLEM/GUIDANCE，所有新判断ADVICE。

## 新的具体输入与首缺口

max2刚完成完整QCE首探针，worker_report/max2/20261021T223020Z.md共848行，内含全部802行稿；main已全文读，包括补读被截断的§4。全文GM12c733b695ddc235，稿 workers/max2/drafts/QCE_quadratic_complete_walls_failure.md SHAadbb192e1d6645d818cc59e2cf66650a45289ff848a228bfc58d5f521fb76fab。作者结果未验证，不能当fact；请先核验你要消费的精确推导，而非重复整篇审查。

实际两完整C∞壁横截、两个相交流体半域、同一三扇区场 U=u+iv、正k，首相u二阶、第二相v四阶。作者已写完整双壁除法u=stA,v=stB、f=v/u；流函数gradT=J(u²gradf)具有精确三次因子 **T=u³w**，w在两个完整闭半域光滑且相容，可选w(0)>0。新等价方程为
 div(u^4 grad w)=3k²u^4w,
 或 u(Delta w-3k²w)+4 grad u·gradw=0。
给这样的正光滑w，可逆重建gradf=-J(u gradw+3w gradu)、v=uf，得到同一k的独立四阶第二相及全部完整零壁。没有该光滑匹配就不能反推。

作者§6.2还给出真实正k标量非解析延拓模型u=a0+ReW（a0=sin(kx/sqrt2)sin(ky/sqrt2)，W为明确扇区平坦Helmholtz级数）。它有两条完整C∞零壁和正确重叠，但缺独立第二相。**对这一明确u构造一个全匹配正光滑w，会完成一个真正的QCE局部反模型**；仍不是原题C。max2保留实际构造/耦合估计的证明工作，你负责不同的精确理论适用性与独立失败筛查，不代它做完整反模型或重复流函数代数。

## 你要调查的具体机制

寻找并全文核对最接近该方程的原始结果：正规奇椭圆方程在两个横截零因子上的光滑解/带平坦强迫的匹配；或把直轴权s^4t^4视作两个五维径向变量后，能否在**真实弯壁、真实拉回度量和非偶系数**下保留合法提升。优先从原方程写出其准确系数/边界数据，再选择来源，不只收集edge/Fuchs等名称。

问题是**存在或强制兼容C∞解**，不只是加权弱正解、单侧正解、Harnack或形式Taylor解。作者§5已经给实际正k解析u和不同象限常数乘w0的跳跃弱正解；权u^4对这些跳跃的能量成本趋零。指数4的权不自动属于通常A2类，普通加权椭圆定理不可乱套。仅有邻域不含交点的结果也不支付顶点。

尤其核对：
1. 在真实壁坐标下的全部metric交叉项、u=stA与Jacobian；不能把欧氏算子无代价换成直轴权Laplacian。径向提升需哪些偶性/轴兼容，实际u是否给出？
2. 任意形式正解的收敛或C∞实现，及平坦修正的全半域/重叠匹配；Borel延拓自身不解PDE。正k与3k²项不能略去。
3. C∞匹配是否等价于新的非局部边界条件，是否只有对已解析完整邻域u的定理；不能把目标延拓藏进前件。
4. 若来源适用，给一个可独立检验的最小具体接口，说明它解决作者明确标量模型的什么；若所有来源仍需未付匹配/准解析前件，明确零新探针并停止弱版本。

## 已解决和反压力

313行 degenerate_corner_regularity_source_audit.md及新QCE稿已查普通Briot–Bouquet/Tahara/双曲Fuchs不适用；2311.06846v3 Theorem1.6排除奇异结点，1402.2888v2/1506.08041v3是已有完整内域的比值估计。不要重派这些一般引用。新方向是u³流函数因子和u⁴完整匹配，而不是又要求普通正host流坐标解析；新稿证明对任意正Helmholtzhost，二次分支坐标的系数甚至不能C1，明确正k反压力保持。

历史R001完整双壁/隐藏流体、R010角点jet、R013有限纤维/共同芽和已审曲线germ保持高可信；C093—C095局部双壁逆和现在native1a8e9272aeee0a0b说明局部可解并不自动排除原题。读相关history接口，按需要定向，不整库重证。C1max实际源根、C2max3连通树输出、C3sub6共同零切口、U2sub5SECTION完整曲面反检验各有不同任务。

## 交付与资源

写 literature/notes/cubic_stream_weighted_matching_source_audit.md，列实际全文阅读的来源/版本、可用正面机制、准确前件对照、第一未付箭头，最多一个具体worker接口或零。新结论ADVICE，无fact_submit、额外actor/gate/派工、主记录/store/作者稿更改、数学计算、其他project/worker私有memory或外发。必要计算仅建议main由工人pharos compute DEFAULT执行且脚本输出仅computation。保持模型/账号/Goal，自然交接。
