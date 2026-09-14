# R015 重放说明

本目录包含完整证明及新必要代数检查。只需Python标准库；不安装软件、不启动RH、外部服务或任何旧solver。

独立检查本轮新代数：

    python verify_analytic_scale.py --out /一个全新目录

在完整累积research/WEB_B01_RELAY_20260913/目录层级内，额外核对四个旧证明的字节（不执行它们）：

    python verify_analytic_scale.py --out /另一个全新目录 --check-local-inputs

原run1输出使用了--check-local-inputs，所以完全逐字节重放原JSON也须保留原目录层级并使用此选项。输出目录可以预先存在，但其中不能已有analytic_scale_checks.json，程序拒绝覆盖。

程序核对复模数正规化域的指数恒等式、一个单独相位权不范数连续的精确实例、完整dyadic递推的代数和全几何尾界，以及归一化Hankel偶系数递推的有限实例/共振处理。一般全模态主控、实际匹配算子全纯性及物理解析弧依赖正文的证明，不能由有限检查替代。

不存在本轮数值PDE解、实际新非零参数盒或量化复参数半径。所有示例常数均标明不是实际PDE常数。REPLAY记录作者在第二目录运行后raw/stdout一致，不表示非作者独立核验。发布另见上一级PUBLICATION_STATUS.json。
