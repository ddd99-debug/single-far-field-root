# R009 MAIN002 补充实算 — 原物理零卵形上的双源恒等与单源矩非零

2026-10-19；同一 R009 main/activation/时钟。AUTHOR_RESEARCH，等级D。该计算在本子回合中继两点割线公式和抽象算子反检验之后完成；它是新的实际源反检验，不借任何作者第二稿。没有新物理入射、散射求解、自由实际密度或几何匹配。

## 1. 准确陈述和对象

条件性假设原严格嵌套同数据对，保留真实环域、两壁和原单位p。令物理外壁零卵形上的点 x,y∈Gamma+；它们是原S上的实际物理点，R取原实值，不从mixed点强取同点共轭。

完整原频率核为
\[
 G_k(a,x)=\frac i4H_0^{(1)}(k|a-x|).
\]
它保留全部E/J/log；其共轭是原companion核Ec，不声称companion场出射。两壁q各不相同。两相单源矩定义为
\[
 \mathcal K_\epsilon(x,y)=
 \int_{\Gamma_-} f_{\epsilon,-}(a)G_k(a,x)\overline{G_k(a,y)}\,ds_a
 -
 \int_{\Gamma_+} f_{\epsilon,+}(a)G_k(a,x)\overline{G_k(a,y)}\,ds_a,
 \quad(f_{1,j},f_{2,j})=(q_j,\bar q_j).                    \tag{C.1}
\]
这是两点数学测试，其每项只有**一个源变量**a。外壁处对数平方可积；由log核在L²中的平移连续性，K在Gamma+×Gamma+上连续。因此下面的二重测试合法，包括x=y，不靠PERSONAL002中四端点分离公式的未付并点极限。

取外壁正向弧长坐标s的一小段，实值非零 \(\chi\in C_c^\infty\) 支撑于其内部。令
\[
 g_N(x(s))=\chi(s)e^{iNs},\qquad
 T_N(a)=\int_{\Gamma_+}G_k(a,x)g_N(x)\,ds_x.               \tag{C.2}
\]
g_N只是检验已定义K的数学权重；它不是q，不被用作物理边界输入，也不另解任何散射场。N是切向测试频率，原k,d,p均不变。所有源仍是原q±。

命题（作者级准确范围）：
\[
 \boxed{\lim_{N\to+\infty}N^2
 \int_{\Gamma_+}\!\!\int_{\Gamma_+}g_N(x)\overline{g_N(y)}
       \mathcal K_\epsilon(x,y)\,ds_xds_y
  =-\frac14\int_{\Gamma_+} f_{\epsilon,+}|\chi|^2\,ds ,
 \qquad \epsilon=1,2.}                                  \tag{C.3}
\]
可选chi使第一行右侧非零；第二行是其共轭。因此在原N2假设下，此单源矩K并非零核。

相比之下，由原外壁零值、原完整源实现和连续单层迹，
\[
 I_j(x):=\int_{\Gamma_j}q_j(a)G_k(a,x)ds_a=p(x),
 \quad j=-,+,\quad x\in\Gamma_+,
\]
故同一物理零卵形上
\[
 I_-(x)\overline{I_-(y)}-I_+(x)\overline{I_+(y)}=0.
                                                               \tag{C.4}
\]
(C.4)是两独立源变量的tensor积分，(C.1)是单源矩。(C.3)直接检验：即使保留原p、原实际两壁和原S物理oval，(C.4)也不能被当成(C.1)为零的证明。这里不是提供原N2物理反例；所有断言均在其条件假设下，展示候选推断漏掉的量。

## 2. 固定原k的完整核局部展开

由PERSONAL002 (2.1)的全收敛整数Hankel级数，
\[
 G_k(r)=-\frac1{2\pi}\log r+c_k+O_k(r^2\log r)
 \quad(r\downarrow0),                                   \tag{C.5}
\]
其中 \(c_k=i/4-(\log(k/2)+\gamma)/(2\pi)\)。这里r²log余项来自完整J及E；它没有被当作零，而在下面估计其两阶弱导数。固定k不变，没有用大参数Hankel渐近。

