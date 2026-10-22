"""Complete the main's private event audit using actual terminal facts."""
from pathlib import Path
import re
r=Path.cwd();p=r/'ROUTES.md';s=p.read_text()
s=s.replace('更新：2026-10-21 17:08 UTC（capacity推广已接受；两项更强consumer首probe与完整X候选并行）','更新：2026-10-21 17:10 UTC（双参考全源与单参考任意N竞争者两项capacity结果均已接受）')
s=s.replace('现有50项本项目接受事实','现有51项本项目接受事实',1).replace('、5b96de983e82c56b。main已完整native回读七项新陈述及前件。','、5b96de983e82c56b、0ba9435267191a4a。main已完整native回读八项新陈述及前件。',1)
s=s.replace('现在只授n15一次新完整gate，尚未据任务启动推定fact_submit已经发生。','n15真实一次call已于17:08:36 terminal accepted；当前收束绑定/自然报告，尚未提前释放或分配下一gate。')
s=s.replace('| stage11n round15 | 单参考容量邻域排除任意严格嵌套竞争体，完整候选一次gate | C029无零点/第二谱、C043既有mass/mask/梯度；新付非单调有体积参考适用性、单方邻域统一性及两方向 | 164826Z报告完整读；N_ONE_BODY_CAPACITY_NESTED_GATE已逐个assign/cmp/start。sub55全文独立阅读无缺口；尚非接受 |','| stage11n round15 | 0ba9435267191a4a实际接受后的完整绑定/自然报告 | C029无零点/第二谱、C043既有mass/mask/梯度；已付非单调有体积参考与单方N邻域 | 17:02:51一次call，17:08:36 correct/0/0；main完整native陈述/verdict/readback binding已读；待自然报告释放 |')
s=s.replace('n15仍独占一次gate授权，不以已写request推定已实际调用。','n15一次call已实际accepted，仍待其完整报告/绑定自然释放；无第二并行审核。')
s=s.replace('单参考候选移除第二方近参考条件，但仍在gate，不能预记已证。','单参考0ba9435267191a4a已实际移除第二方近参考条件，仍需强参考前提；全竞争体与更广reference新probe不可预记已证。',1)
s+='''
17:10实际第二项接受：0ba9435267191a4a（predecessors=[]），n15唯一run20261021T170251Z_c53eac78d798于17:02:51启动、17:08:36 terminal correct/0critical/0gap。main全文native回读statement和完整verdict；S/P readback只去一个terminal LF，当前工人继续原生绑定/自然报告，不提前重派。参考U0全G0无零点及lambda2(A0)>k²保持；仅D闭对称差capacity小即排除任意内/外严格N竞争B，定性正阈值不需B大小/形状/近参考。它不含X或一般CB；a15全竞争体probe继续，b7扩大reference输入probe继续。两新接受是modest but real progress，未付普适独立源限制仍实质存在。
'''
p.write_text(s)
ack=r/'N_PRIORITY_C043_C137_ACK_20261021.md';ack.write_text(ack.read_text()+'''
17:10 UTC：单参考体N定理也已实际接受为0ba9435267191a4a，真实一次run20261021T170251Z_c53eac78d798、correct/0/0；main完整native陈述/verdict已读。前提为参考全外域实际场无零点及第二谱严格隙；仅一方capacity近参考，另一严格N竞争体任意。工人收束绑定/报告，未提前复用gate。当前a15仍检验全竞争体扩展、b7检验全频球弱节点输入、r22及两助手持续，均未预称新结果。已接受两项仍是有独立参考前提的局部成果，一般CB未完成。
''')
# The first builder carries all previous theorem entries and refreshes the full route board.
print('Route board now records actual fact51. Rebuild base draft, then run this script with --draft to finish it.')
import sys
if '--draft' not in sys.argv:raise SystemExit(0)
