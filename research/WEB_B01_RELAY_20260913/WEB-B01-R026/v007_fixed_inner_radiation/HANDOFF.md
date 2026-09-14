# WEB-B01 HANDOFF — R026 / v007_fixed_inner_radiation

BATCH_INPUT_HEAD=09b6cb451af3fb8cac94fb5332437ca45d036868
LAST_INPUT_MATH_COMMIT=3c7f347d626b3bd36faec832819d4c7a794cb1ac
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_TERMINAL_A_B=UNRESOLVED

## 净新增：真实非刚性外壁的源直线排除

不再推广 v005–v006 的纯平移。取一个已有原源全零、z0!=0、相关壳层谱二重的参考记录。冻结内障碍物，固定任意非零实源方向 xi，允许整张外壁任意近的光滑法向图 h。新定理自动给有限 n_xi、正 c、delta、epsilon，使整个外迹满足 ||F(h,s)||_C0 >= c |s|^n_xi，对全部近 h 同时有效。没有新符号、Gram 或喷射非零假设，不需要外壁运动是刚性、可微、单调或预先给定。具体阶数/常数未计算。

核心新物理步骤是 Im(U0 conjugate(W_xi)) 不可能在真实外域恒零。先去掉平面波的实倍数，再在非轴、非赤道方向分离四个实际无穷远频率；incoming 的 0、3 阶完整振幅迫使原源方向为零。谱二重共同入射刚性保证 W_xi 的参考外迹不恒零，实际 Cauchy 唯一性选到正规片，实解析性给有限横向接触阶。精确恒等式 Im(u conjugate(u+s w))=s Im(u conjugate(w)) 给对所有外壁选择统一的非线性下界。

参考外壁只需光滑；所用正规片由实际场自动解析。候选外壁不必轴对称或解析，核心下界不依赖 R025 复杂域。对谱保持候选，离零仍 r=F，所以它直接排除 S=0 上全部辐射相容，而非另一个有限测试。

## 与真正两壁继续的关系

在已有 R025 强解析内壁邻域中，实际全载荷响应给外壁实管中的 Lipschitz 变化。若 lambda=lambda0+s xi+e、内壁改变量 kappa，而整个 F=0，则 ||kappa||_X+|e| >= c' |s|^n_xi。X 是指定强解析父范数，不是自动的 C0/Hausdorff 下界。

因此沿准确源直线，不能只改变外壁；若内壁冻结，则源曲率不能比这条有限阶代价更小。这是必要运动量，不是存在性。源路径弯曲和两壁共同非刚性形变仍可能；中心化谱形状上的完整 Rrem=0、Pi L_rad 的余核/值域仍未解。所有 c_fin 仍需为零，移动输出、DB、DQ 与非零残差项保留。

不得统一所有方向的隔离半径。正文的非物理精确模型展示每条直线隔离而存在弯曲零弧。高重数时若源方向本身共同全零，主排除不能使用；纯平面波无固定辅助项也不适用。

## 下一实际义务

应处理内壁确实变化或源曲线确实弯曲时的耦合辐射；不继续把新直线排除扩展成另一批同类特殊轨道结果。不从有限阶非线性下界推断 K_src 满射、全局取向、参数无界或终端。

## 保存和发布

完整 RESULT、代码、全部 raw/stdout、INPUT/REPLAY/SOURCES、作者复核及四份原字节前件保存。本地 LATEST/HANDOFF 已指本版；本版没有新物理点或数值 PDE 计算，旧脚本/RH 均未运行。

当前实际暴露的 GitHub 完整48项工具没有写入动作；本批未发出写请求、未创建提交，不是服务端安全拒绝。NOT_PUBLISHED；远端当前最后确认仍为输入09b6cb...，LATEST仍v006。发布记录在 publication_v007，后续发布前必须重新读取 HEAD，不能把保存的 base 当成永远最新。旧数学版本和远端入口未被改写。

WEB_SESSION_STATE=CONTINUE