光滑嵌入弧的弧长坐标给
\[
 |\gamma(s)-\gamma(t)|=|s-t|\,a(s,t),\qquad a>0,\quad a(s,s)=1,
\]
其中a在小图内光滑。由
\(\gamma(s)-\gamma(t)=(s-t)\int_0^1\gamma'(t+u(s-t))du\)
直接得到。故核拆成
\[
 G_k(\gamma(s),\gamma(t))
   =-\frac1{2\pi}\log|s-t|+\mathcal R(s,t),                \tag{C.6}
\]
R含完整常数、log a及O((s-t)²log|s-t|)的全余项。它的t方向二阶弱导数局部为可积log级；乘固定光滑局部化后，其L¹_t范数对s一致有界。没有假定壁解析。

离开对角的核及所有t导数光滑。对R项做两次分部积分（chi在图内紧支撑），得到其作用于g_N为O(N^-2)，在s上均匀，亦在全Gamma+的L²中成立。对远离此图的输出点，核光滑，任意次分部积分均可；用有限图覆盖拼合，不要求任何全局有限根或谱性质。

## 3. 对数卷积主项的系数及误差

取偶光滑cutoff eta(u)，在u=0邻域为1，定义
\(K_0(u)=-\eta(u)\log|u|/(2\pi)\)。
Fourier约定 \(\widehat f(\xi)=\int e^{-i\xi u}f(u)du\)。有
\[
 \widehat K_0(\xi)=\frac1{2|\xi|}+O_m(|\xi|^{-m})
 \quad(|\xi|\to\infty),                                  \tag{C.7}
\]
其中任何固定m可用；本证明只需误差O(|xi|^-2)。

证明系数和符号：分布导数的主项为
\(-\operatorname{pv}(1/u)/(2\pi)\)；其Fourier为
\(i\,\operatorname{sign}\xi/2\)。因
\(\int_0^\infty e^{-\varepsilon u}\sin(\xi u)du/u
 =\arctan(\xi/\varepsilon)\)，先微分xi再积分，令epsilon降到0并用Dirichlet尾估计，即得
Fourier pv(1/u)=−i pi sign xi。cutoff差项在零附近光滑，导数在无穷可积，任意次分部积分给快速衰减。因此
\(i\xi\widehat K_0=i\,\operatorname{sign}\xi/2+\)快速衰减，得到(C.7)。本计算没有引用未读伪微分定理。

由于chi的Fourier快速衰减，
\[
 K_0*(\chi e^{iN\cdot})(s)
 =e^{iNs}\frac1{2\pi}
       \int e^{is\zeta}\widehat K_0(N+\zeta)\widehat\chi(\zeta)d\zeta
 =\frac{\chi(s)e^{iNs}}{2N}+O(N^{-2}).                    \tag{C.8}
\]
误差具体支付：在|zeta|≤N/2，
\(|1/(N+\zeta)-1/N|\le2|\zeta|/N²\)，可积于|hat chi|；
补集用K0∈L¹及hat chi的任意阶衰减。故误差对s一致。

(C.6)–(C.8)合成
\[
 \|T_N|_{\Gamma_+}-(2N)^{-1}\chi e^{iNs}\|_{L^2(\Gamma_+)}
       =O(N^{-2}).                                      \tag{C.9}
\]
另一方面两完整壁严格分离，核对内壁输出及外壁t全光滑，故对任意m
\[
 \|T_N|_{\Gamma_-}\|_{L^2(\Gamma_-)}=O_m(N^{-m}).           \tag{C.10}
\]
这不是令内壁源项消失：它是该特定数学测试序列的已付衰减，常数依赖原几何和原k，没有跨所有几何统一界。

## 4. 代回原实际源，不删除相位或余项

Fubini（log²可积且光滑密度有界）给
\[
 B_{\epsilon,N}:=\iint g_N(x)\bar g_N(y)\mathcal K_\epsilon(x,y)
 =\int_{\Gamma_-}f_{\epsilon,-}|T_N|^2
   -\int_{\Gamma_+}f_{\epsilon,+}|T_N|^2.                 \tag{C.11}
\]
(C.9)的误差r_N满足||r_N||=O(N^-2)，故
\[
 N^2\int_{\Gamma_+} f_{\epsilon,+}
 \left[|T_N|^2-\frac{|\chi|^2}{4N^2}\right]=O(N^{-1}).
\]
由(C.10)内壁项乘N²趋零。这证明(C.3)，没有遗漏Hankel正则项贡献；它们恰在可控误差内。物理测试变量上的模平方在(C.11)合法，不是将mixed点的#当同点共轭。

原q+不可能在整张壁为零，否则原U+零Dirichlet/Neumann经局部零延拓、Helmholtz解析唯一性及连通外域使U+恒零，与原系数一平面加衰减散射不相容。因此选一点s0有q+(s0)≠0，再取足够小的chi支撑，使
\[
 \operatorname{Re}\{e^{-i\arg q_+(s_0)}q_+(s)\}
                 >|q_+(s_0)|/2.
\]
于是 \(\int q_+|\chi|²\ne0\)。此处原q始终不变，只选择检验函数；没有优化物理几何或换照明。两行C.3恰为复共轭，不需也不声称q的全壁相位固定。

(C.4)中第二壁的完整源等于p，是它的实际物理边界条件；内壁完整源在同一点也等于p，是实际内场在真实第二零壁为零。两者都保留全部源项，不把外壁材料内零支代入环域。

## 5. 与前两次攻击的区别、第一失败行及结论

001的齐次迹距离障碍作用于线性测试，Yukawa参数极限则改变数学核。这里原k核固定，测试索引x,y取自**实际原S的物理外壁零卵形**；计算的是单源乘积矩的高切向频率响应，并与原源线性矩的tensor乘积严格比较。它没有重算同一Yukawa极限、入射导数或原场高阶消平面算子。

这个直接N2检验原本希望由两壁源同值p，推出其局部源相关量相同，再利用源支持严格分离产生矛盾。现已精确定位失败：
\[
 I_-=\ I_+=p\text{ on the outer oval}
 \ \not\Rightarrow\
 \mathcal K_\epsilon=0.
\]
(C.3)给该候选结论所漏掉的、由原q+确定的非零残余。不是仅说“需要新定理”。但这仍只是D级方法诊断，不是新S类排除，也不把N2假设本身标为REFUTED。若未来实际S的全历史另外证明K=0，那将与(C.3)构成真正矛盾；本稿以及单纯tensor身份没有支付这一额外信息。

原M/N2/CB2D仍UNPROVED，X2本稿NOT_COVERED；原mu没有被换或估计。此稿未经新非作者检查，没有Rethlas/Lean认证。此补充在本次PERSONAL_DERIVATION_002之后阅读；它把第二阶段最强**实际源**残余具体化为(C.3)，抽象算子反检查仍仅保留其原有限作用域。

复现只需完整Hankel局部级数、光滑弧长、显示Fourier对数系数及分部积分。所有误差范围和共振保留均在上文；不借外部未读定理，也不需数值计算。

