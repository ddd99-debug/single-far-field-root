# 原题反例／唯一性各半执行回执 — sff2d-connected

更新：2026-10-22 04:43 香港时间（20:43 UTC）。持续执行中；**已实际启动3C，2U仍在途，最后1席保留旧W完整验证至自然边界，随后补第三U。尚未冒称3C+3U全部完成。** sub5在本次04:40进程返回时已不在live；此前本文件把它保留为在途U的短暂滞后现已纠正。新C3使用这一真实空闲份额，未等待max3，也未增加第7角色。

用户原话“三维和二维都分配一半力量开始找原题反例。”及完整执行命令已逐字保存 expert_guidance/INSTRUCTIONS.md；最新自然空闲份额指令同样保存。已读 materials/half-original-counterexamples-20261022/USER_REQUEST.txt、POLICY.json、HANDOFF.txt 及当前PROBLEM/OPERATOR顶部覆盖。GUIDANCE顶部明确取代旧UNIQUENESS_ONLY和禁止原题物理构造的human-closed；其他限制保留。当前Goal 01a15df5-877c-7f63-bc37-e4d60699fa36仍active，无新Goal或结束研究。

| 席 | 实际侧别与角色 | 具体当前任务及历史依据 | 实际启动、进程/round、交接 |
|---|---|---|---|
| 1 | **C1，证明工人max** | tasks/max_original_two_wall_construction_20261022.md：直接构造完整实际内障碍场在第二完整Jordan壁上的零迹。复用R002/R016/R017完整源像接口、C093–C095全实局部逆/兼容控制；避开R014圆种子余核、R017反向对称限制，不把C001旧近似下降当认证。 | **04:39:05已逐个assign、cmp回读、start；实际round22 running**。旧global f5已接受、完整报告及release已读、原round21自然停。NOgate。 |
| 2 | **C2，原生助手sub2** | tasks/helper_original_connected_illumination_20261022.md：二维有限真实连通远壁如何实现所需局部照射及完整反馈。保留C093同一p的全CFIE/四相控制/联合度数，正面解决二维衰减与单Jordan拓扑；R013共同芽约束反检验“留共享暴露弧加细桥”。 | **04:40:02同home pharos sub已启动**；control/sub2_C2_20261022_launch.log。前反射复合214行报告已全文读、自然结束；不再把旧反射任务记C。 |
| 3 | **C3，原生助手sub4** | tasks/helper_original_local_seed_controls_20261022.md：二维局部复双壁种子、完整Fourier核/余核与实形变兼容控制；复用R016开弧Sym2控制及C093一般局部输入逆，避开R014特定圆种子障碍和R017不当双重核/反向对称限制。 | **04:42:51同home pharos sub实际启动**，control/sub4_C3_20261022_launch.log。旧Cauchy/Maslov196行报告已全文读、自然结束。 |
| 4 | **U，证明工人max2** | tasks/max2_original_mixed_end_moment_probe_20261021.md：native62原S/原mu的有限坐标Mixed端点半阶矩，保留两实际源行/全部return；45仅消去奇异对数损失，R007/R008局部入口不当全局矩。 | 04:23:59启动；round21 running，NOgate；自然边界请求已在真实新round确认后登记。 |
| 5 | **过渡：旧W max3；预定第三U** | 当前 tasks/max3_whole_large_and_all_weight_gate_20261021.md：保存完整无条件大权重与全正权重合并验证。自然结束、完整报告/接受绑定读回后，接续真正原题唯一性研究。 | max3实际round23 running，SOLEgate。不是原题C，也不冒称第三U已启动。sub5旧anti-Stokes报告已自然完成，不计在途。 |
| 6 | **U，原生助手sub1** | tasks/helper_fixed_single_measurement_primary_refresh_20261021.md：严格单一预定输入的唯一性新primary机制，排除已知需要额外输入的算子捷径；保留完整历史特殊类。 | 04:26:41启动，同home native在途。 |

三个C均已实际启动，当前保留的两个在途U是max2/sub1。sub2/sub4/sub5旧助手均自然完成后再交接；max3冻结完整验证不打断。每次自然返回继续提炼并滚动补充实质问题。第三U具体问题由main结合完整返回决定，不为数字制造重复任务。

原题C的完成要求不变：预先固定k,d，同一系数严格为1的平面波，两件不同且满足全部二维连通/完整C∞边界/完整外域条件的材料，所有方向完整复远场严格相等。局部自由照射、有限模态匹配、浮点近根、辅助压力反例或三维分离材料版本均不充当完成。W最后验证的成功只结束辅助判据研究，不能计C成果。

历史入口：materials/history-preservation-20261021/README.zh-CN.md及USER_CONTEXT.md；literature/notes/c093_c095_positive_interfaces.md、history_r017_interfaces.md、planar_positive_history_coverage.md。原审查完整的成果继续作为高可信基线，未登记native不等于数学不成立；新二维承重输入才按实际依赖gate。C093三段正面机制分别进入C1局部纠正、C2物理照射、C3局部种子/控制及后续联合闭合；不默认整库重证。

共享单gate仍由max3占用；main1+研究6+至多verifier1≤8。模型与当前桌面账号不变，无额外项目/发布/外部消息。**三个原题C实际启动完成时间：04:42:51。实际3C+3U达成时间：尚待max3自然边界补第三U，随后立即更新本文件。**
