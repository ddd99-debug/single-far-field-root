# 给同一原生主研究的旧材料比较卡

这是有 SHA 绑定的旧证明比较，不是新研究指令或新定理。只在 root 选定的安全会话边界传递。

1. **c006 已经处理一个真正无限维的一阶问题。** 径向/固定相位实角 Herglotz 基点，plane-minus-base 方向受阻；复偶极 `j1(r)(θx+iθy)` 基点，两个不同 j1 零球上的该方向却可解。其 m=0/2 完整系统、有限 Arb 逆加无穷 tail、极点条件都已经写出。不可把径向 no-go 外推到所有复 Herglotz 基点，也不可将其可解性说成固定 plane 或非线性等数据。

2. **Herglotz 形状延续与 fixed-plane shape derivative 不能合并。** c006 的 incident 是 `(1−ε)U0+ε plane`，物理一阶总场是 `W=plane+V−U0`。同一 V 给两障碍的导数远场相等；不是两个导数分别为零。二阶使用 Wp=plane+V 时会漏掉该路径的 −U0 项；旧高阶 note 已专门指出这一差异。

3. **Kirsch 固定入射的正常向零核步骤已在旧主来源中。** 但原文 Lemma 2.2 的一般向量 one-to-one 措辞不安全，切向场不可辨识。引用 Theorem 2.1 的边界公式和其实际法向步骤即可；不能导出 bounded inverse、满射或非线性 IFT。∂νU 不能在开片恒零，亦不能改成处处有正下界。

4. **c011 的 collar 是 `dist(H_all,G∞)>0`，依赖一个固定等数据 pair。** 它不对 U 的零集发言，不 uniform over a family，不证明 hidden branches 的场相等。c006 一直严格嵌套，因此 H_all=∅，这条 collar 对该路线为空条件；严格分离的两边界也无 M61 可见接触。

5. **M61 真正已排除的是可见切触。** 它通过相等一侧 jets、边界有限阶、formal graph cancellation 和可达 flat-gap，证明同向局部重合、反向切触不可能；可见横切仍允许有理角。不能将 visibility 移到 hidden branch，也不能从 pointwise finite order 推得任意变动 pair 的统一几何常数。

6. **c006 的谱计算只删去足够大 l 的环域共振。** 基点本身保留 l=0 或 l=1 共振；复偶极环域有三个 l=1 实模态。旧包没有一个薄层 `λ1>k²` 定理，也没有任意固定物理场边界近旁完整闭零面排除定理。若当前证明得到这些，应明确它的新适用域、完整迹条件与非线性作用，不把旧较弱结论改名。

7. **现有高阶材料的真实缺口。** 旧 note 已给一阶实际 Y_j 渐近和完整二次 load 分解，但未证明两半径组合的非零下界；上界或单项非零不能排除抵消。其关于 m=1 flux 的提醒指向未附历史依赖，本次没有把该提醒当成已完整复核定理。

版本要求：径向使用 `RADIAL_FIRST_ORDER_OBSTRUCTION_V2.md`，SHA `e9d71c26e7075cbf5a65df933366bd1b795689086f99c38f0b95f8641a314091`。c006 STATEMENT 仍列 V1 名称，V1 的任意 γ parity-weight 句已由 V2 修正。其他精确 SHA、全覆盖与主来源核对见 RESULT.md 和 SOURCE_MANIFEST.json。
