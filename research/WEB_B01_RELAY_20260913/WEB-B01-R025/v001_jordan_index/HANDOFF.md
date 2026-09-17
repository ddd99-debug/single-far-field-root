# WEB-B01 HANDOFF — R025 / v001_jordan_index

BATCH_INPUT_HEAD=f35a8e914cf59d8bfcdfacf6a1c2f3c45d80ff17
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
EXECUTION_MODE=WEB_CHAT_RESEARCH
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
CANONICAL_PROMOTION=NOT_PERFORMED
ORIGINAL_GOAL=UNRESOLVED

## 本轮实际删除的前件

R015既定活跃版不变。准确承重的是附件R022相位稿（d96b0d05457f8d263313ac04147a765c2238b697），不是远端另一协变预解式稿。R023/R024只作接口及范围比较，原字节均在sources保留。

R025不重复好圈下局部图。给定真实径向壁R与几何预定义相位圈mu=x(w)，满足cw/R(mu)=exp(tau+i alpha)、tau>0、|w|>1、mu为正规正向解析Jordan圈且内部包含[-1,1]、R在闭内部邻域无零并且实R>c，证明整个出射评价T:A_tau^p->B_Gamma^p是有界同构。完全不要求近球小性或全局相对Neumann差<1。

新承重机制：一般Jordan Hardy迹经正Fourier投影同构，使用平滑Cauchy核差、正确的指数0路径和面积恒等式去核；全部模式给T的无零主振幅及零绕数，故T指数0；真正outgoing Dirichlet唯一性去掉包括全部低模式的核，遂得onto和逆。不能仅以非零主项删低模式。

两独立壁共享同一内部c球时E=T_+T_-^{-1}，真实非球内障碍物全边界问题由唯一性识别。在G1--G3保持的紧几何类/有限极限中，完整响应与逆连续并一致有界，不再独立假定这项逆界。局部强解析边界参数的相位导数、整个响应及逆均可解析延伸；其中心不必接近球。

## 已实际核验的非小几何

c=3/4，exp(tau)=9/8；R_-=1/(1-mu/4)，R_+=(6/5)/(1-mu/5)。二次相位F_e(w)=w-e(w²+1)/2的整盘反解给合法轮廓，严格阈值1+e<K<Kcrit=(1-e²)/(2e)全部验算。两壁全角径向间隙>=1/15，c内含余量>=1/20，另一焦点为8/15与1/2，不共焦。e_j(t)=t e_j的整条几何路径也保持这些预算。内壁相对任何同原点球的最佳误差至少1/4，超出旧明确<1/8的近球类。

该例没有证明原源F为零，不是新物理零路径。完整正常单位的复零也在指定圈外，任意正常载荷所需法向阶数保留。

## 不能扩张的结论与下一箭头

相位Jordan域是尚需实际核验的几何条件；没有证明任意R010有限极限自动满足它。实际R在闭复域有零、相位圈失去单射或tau不正时不能继续用本定理。它不是C038另一坐标的自动证书。

原源仍q=a_inc+(u+i/10)b_inc+z p_d，完整F=q_+-E q_-。出射DtN损失一阶；辅助半径改变必须付tau'=tau-log(c/c')>0，目标圈保持不变。正常/径向切向项以及移动目标的(DC)F不删。

下一承重任务是对一个目标有限记录验证G1--G3（及必要正常单位域），再处理真实实两墙失配/符号。属于本类时不用再排查有限模式的复Dirichlet逆极点，但不能把这个逆当成实几何逆。R024的尺度闭合未被无证搬到全部新大几何类。一般符号退化、跨圈/全局取向、u区间出口、|z|无界和|u|/|z|趋零均仍开放。

## 证据和发布

完整RESULT、verify_jordan_transfer.py、INPUT、全部raw及stdout、作者复核和独立目录同程序重放保留。检查服务二次相位、全域几何预算、面积符号和有限低核反检验，不计算PDE逆常数，不运行旧solver、RH或非作者审查。

本稿发布只认实际分支更新和固定SHA回读；准确结果见本研究段publication记录。本HANDOFF不包含自引用提交SHA。旧R024未发布状态和各同号原稿不覆盖。

WEB_SESSION_STATE=CONTINUE
