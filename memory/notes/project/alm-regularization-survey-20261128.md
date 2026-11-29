# 正则化 ALM 文献调研与新意边界核对（2026-11-28）

来源：共享 brief 下 Codex（35 条）与 Gemini（49 条）独立检索并交叉核对，结合主笔已核对事实表（`lead-factsheet.md`）、核验报告 `verify_A.md` / `verify_B.md` / `verify_D.md` 与 `refer.bib` 引用状态（`bibcite.tsv`）整理。未修改任何 `.tex` 或 `.bib` 文件。

> [!IMPORTANT]
> `hu2026fixed`（Hu–Deng 2026 PKU workshop 幻灯片，`memory/literature/readings/jiang_hu.pdf`）的内容来自本文自身（11-28 已确认），**不作为前人工作**，不进入对比表与推荐引用，亦不用其收窄本文新意。

核对标记：**原文** = 已核对原文定理/算法/公式；**摘要** = 仅核对摘要；**二手** = 经由他文表格或引用信息确认；**待核** = 尚未阅读原文关键部分。引用列：`C` = `refer.bib` 已有且已引；`U` = `refer.bib` 已有但未引；`—` = 不在 `refer.bib`。

## 1. 文献对比表

### 1a. 单块复合问题 $\min f(x)+h(A(x))$（欧氏或流形）

| 文献（key 或 arXiv/DOI） | 问题类 | 原始近端中心 | 对偶正则（权重与中心） | 罚常数？ | 依赖 $\epsilon$ 参数 | 复杂度与平稳度量 | 循环 | 需投影？ | 引用 | 核对 |
|---|---|---|---|---|---|---|---|---|---|---|
| Dhingra–Khong–Jovanović, `arXiv:1610.04514`, TAC 2019 | 欧氏复合 $f(x)+g(Tx)$，线性 $T$ | 无平均中心 | 无显式正则（reduced AL 含 Moreau 负二次项） | 常数（流）；MM 可调 | 无非凸 $\epsilon$ 调参 | Thm 1 光滑 reduced AL；凸流渐近/指数收敛；无非凸复杂度 | 连续流 / 双循环 MM | 否 | `—` | 原文 |
| `bohm2021variable`, `arXiv:2003.07612` | 欧氏复合 $h(x)+g(Ax)$，线性 $A$ | 无（变量光滑，非 ALM） | 无（直接光滑外层 $g$） | 光滑参数 $\mu_k\downarrow 0$ | $\mu_k = \Theta(k^{-1/3})$ | $O(\epsilon^{-3})$ 近似临界与可行（Alg 2） | Alg 1 单循环；Alg 2 分 dyadic epoch | 否 | `C` | 原文 |
| Deng–Peng MIALM, `arXiv:1911.09900`, `10.1093/imanum/drac018` | 紧流形复合，线性 $A$ | 无（内层近似求解） | 无 | 递增 $\rho_k$ | 内层容差 $\epsilon_k\downarrow 0$ | 渐近 KKT / 临界点 | 双循环 | 是，乘子盒 safeguard | `—` | 原文 |
| Deng–Hu–Wu–Wen ManIAL, `arXiv:2404.05121`, `10.1287/moor.2024.0498` | 紧流形复合，线性 $A$ | 无（内层 RGD） | 无，可和步长 $\beta_l$ 阻尼增量 | 几何递增 $\sigma_k = b^k$ | 罚与内层预算 | ManIAL $O(\epsilon^{-3})$（Thm 3.8）；StoManIAL $\tilde O(\epsilon^{-3.5})$ KKT | 双循环 | 否（Eq. 3.31 由可和步长有界） | `—` | 原文 |
| Xu–Jiang–Liu–So RiAL, `arXiv:2410.00482`, Optim. Lett. 2025 | 流形复合，光滑**非线性** $A$（§3.2） | 无（内层 RGD） | 无，经典更新 | 几何递增 $\sigma_k$（倍率 $b \gt 1$） | 罚与内层容差 | $O(\epsilon^{-3})$ oracle（Thm 3.1），$\epsilon$-平稳 | 双循环 | 否（Lem 3.3 得 $\lVert z^k \rVert \le L_h$） | `—` | 原文 |
| Li–Ma–Srivastava RADMM, `arXiv:2211.02163`, MOR 2024 | 紧流形复合，线性 $A$ | 无（RGD 步） | 无（Moreau 光滑 $g_\gamma$） | 单次固定 $\rho = 1/\epsilon$ | $\rho = 1/\epsilon$，$\gamma,\eta = O(\epsilon)$ | $O(\epsilon^{-4})$ $\epsilon$-平稳点（Thm 1） | 单循环 | 否（Lem 5 证明 Eq. (30) 得 $\lVert \lambda^k \rVert \le L_g$） | `—` | 原文 |
| Deng–Jin–Hu–Wang Adaptive RADMM, `arXiv:2510.18617`, NeurIPS 2025 | 紧流形复合，线性 $A$ | 无（RGD 步） | 无，自适应可和步长 $\gamma_{k+1}$ | 递增 $\rho_k \asymp k^{1/3}$ | $\rho_k\asymp k^{1/3}$，$\tau_k\asymp k^{-1/3}$ | $O(\epsilon^{-3})$ $\epsilon$-KKT（Thm 3.1） | 单循环 | 否（可和步长与 Moreau 界） | `—` | 原文 |
| `xu2026rada` (RADA), `arXiv:2409.19588v2` | 流形 NC-linear / 复合，非线性 $A$ | 无独立平均中心 | 零中心 $\lambda$ 与前一点中心 $\beta_k$（可和） | 非 AL（§5.1 关联 RALM） | $\lambda = \epsilon/(2R)$ | $O(\epsilon^{-3})$ RGS/ROS（Thms 3.4/3.6） | 单循环实现（固定步数） | prox 落入紧 $\operatorname{dom} h$ | `C` | 原文 |
| Xu–Jiang–Liu–So StoRADA-RM, `arXiv:2609.04116v1` | 随机流形复合，非线性 $A$ | 无 | 零中心 $\lambda_k\asymp k^{-1/3}$ 与前一点中心 $\beta_k$ | 非 AL | $\lambda_k$、时间域与动量 | $O(\epsilon^{-3})$ SFO，期望 $\epsilon$-RSS（Thm 11） | 单循环实现 | prox 落入有界域 | `—` | 原文 |

### 1b. 一般约束（等式 / 函数不等式 / 正交约束 / 综述）

| 文献（key 或 arXiv/DOI） | 问题类 | 原始近端中心 | 对偶正则（权重与中心） | 罚常数？ | 依赖 $\epsilon$ 参数 | 复杂度与平稳度量 | 循环 | 需投影？ | 引用 | 核对 |
|---|---|---|---|---|---|---|---|---|---|---|
| `rockafellar1976augmented`, `10.1287/moor.1.2.97` | 凸等式/不等式 | 移动前一点 $x^k$ | 隐式前一点 $y^k$，权重 $1/c_k$ | 非降 $c_k$（可常数） | 无 | 全局与线性/超线性收敛 | 双循环 | 仅 $y\ge 0$ | `C` | 原文 |
| Hong Prox-PDA, `arXiv:1604.00543` | 线性等式，光滑非凸 | 移动前一点 $x^r$（度量 $B^\top B$） | 无 | 常数 $\beta \gt L$ | 无 | $O(\epsilon^{-2})$ KKT | 单循环 | 否 | `—` | 原文 |
| `hajinezhad2019perturbed` (PProx-PDA), `10.1007/s10107-019-01365-4` | 线性等式，$f+h$，**紧凸 $X$** | 移动前一点 $x^r$（度量 $B^\top B$） | 零中心阻尼 $(1-\rho\gamma)\lambda^r+\rho(Ax^{r+1}-b)$ | 单次固定，但 $1/\rho\propto\epsilon$ | $\gamma, \rho^{-1}\propto\epsilon$ | $O(\epsilon^{-4})$ 平稳残差（Cor 2） | 单循环 | 否（索引片段无截断） | `U` | 原文（部分） |
| `xie2021proximal` (ProxAL), `arXiv:1908.00131` | 光滑非线性等式 | 移动前一点 $x^k$ | 无 | 单次固定，$\rho=\Omega(\epsilon^{-\eta})$ | $\beta=O(\epsilon^\eta)$，$\rho=\Omega(\epsilon^{-\eta})$ | $O(\epsilon^{-(2-\eta)})$ 外层 KKT | 双循环 | 否（满秩 Jacobian） | `C` | 原文 |
| `li2021rate` (iALM), `arXiv:2007.01284` | 仿射/非线性等式复合 | 内层 iPPM 中心 | 无，可和步长 $w_k$ | 几何递增 $\beta_k$ | 内层精度与最大 $\beta_k$ | $\tilde O(\epsilon^{-2.5})$ 仿射 / $\tilde O(\epsilon^{-3})$ 非线性 KKT | 三循环 | 否（可和 $w_k$） | `C` | 原文 |
| `zhang2020proximal`, `arXiv:1812.10229` | 线性等式 + 盒约束 | 平均中心 $z^t$ | 无 | 常数 | 无 | $O(\epsilon^{-2})$ KKT（Thm 4.2），乘子有界（Thm 2.4） | 单循环 | 否 | `C` | 原文 |
| `zhang2022global`, `arXiv:2006.16440` | 线性等式 + 多面体 | 平均中心 $z^t$ | 无 | 常数 $\rho\ge 0$ | 无 | $O(\epsilon^{-2})$ KKT（Thm 2.4，Hoffman 界） | 单循环 | 否 | `U` | 原文 |
| Zhang–Pu–Luo, `arXiv:2207.06304` | 线性等式 + 紧凸集 $X$ | 平均中心 $z^t$ | 无 | 常数 $\gamma\ge 0$ | 无 | $O(\epsilon^{-2})$ 平稳解（Thm 1） | 单循环 | 否 | `—` | 原文 |
| Pu–Sun–Zhang, `arXiv:2408.15047` | 紧凸集 + 凸非线性不等式 | 平均中心 $z^t$ | 无（无 AL 罚） | 常数近端系数 | 无 | $O(\epsilon^{-2})$ KKT（Thm 1） | 单循环 | 是，对偶盒 $[0,B]^m$ | `—` | 原文 |
| Zeng–Yin–Zhou MEAL/LiMEAL, `arXiv:2101.08519` | 线性等式，弱凸目标 | 对整变量 $x$ 取 AL Moreau 包络，平均中心 $z^k$ | 无 | 常数（强假设）或 $\Theta(K)$（弱分支） | 弱分支罚 $\Theta(K)$ | $o(\epsilon^{-2})$ / $O(\epsilon^{-2})$ Moreau 残差 | 子问题 / 单循环 LiMEAL | 否 | `—` | 原文 |
| `kong2023iteration` (IAIPAL), `arXiv:2008.00562` | 线性等式复合 | 移动前一点 $z^{k-1}$ | 无（稀疏经典步） | 重启递增 $c_\ell$ | 罚 $c = \Theta(\epsilon^{-1})$ | $O(\epsilon^{-2.5}\log^2\epsilon^{-1})$ ACG 步 KKT | 多循环 | 否 | `U` | 原文 |
| `luSingleLoopGradientDescent2022` (GDPA), `arXiv:2207.05650` | 光滑函数不等式 | 移动前一点 $x^r$ | 前一点近端 + 零中心衰减 $\gamma_r$ | 递增 $\beta_r\asymp r^{1/3}$ | 罚 $\asymp\epsilon^{-1}$，正则 $\asymp\epsilon$ | $O(\epsilon^{-3})$ KKT（Cor 1） | 单循环 | 仅投影到 $\lambda\ge 0$ | `C` | 原文 |
| Kim, `arXiv:2305.05009`, ORL 2023 | 光滑非线性等式 | prox-linear 前一点 $x_k$ | $-\frac{1}{2\rho}\lVert \lambda-\mu \rVert^2$，**松弛移动中心** $\mu$（几何可和 $\delta_k$） | 常数 | 无 | 仅渐近子列 KKT（Thm 2） | 单循环 | 否 | `—` | 原文 |
| Kim, `arXiv:2306.11299` | 线性等式 + 非光滑 $h$ | prox-grad 前一点 $x_k$ | 同上，几何可和 $\delta_k$ | 常数 | 无 | Thm 4.9 声称 $O(\epsilon^{-2})$ KKT（Lem 4.3 Eq. 28 存疑） | 单循环 | 否（Lem 3.1） | `—` | 原文 |
| Moon 等, `arXiv:2406.17107v2` | 函数不等式 + 松弛变量 | 近端模型前一点 | AL 含 $-\frac{1}{2\rho}\lVert \lambda-\mu \rVert^2$，**松弛移动中心** $\mu$（调和**非可和** $\delta_k$） | 常数 | $\delta_k$ 调和衰减（$\log$ 因子） | $\tilde O(\epsilon^{-2})$ 期望 KKT（Thms 20/31） | 单循环 PPALA / 子问题 PLADA | 无显式裁剪，但 **Assump. 7 假设乘子有界** | `—` | 原文 |
| `huang2025stochastic`, `arXiv:2504.07607` | 随机光滑 + 线性不等式 | 平均中心 $z_t$（用旧 $x_t$） | 无 | 常数 $\rho\ge 0$ | 步长 $\asymp T^{-1/2}$ | $O(\epsilon^{-4})$ / STORM $O(\epsilon^{-3})$ 期望近端平稳 | 单循环 | 否（允许无界对偶域） | `U` | 原文 |
| `elbourkhissi2025linearized` (L-AL), `arXiv:2301.08345v2` | 光滑非线性等式 | Gauss–Newton 前一点 $x_k$ | 无，线性化残差步 | 常数 | 无 | $O(\sqrt{\rho}\epsilon^{-2})$ KKT（需满秩/LICQ） | 单循环 + 回溯 | 否 | `C` | 原文 |
| `elbourkhissi2025perturbed` (LiPAL), `arXiv:2503.01056` | 非线性等式含非光滑复合 | 前一点 $x^k$ | **固定锚点** $y_\tau^k=\tau y^0+(1-\tau)y^k$ | 单次固定，$\rho=\Theta(\tau/\epsilon)$ | $\rho,\beta=\Theta(\epsilon^{-1})$ | $O(\epsilon^{-3})$ KKT（Thm 1, Eq. 25） | 单循环（凸子问题） | 否（广义 LICQ） | `C` | 原文 |
| `liu2026fixed` (NR-LALM), `arXiv:2608.19847` | 光滑非线性等式 | Gauss–Newton 前一点 $x_k$ | 无，经典乘子更新 | 常数 | 随机重启动（确定性无） | $O(\epsilon^{-2})$ KKT（需一致 LICQ，Thm 2.12） | 单循环（SPD 求解） | 否（Thm 2.10 推出有界） | `C` | 原文 |
| `zhu2026primal` (LSALM), `arXiv:2604.04130` | 非光滑 + 正交约束 $X^\top X=I$ | 平均中心 $Z^k$ + 线性化 | 零中心 $-\frac{\varepsilon}{2}\lVert Y \rVert_F^2$ | 充分大常数 | $\varepsilon,\beta\asymp K^{-1/3}$ | $O(\epsilon^{-3})$ KKT（Thm 4.10） | 单循环无 retraction | 是，投影至紧 $\mathcal{Y}$ | `C` | 原文 |
| `zhu2026nonconvex`, `arXiv:2607.08954v2` | 复合函数不等式 | 平均中心 $z^k$ + 精确 prox-linear | 零中心 $-\frac{r_y}{2}\lVert y \rVert^2$ | 充分大常数 | $r_y,\beta\asymp K^{-1/3}$ | $O(\epsilon^{-3})$ 外层 KKT（Thm 4.1） | 精确子问题 | 是，紧对偶截断 | `C` | 原文 |
| Zhang–Zhang–Xu–Dai ALDER, `arXiv:2611.00691` | NC-C minimax + 非线性耦合不等式 | 平均中心 $z^t$ | 零中心 $-\frac{\rho}{2}\lVert y \rVert^2$ + 松弛乘子 $\sum\theta_t\le 1$ | 单次固定，$\gamma_\epsilon=O(\epsilon^{-1})$ | $\gamma_\epsilon\asymp\epsilon^{-1}$，$\rho_\epsilon\asymp\epsilon$ | $O(\epsilon^{-4})$ NC-C / $O(\epsilon^{-3.5})$ NC-SC KKT | 单循环 | 是，$\mathbb R_+^p$ 投影（$\theta_t$ 可和致有界） | `—` | 原文 |
| Zhou 等 SSN-ALM, `arXiv:2103.02855`, MP 2023 | 矩阵流形非光滑复合 + 非线性约束 | 无（Moreau 消元） | 无 | 递增 $\sigma_k$ | 无 | 全局收敛 + 局部超线性 SSN | 双循环 | 否（罚超乘子增长） | `—` | 原文 |
| De Marchi–Jia–Kanzow–Mehlitz, `arXiv:2203.05276`, MP 2023 | $f+g$ + 非线性集合约束 | 内层近端求解器 | safeguarded 乘子 | 自适应递增 | 内层容差 | 渐近平稳与可行性 | 双循环 | 是（safeguard） | `—` | 原文 |
| Zhu–Chen–Zhang–Wen, `arXiv:2208.14196`, JSC 2023 | 凸复合锥不等式 | 现行迭代近端/外推 | 无（AL 鞍点 Eq. 13） | 常数 $\rho\ge 0$ | 无 | $O(1/N)$ 遍历间隙 / 线性（仿射正则） | 单循环 | 投影至对偶锥 | `—` | 原文 |
| Wang–Pong–Woodstock, `arXiv:2605.22539` | 凸/复合不等式约束 | 无（Frank–Wolfe 步） | 无（可和递减对偶步长） | 递增 $\lambda_k\uparrow\infty$ | 递增/递减调度 | 次线性可行性与次优性（Thm 3.1） | 单循环 | 非负投影 | `—` | 原文 |
| `deng2026augmented`, `arXiv:2510.16827`, SIAM Rev. 2026 | 综述（凸/非凸/复合/流形） | 综述多种机制 | §2.1.6 鞍点；§2.2.2–2.2.3 复合 Moreau AL | 综述 | 综述 | 综述强对偶（Thm 2.10）与复杂度 | 综述 | 视方法 | `C` | 原文 |

### 1c. Minimax 机制与复杂度下界（对照）

| 文献（key 或 arXiv/DOI） | 问题类 | 原始近端中心 | 对偶正则（权重与中心） | 罚常数？ | 依赖 $\epsilon$ 参数 | 复杂度与平稳度量 | 循环 | 需投影？ | 引用 | 核对 |
|---|---|---|---|---|---|---|---|---|---|---|
| `lu2020hybrid` (HiBSA), `arXiv:1902.08294` | 分块 NC-C / NC-L minimax | 现行迭代代理模型 | 零中心递减 + 前一点近端 | N/A | 正则 $\asymp k^{-1/4}$ | $\tilde O(\epsilon^{-4})$ 联合近端残差 | 单步（NC-L）/ 双步 | 是，紧对偶域 | `C` | 原文 |
| `zhang2020smoothed` (Smoothed-GDA), `arXiv:2010.15768` | 光滑 NC-C minimax | 平均中心 $z^t$ | 无 | N/A | $\beta = O(\epsilon^2)$ | $O(\epsilon^{-4})$ GS（有限极大结构 $O(\epsilon^{-2})$） | 单循环 | 是，紧凸 $Y$ | `C` | 原文 |
| `xu2023unified` (AGP), `arXiv:2006.02032` | 光滑 NC-C / C-NC minimax | NC-C 无 | 零中心递减 $c_k\asymp k^{-1/4}$ | N/A | $c_k\asymp k^{-1/4}$，步长 $\asymp k^{-1/2}$ | $O(\epsilon^{-4})$ GS | 单循环 | 是，紧凸 $X,Y$ | `C` | 原文 |
| `pan2021efficient`, `10.1007/s10589-020-00237-4` | NC-linear minimax | 未核 | 交替梯度投影含正则（摘要） | N/A | 未核 | $O(\epsilon^{-3})$ 投影梯度步 | 单循环（RADA 表 1） | 是 | `C` | 摘要/二手 |
| `he2024approximation`, `10.1007/s10898-024-01383-3` | 非光滑 NC-linear minimax | 近似近端梯度（摘要） | 未核 | N/A | 未核 | $O(\epsilon^{-3})$ 平稳解 | 待核 | 待核 | `C` | 摘要 |
| `zheng2023universal` (DS-GDA), `arXiv:2212.12978` | 光滑 NC-NC / NC-C minimax | 平均中心 $z^t$ | $-\frac{r_2}{2}\lVert y-v^t \rVert^2$，**平均移动中心** $v^t$ | N/A | $\beta = \mu = O(\epsilon^2)$ | $O(\epsilon^{-4})$ GS/OS（凹） | 单循环 | 是，紧凸 $X,Y$ | `C` | 原文 |
| Zheng–So–Li DS-OGDA, `arXiv:2506.07397` | 光滑 minimax | 平均中心 $z^t$ | 移动中心 $v^{t+1}=v^t+\beta_y(y^t-v^t)$ + 乐观梯度 | N/A | 视问题类别 | $O(\epsilon^{-4})$ GS/OS（NC-C，Thm 3） | 单循环 | 是；NC-C 只需 $Y$ 紧，$X$ 闭凸 | `—` | 原文 |
| `li2025nonsmooth` (Smoothed PLDA), `arXiv:2209.10825`, MP 2025 | 非光滑 NC-NC minimax | 平均中心 $z^k$ | 无 | N/A | $\beta = O(\epsilon^2)$（凹） | $O(\epsilon^{-4})$ GS/OS（凹） | 单循环 | 是，紧凸 $X,Y$ | `U` | 原文 |
| Aybat–Hu–Deng sm-MGDA, `arXiv:2510.22065` | 流形非光滑 NC-(S)C minimax | 仅强凹用 EMA | $\mu=0$ 时零中心衰减 $-\frac{\theta_t}{2}\lVert y \rVert^2$ | 常数 landing 罚 $\rho$ | $\theta_t\downarrow 0$ | $O(\epsilon^{-4})$ 平稳（$\mu=0$） | 单循环无 retraction | 球投影 + 紧 $Y$ prox | `—` | 原文 |
| `li2026smoothing`, `arXiv:2602.14185v2` | 光滑 NC-C minimax | 平均中心 $z^t$ | 零中心 $-\frac{r_y^t}{2}\lVert y \rVert^2$ | N/A | $r_y,\beta^t\asymp\epsilon$（GS） | 算法专属紧界：PGDA $\Theta(\epsilon^{-4})$，PSGDA $\Theta(\epsilon^{-3})$ GS；PS-FOAM $\tilde O(\epsilon^{-2.5})$ | 单循环 / FOAM 双循环 | 是，紧凸 $Y$ | `C` | 原文 |
| `zhang2026matching` (MC-EGM), `arXiv:2609.17973v2` | 光滑 NC-C minimax（仅**光滑 $G$**） | 平均中心 $z^t$ | 零中心 $r_y=\Theta(\epsilon)$ + 动量外梯度 | N/A | $r_y,\beta,\alpha$（$\beta\asymp\sqrt{\epsilon}$） | **单循环 $\Theta(\epsilon^{-2.5})$ GS** / $\Theta(\epsilon^{-3})$ OS（零响应紧下界） | 单循环（含热启动） | 是，投影至紧 $Y$ | `C` | 原文 |
| `pan2026optimal` (Tracked-FOAM), `arXiv:2609.14235v2` | 光滑 NC-C minimax | 跟踪近端中心 | 零中心依赖 $\epsilon$ | N/A | 对偶正则与收缩预算 | 确定性一阶类紧界 $\Theta(\epsilon^{-2.5})$ GS / $\Theta(\epsilon^{-3})$ OS | 多循环嵌套 | 是，紧凸 $Y$ | `C` | 原文 |
| Wu–Gu–Yang, `arXiv:2609.14233v1` | 光滑 NC-C minimax（下界） | N/A | N/A | N/A | 困难实例维数/尺度 | 确定性 $\Omega(\epsilon^{-3})$、随机 $\Omega(\epsilon^{-6})$ OS 下界（Thms 4.1/5.5） | 下界 | 紧 $Y$ | `—` | 原文 |
| `ke2026efficient`, `arXiv:2609.25752v1` | 非光滑复合 minimax | 嵌套近端点 $x^t$ | 固定初始中心 $y^0$，$\mu=\Theta(\epsilon/D)$ | N/A | 正则与停止容差 | $O(\epsilon^{-2.5})$ 联合平稳（Thm 4） | 嵌套多循环 | prox 落入有界域 | `C` | 原文 |
| `mahdavinia2022tight`, `arXiv:2210.09382` | NC-SC/NC-C minimax | N/A | N/A | N/A | 无 | 任意步长下算法专属下界 $\Omega(\kappa\Delta\epsilon^{-2})$（§5） | 单循环下界 | 无 | `C` | 原文 |
| `liu2026lower`, `arXiv:2502.17770`, MOR 2026 | 仿射约束复合非凸（下界） | N/A | N/A | N/A | 困难实例构造 | 含 prox 一阶类下界 $\Omega(\epsilon^{-2})$ KKT（Thm 1） | FOM 类下界 | 否 | `C` | 原文 |
| Lu–Mei FAL, `arXiv:2301.02060`, MP 2025 | 耦合不等式约束 NC-C minimax | 内层 PPM 中心 | 内层 $-\frac{\sigma_y}{2}\lVert y \rVert^2$，$\sigma_y=O(\epsilon)$ | 几何递增 $\rho_k=\tau^{-k}$ | $\rho_k\uparrow\epsilon^{-1}$，$\sigma_y\asymp\epsilon$ | $O(\epsilon^{-4}\log\epsilon^{-1})$ 约束 / $\tilde O(\epsilon^{-2.5})$ 无约束内层 | 三循环 | 是，紧 $X,Y$ 及乘子界 | `—` | 原文 |

*(注：`huang2502.19764` Huang–Lin–Xu `arXiv:2502.19764` 与 Chen–Ji–You 2016 SISC 仅读到摘要且不涉及复合单块常数罚核心机制，本表略去。)*

## 2. 问题回答（Q1、Q3、Q4）

### Q1：谁最早把复合问题的 reduced / Moreau 包络 AL 写成光滑 min-max 问题

1. **凸规划源头**：Rockafellar（1976，`rockafellar1976augmented`，§4–5）建立了增广拉格朗日、Moreau–Yosida 正则化与原始对偶极大极小近端点法的等价框架；Li–Sun–Toh（SSNAL，`arXiv:1607.05428`，2018）将其系统用于大规模凸复合子问题。
2. **复合问题光滑 reduced AL 与原始对偶动力学（2016）**：已核文献中，**Dhingra–Khong–Jovanović**（`arXiv:1610.04514`，2016 首发 / IEEE TAC 2019）最早在欧氏单块复合 $f(x)+g(Tx)$（线性 $T$）上消去分裂变量 $y=Tx$ 得到 $C^1$ 的 Moreau 包络 proximal AL（Thm 1），并在其上运行常数 $\mu$ 的 Arrow–Hurwicz–Uzawa 原始对偶梯度流（§IV）。收敛性仅在凸/强凸下成立，无非凸 $\epsilon$-复杂度。
3. **非凸流形复合双循环路线（2019–2024）**：Deng–Peng MIALM（`arXiv:1911.09900`）、Zhou 等 SSN-ALM（`arXiv:2103.02855`）、ManIAL（`arXiv:2404.05121`）与 RiAL（`arXiv:2410.00482`，支持非线性 $A$）均采用同一 Moreau reduced AL 光滑化，但全部为双循环外层递增罚。
4. **Fenchel 共轭路线与综述区分**：RADA（`xu2026rada`）与 StoRADA-RM（`2609.04116`）走 Fenchel 共轭 $\langle A(x),y \rangle - h(y)$ 极大极小路线，靠 $\lambda \propto \epsilon$ 的对偶正则实现值函数光滑（§5.1 仅作 AL 关联）。SIAM Review（`deng2026augmented`）§2.1.6 仅讨论一般约束凸 AL 鞍点及变量 $\rho$ 非凸强对偶（Cited ref `2208.14196` 为凸锥不等式）；复合 Moreau 消元与鞍点形式位于 §2.2.2–2.2.3（Eqs. 2.31–2.37）。
5. **空白**：在不引入流形紧性、允许非线性 $\mathcal{A}$ 的非凸复合问题 (P) 上，尚无已有文献在常数罚下把 reduced AL $\mathcal{D}_\rho$ 系统作为光滑 NC-C minimax 进行单循环复杂度与紧下界分析。

### Q3：单块复合与一般约束的分离，及复合单块已有正则化思路

单块复合 $\min f(x)+h(A(x))$ 文献集中于 1a 表中的九篇工作；其余论文虽常出现 composite 一词，问题类均不同：Kim（`2306.11299`）为 $f(x)+h(x)$ 加线性等式；MEAL/LiMEAL（`2101.08519`）对整个原始变量 $x$ 取 AL 的 Moreau 包络；Zhu–Li（`zhu2026nonconvex`）为复合函数不等式约束；LSALM（`zhu2026primal`）为正交约束；LIPAL（`elbourkhissi2025perturbed`）为非线性等式框架。针对**单块复合**已核的正则化思路仅三类：

- **直接对偶变量光滑化**：Böhm–Wright（`bohm2021variable`，欧氏线性 $A$）递减光滑参数 $\mu_k \asymp k^{-1/3}$；RADMM（`2211.02163`）对 $g_\gamma$ 平滑且取 $\rho=1/\epsilon$。
- **Fenchel 对偶零中心 + 前一迭代中心**：RADA 与 StoRADA-RM（流形非线性 $A$）采用零中心正则 $-\frac{\lambda}{2}\lVert y \rVert^2$（$\lambda \asymp \epsilon$ 或 $\lambda_k \asymp k^{-1/3}$）叠加前一迭代中心项 $-\frac{\beta_k}{2}\lVert y-y^k \rVert^2$ 。
- **可和递减对偶步长**：ManIAL（双循环）与 Adaptive RADMM（单循环，递增 $\rho_k$）通过可和乘子步长控制增长。
- **空缺**：将**移动平均原始中心**与**常数罚下的松弛移动对偶中心**联合用于单块复合 reduced AL，无已核先例。

### Q4：新意探针逐项判定

- **Q4(a) 单循环无投影乘子有界性：部分情形「是」，Nesterov 外推乘子情形「否」。**
  已有无投影有界机制分三类：（1）直接利用 $\partial h$ 有界性（`RiAL` `2410.00482` Lem 3.3 对非线性 $A$ 证 $\lVert z^k \rVert \le L_h$，属双循环递增罚；`RADMM` `2211.02163` Lem 5 证明 Eq. (30) 单循环证 $\lVert \lambda^k \rVert \le L_g$，需 $\rho=1/\epsilon$）；（2）可和乘子步长（`Adaptive RADMM` `2510.18617` Eq. 16；`ManIAL` `2404.05121` Eq. 3.31；`ALDER` `2611.00691` $\sum \theta_t \le 1$ 配非负投影）；（3）CQ / 误差界或可和中心（`NR-LALM` Thm 2.10、`L-AL`、`LiPAL`、`Zhang–Luo` 2020/2022、`Kim` `2306.11299` Lem 3.1）。上述均仅处理**非外推乘子**，无工作针对系数 $1+\omega \gt 1$ 的 Nesterov 外推序列证得无投影有界性。
- **Q4(b) 带松弛 $\beta$ 的移动对偶中心：在一般约束/紧域 minimax「是」，在复合 reduced AL「否」。** 最直接的先例是 DS-GDA（`zheng2023universal`，Alg. 1 第 5 行 $v^{t+1}=v^t+\mu(y^{t+1}-v^t)$，常数 $\mu\in(0,1)$，对偶正则 $-\frac{r_2}{2}\lVert y-v\rVert^2$，需投影到紧 $Y$；本地全文 `memory/literature/readings/dsgda-2212.12978/` L183–195）。它与 $\mathcal C_\theta$ 的对偶中心形式相同，正文 `LRALMFamily.tex` L255–256 已写明 $(\alpha,\beta)\in(0,1)^2$ 对应 DS-GDA。
  （1）`Kim`（`2305.05009` Eqs. 3.3–3.5；`2306.11299` Eqs. 8, 11）与 `Moon 等`（`2406.17107v2` Eqs. 19, 21）已在 reduced/PPAL 中使用 $-\frac{1}{2\rho}\lVert \lambda-\mu \rVert^2$ 与 $\mu^+ = \mu + \sigma_k(\lambda-\mu)$；差异在于前者分别采用几何可和或调和非可和递减步长、精确极大化对偶步、处理显式约束，且 Moon 依赖 Assumption 7 假设乘子有界。（2）`DS-GDA`（`zheng2023universal` §2）与 `DS-OGDA`（`2506.07397` Alg. 1）在光滑 minimax 中使用移动中心 $v^t$，但需紧对偶域投影且仅得 $O(\epsilon^{-4})$。在 (P) 的 reduced AL 上尚无此类工作。
- **Q4(c) 单循环 $O(\epsilon^{-5/2})$ 上界与族级紧下界：一般紧域 minimax 单循环上界「是」；(P) 上单循环常数罚 ALM 与族级下界「否」。**
  （1）**上界**：`MC-EGM`（`zhang2026matching` Thm 3.1(ii)）在紧凸对偶域 $Y$ 上用投影阻尼外梯度与动量实现单循环 $O(\epsilon^{-5/2})$ GS，但其仅覆盖光滑 $G$ 且需投影；复合多循环 $\tilde O(\epsilon^{-5/2})$（`IAIPAL`、`iALM` 仿射、`Tracked-FOAM`、`ke2026efficient`）均非单循环。（2）**下界**：现有紧下界为算法专属（`li2026smoothing` Thms 3.2/3.4；`mahdavinia2022tight` §5）或一般一阶类下界（`pan2026optimal`、`zhang2026matching`、`Wu–Gu–Yang` `2609.14233`、`carmon2020lower`、`liu2026lower`），无面向 (P) 上单循环 ALM 算法族的族级紧下界。

## 3. 引言 B 段推荐引用、措辞与标点自检

针对 `Introduction.tex` L130–153（及 `gemini-ab2.md` B 段），以下三句可直接替换 B 段前半部分（肯定前人工作 → 局限 → 开放问题），严格遵循：**首句不重复 A 段已引的 `li2026smoothing` 与 `xu2026rada`**、**不把 PSGDA 作用于 $\mathcal{D}_\rho$ 归因于 `li2026smoothing`**、**不声称 $\mathcal P_s$ 为新 ALM 工具**、使用 **`constant penalty`**、无破折号与括号引用、新增 bib key 均标注 `NEW` 与 arXiv ID：

```latex
In constrained nonconvex optimization, a quadratic dual regularizer also lets single-loop ALMs keep a constant penalty, centered at zero in the linearized ALM for orthogonality constraints~\cite{zhu2026primal} and at a relaxed auxiliary multiplier in proximal-perturbed Lagrangian methods~\cite{NEW:kim2023false,NEW:moon2024beyond}. These guarantees, however, rely on a dual regularization parameter of order \(\epsilon^{-1}\) together with dual projection~\cite{zhu2026primal}, on linear constraints with a compact domain of the nonsmooth term~\cite{NEW:kim2023false}, or on multiplier iterates assumed to stay in a compact set~\cite{NEW:moon2024beyond}. Together with existing lower bounds that cover only general first-order method classes at order \(\epsilon^{-2}\)~\cite{carmon2020lower,liu2026lower} or individual primal-dual algorithms under prescribed stepsizes~\cite{mahdavinia2022tight,li2026smoothing}, they leave unclear whether parameter growth is necessary and what complexity single-loop primal-dual methods attain on Problem~\eqref{prob:main} with a constant penalty.
```
`NEW:kim2023false` = Kim, arXiv:2306.11299（compact $\mathrm{dom}\,h$ 见其 Assumption「Bounded domain」）；`NEW:moon2024beyond` = Moon–Kim–Chandra–Brinton–Hashemi, arXiv:2406.17107v2（Assumption 7）。key 名为占位，入 bib 时自定。第三句沿用原 B 段下界句的口径；若保留原两句，只粘贴前两句。

### 需要改写的引言现有表述（已逐行核对）

1. **`Introduction.tex` L87–88**（`a convergence theory for nonconvex ALMs with a constant penalty is still lacking~\cite{Alacaoglu24a,deng2026augmented}`）：当前说法过宽。线性/多面体/凸约束非凸 ALM 已有常数罚理论（如 `zhang2020proximal`、`zhang2022global`、`huang2025stochastic`、`arXiv:2207.06304`、`arXiv:2306.11299`、`arXiv:2406.17107`）。建议改写为限定至「无 CQ、无误差界且无先验乘子有界假设的一般非线性复合问题 (P)」。
2. **`Introduction.tex` L144–147**（即任务提示中的 L1265–1268 对应位置，全文唯一命中为 L147 `\(\mathcal P_s\) is new as an ALM tool for Problem~\eqref{prob:main}`）：必须删除「new as an ALM tool」论断；按 `gemini-ab2.md` 改为正面说明 $\mathcal{P}_s$ 结合已有 minimax 二次正则项与 $\mathcal{D}_\rho$，并引用 `Lemma~\ref{lem:effective-penalty}` 阐明有效罚提升至 $\rho+s$。
3. **`Introduction.tex` L150–152**：含 AI 形容词 `compelling` 且复述 A 段对 `li2026smoothing` 的描述，应如 `gemini-ab2.md` 一并删除。

### `refer.bib` 中已有但未引（`U`）的推荐条目

- `hajinezhad2019perturbed`（Hajinezhad–Hong PProx-PDA）：引于 `Introduction.tex` L68–75（单循环扰动 ALM），需与本文对偶阻尼更新区分（其紧凸 $X$ 上阻尼系数 $\gamma$ 与 $1/\rho$ 均依赖 $\epsilon$，得 $O(\epsilon^{-4})$）。
- `zhang2022global`（Zhang–Luo SIOPT 2022）：引于 `Introduction.tex` L78–86（常数罚 ALM 段落），说明多面体线性约束下无需 LICQ 即可借 Hoffman 界获 $O(\epsilon^{-2})$ 常数罚收敛。
- `huang2025stochastic`（Huang–Zhang–Alacaoglu ICML 2025）：引于 `Introduction.tex` L78–86 或 `Conclusion.tex`，说明线性不等式随机情形下常数罚配合平均中心与 $T^{-1/2}$ 步长可得 $O(\epsilon^{-4})$ / STORM $O(\epsilon^{-3})$。
- `li2025nonsmooth`（Li–Zhu–So MP 2025）：引于 `Preliminaries.tex` L165 附近，支撑 GS 与 OS 度量等价性区分；`kong2023iteration`（IAIPAL）可补引于 `Introduction.tex` L65（多循环复合 ALM）。

### 建议新增进 `refer.bib` 的条目（`NEW`）

1. **Dhingra, Khong, and Jovanović**, *The Proximal Augmented Lagrangian Method for Nonsmooth Composite Optimization*, `arXiv:1610.04514`, *IEEE Trans. Automat. Control* 64(7):2861–2868 (2019), DOI `10.1109/TAC.2018.2867589` — 引于 `Preliminaries.tex` §2.2（`eq:reduced-al` 处，交代复合光滑 reduced AL 与梯度流来源）。
2. **Deng and Peng (MIALM)**, *A manifold inexact augmented Lagrangian method for nonsmooth optimization on Riemannian submanifolds in Euclidean space*, `arXiv:1911.09900`, *IMA J. Numer. Anal.* 43(3):1653–1684 (2023), DOI `10.1093/imanum/drac018` — 引于 `Introduction.tex` L61–67（流形复合递增罚双循环 ALM）。
3. **Deng, Hu, Wu, and Wen (ManIAL)**, *Oracle Complexities of Augmented Lagrangian Methods for Nonsmooth Composite Optimization on a Compact Submanifold*, `arXiv:2404.05121`, *Math. Oper. Res.* (2025), DOI `10.1287/moor.2024.0498` — 引于 `Introduction.tex` L61–67（流形线性复合 $O(\epsilon^{-3})$ 双循环 ALM）。
4. **Xu, Jiang, Liu, and So (RiAL)**, *On the Oracle Complexity of a Riemannian Inexact Augmented Lagrangian Method for Riemannian Nonsmooth Composite Problems*, `arXiv:2410.00482`, *Optim. Lett.* (2025) — 引于 `Introduction.tex` L61–67 及 `Preliminaries.tex`（非线性 $A$ 流形复合，基于 $\partial h$ 的无投影界）。
5. **Xu, Jiang, Liu, and So (StoRADA-RM)**, *A Stochastic Riemannian Alternating Descent Ascent Method for Nonsmooth Composite Expectation Optimization on Riemannian Manifolds*, `arXiv:2609.04116` (2026) — 引于 `Introduction.tex` A 段或 `Conclusion.tex`（非线性 $A$ 随机流形复合 $O(\epsilon^{-3})$）。
6. **Kim**, *A Lagrangian-Based Method with "False Penalty" for Linearly Constrained Nonconvex Composite Optimization*, `arXiv:2306.11299` (2023) — 引于 `Introduction.tex` B 段与 Related Work（常数罚 + 松弛移动对偶中心先例）。
7. **Moon, Kim, Chandra, Brinton, and Hashemi**, *Beyond Convexity: Proximal-Perturbed Lagrangian Methods for Efficient Functional Constrained Optimization*, `arXiv:2406.17107v2` (2024/2025) — 引于 `Introduction.tex` B 段与 Related Work（含 AL 罚项的移动对偶中心先例，依赖 Assumption 7）。
8. **Zhang, Zhang, Xu, and Dai (ALDER)**, *ALDER: A Single-Loop Augmented-Lagrangian Damped Extragradient Method for Nonconvex–Concave Minimax Problems with Nonlinear Coupled Constraints*, `arXiv:2611.00691` (2026) — 引于 `Introduction.tex` L68–75 或 `Conclusion.tex`（单循环 $\gamma=O(\epsilon^{-1})$ 约束 minimax ALM）。
9. **Zhang, Pu, and Luo**, *On the Iteration Complexity of Smoothed Proximal ALM for Nonconvex Optimization Problem with Convex Constraints*, `arXiv:2207.06304` (2022) — 引于 `Introduction.tex` L78–86（凸约束常数罚 $O(\epsilon^{-2})$ 补充对照）。
10. **Wu, Gu, and Yang**, *Lower Bounds for Nonconvex-Concave Minimax Optimization*, `arXiv:2609.14233v1` (2026) — 引于 `Introduction.tex` 下界对比或相关工作（确定性 $\Omega(\epsilon^{-3})$ 与随机 $\Omega(\epsilon^{-6})$ OS 下界）。

## 4. 新意边界清单（Cannot Claim）

| 必须避免的宣称 | 前人证据（论文与位置） | 可安全宣称的替代结论 |
|---|---|---|
| 首次把 (P) 的 reduced AL 改写为光滑 NC-C minimax 问题 | Dhingra 等 `1610.04514`（Thm 1, §IV，线性 $T$）；MIALM `1911.09900`（§4.1）；ManIAL `2404.05121`（Eqs. 3.6–3.8）；RiAL `2410.00482`（§3.1）；SIAM Review `2510.16827`（§2.2.2–2.2.3） | 将**非线性 $\mathcal{A}$、无 CQ、常数罚**下 $\mathcal{D}_\rho$ 的光滑 NC-C 形式用于**单循环线性化 ALM 族的紧复杂度分析与加速** |
| $\mathcal{P}_s$ 是新 ALM 工具，或首次联合移动原始中心与对偶正则化 | LSALM `zhu2026primal`（Alg. 1）与 Zhu–Li `zhu2026nonconvex`（Alg. 1）已联合平均原始中心与零中心对偶正则；DS-GDA `zheng2023universal`（§2）已用双侧移动中心；Kim `2306.11299`（Eq. 8）与 Moon `2406.17107`（Eq. 19）已用 $-\frac{1}{2\rho}\lVert \lambda-\mu \rVert^2$ | $\mathcal{P}_s$ 将上述正则项系统引入无约束复合问题的 reduced AL $\mathcal{D}_\rho$，并以 `Lemma~\ref{lem:effective-penalty}` 阐明常数罚下有效罚由 $\rho$ 升至 $\rho+s$ 的机制 |
| 一般意义上的无投影乘子有界性是核心突破 | $\mathcal{C}_\theta$ 中 `UpperBounds.tex` Lem `lem:ub-reduction`（`eq:ub-dual-step`）仅为一行凸组合；$\lVert q \rVert \le L_h$ 属标准 Moreau 梯度界（RiAL `2410.00482` Lem 3.3、RADMM `2211.02163` Lem 5 证明 Eq. (30)）；MC-EGM 向已知球投影仅 $O(m)$ 成本 | 严格限定突破于 **Fast LRALM 外推系数 $1+\omega \gt 1$ 破坏凸组合后**，通过二次 Lyapunov 函数（`khlebnikov2011optimization`，Lem `lem:b2-prime-multiplier-bounds`）证得无投影一致有界 |
| 首次提出带松弛 $\beta$ 的移动对偶中心 $\mu$ | **DS-GDA `zheng2023universal` Alg. 1 已用常数松弛对偶中心**（正文 `LRALMFamily.tex` L255–256 已承认 $\mathcal C_\theta$ 含 DS-GDA）；Kim（`2305.05009` Eqs. 3.3–3.5；`2306.11299` Eq. 11）与 Moon 等（`2406.17107v2` Eqs. 19, 21）已用 $\mu^+ = \mu + \sigma_k(\lambda-\mu)$；DS-GDA/DS-OGDA 用双侧平均中心。且 D1 推导（结合 `lem:effective-penalty`）显示 $\beta$-松弛更新等价于在 $\mathcal{D}_{\rho+s}(x,\mu)$ 上以步长 $\beta s$ 做经典乘子梯度上升 | 区别于 Kim/Moon 的递减 $\sigma_k$、精确对偶极大化及约束假设（Moon 依赖 Assump. 7 乘子有界），本文分析**常数 $\beta\in[0,1]$ 与梯度对偶步**在 $\mathcal{D}_\rho$ 上的作用，并证明其不能改善族内下界 |
| 首个达到单循环 $O(\epsilon^{-5/2})$ 复杂度的算法 | MC-EGM `zhang2026matching`（Thm 3.1(ii)）在光滑 NC-C 紧域 $Y$ 上已达单循环 $O(\epsilon^{-5/2})$ GS。按主笔推导 D2（`verify_D.md`，MC-EGM 原文未述），若补足下有界、已知上界 $L_h$、$L_D$ 与 $\Delta$ 及小 $\epsilon$ 条件并投影到球 $\{\lVert \lambda \rVert \le L_h+1\}$，MC-EGM 作用在 $\mathcal{D}_\rho$ 亦以常数 $\rho$ 得 (P) 的 $O(\epsilon^{-5/2})$ KKT | 承认 MC-EGM 在紧域光滑 minimax 下的单循环 $O(\epsilon^{-5/2})$ 先例，主张 Fast LRALM 是**首个面向 (P) 的单循环常数罚 Nesterov 外推线性化 ALM**，无需投影与外梯度步，每步仅 1 次 $\mathcal{O}_{f,\mathcal{A}}$ 调用 |
| 首个证明单循环方法或 minimax 紧下界 | 算法专属紧界已有 Mahdavinia `mahdavinia2022tight`（§5）与 Li26 `li2026smoothing`（Thms 3.2/3.4, Cor 3.1）；一般一阶类下界已有 Tracked-FOAM `pan2026optimal`、MC-EGM `zhang2026matching`、Wu–Gu–Yang `2609.14233`（Thm 4.1）、Carmon `carmon2020lower`、Liu–Lin–Xu `liu2026lower` | 证明了 (P) 的问题类 $\mathcal{I}(\mathbf{C},\Delta)$ 上**单循环线性化 ALM 族 $\mathcal{C}_\theta$ 对全体常数中心步长 $(\alpha,\beta)\in[0,1]^2$ 的族级紧下界**（$\Theta(\epsilon^{-4})$ 与 $\Theta(\epsilon^{-3})$），定位 $\alpha$ 瓶颈 |
| 非凸 ALM 仍缺乏任何常数罚收敛理论（`Introduction.tex` L88） | 线性/多面体/凸约束或满秩 LICQ 下已有常数罚结果：`zhang2020proximal`、`zhang2022global`、`huang2025stochastic`、`2207.06304`、`liu2026fixed`、`elbourkhissi2025linearized`、`2306.11299`、`2406.17107` | 收窄为在**无 CQ、无误差界且无先验乘子有界假设**的非凸非线性复合问题 (P) 上缺乏单循环常数罚复杂度与加速理论 |

## 5. 核对状态与影响评估

1. **`pan2021efficient`（COAP 2021）与 `he2024approximation`（JOGO 2024）**：均处付费墙且无公开预印本，仅通过 Springer 摘要与 RADA（`2409.19588`）表 1 二手引用确认 $O(\epsilon^{-3})$ 速率及前者单循环结构；**其内部是否及如何使用 $\epsilon$-依赖对偶正则化仍属待核**。影响：若 `Introduction.tex` A 段保留将其与 `xu2026rada` 合并归因于 $\epsilon$-依赖对偶正则化的表述，需先通过机构库补核全文。
2. **`hajinezhad2019perturbed`（PProx-PDA, MP 2019）**：`verify_B` 已核对作者主页 PDF 关键页（Sec. 2.1, Cor. 1–2），确认紧凸 $X$、精度依赖的 $(\gamma, 1/\rho)$ 及 $O(\epsilon^{-4})$ 残差速率，全文其余辅助引理未逐一通读。影响：已足以支撑引言准确对比与命名区分，不阻断写作。
3. **Kim（`2305.05009`, `2306.11299`）收敛证明细节**：`codex.md` 提示其更强复杂度定理依赖一条未在文中证明一致成立的不等式（`2306.11299` Lem 4.3 Eq. 28），但移动对偶中心公式与参数性质已由原文充分确认；引用时按「论文声称」表述即可。
4. **背景引用条目（`Alacaoglu24a`、`sun2024dual_descent_alm_admm`、`sahin2019inexact`）及外围摘要条目（`2502.19764`、Chen–Ji–You 2016）**：本轮未核对前者全文、后者仅读摘要；均处于已有文献边界之外，不影响本文主线论断与新意边界。

## 6. 主理人审核记录（Antigravity）

起草：Gemini pro 子代理；核验：Gemini flash 子代理 A、B、C 与 pro 子代理 D，主理人抽查原文。审核结论与改动：

1. **DS-GDA 是常数松弛移动对偶中心的直接先例**（本地全文 Alg. 1 第 5 行）。Q4(b) 与 cannot-claim 已补。正文已在 `LRALMFamily.tex` L255–256 承认 $\mathcal C_\theta$ 含 DS-GDA，与此一致；新意只能落在「把这类中心放到 $\mathcal D_\rho$ 上并给出整族紧界」。
2. **B 段措辞已改**：原稿把 Kim 2306.11299 也写成「假设乘子有界」，与原文不符。Kim 由紧 $\mathrm{dom}\,h$ 推出乘子有界（Lemma 3.1），只有 Moon 直接假设（Assumption 7）。
3. **出处更正**：RADMM 的乘子界在 Lem 5 证明 Eq. (30)，输出称 $\epsilon$-平稳点；Böhm–Wright 的目标写作 $h(x)+g(Ax)$，$O(\epsilon^{-3})$ 结果对应分 epoch 的 Alg 2；DS-OGDA 的中心更新用 $y^t$ 与 $\beta_y$，NC-C 只需 $Y$ 紧。
4. **MC-EGM 对新意的影响**：推导 D2（`verify_D.md`）表明，MC-EGM 作用于投影到 $\lVert\lambda\rVert\le L_h+1$ 的 $\mathcal D_\rho$，在常数罚下已给出 (P) 的 $O(\epsilon^{-5/2})$。因此 Fast LRALM 的卖点只剩三项：无投影、Nesterov 对偶外推、ALM 形式。投影到已知球的代价很低，引言不宜把「无投影」作为主要优势。
5. **待核但不阻断写作**：`pan2021efficient`、`he2024approximation` 是否使用依赖 $\epsilon$ 的对偶正则（付费墙）。A 段把二者与 `xu2026rada` 并列归因于 $\epsilon$-dependent dual regularization 之前需补核；稳妥写法是只对 `xu2026rada` 这样归因。
6. 第 1 节中 Gemini 新增、未经子代理复核的行，都由主理人抽查了原文段落或交 C 核对（RADMM、Böhm–Wright、Prox-PDA、ProxAL、iALM、IAIPAL、SSN-ALM、Wang–Pong–Woodstock、DS-OGDA、FAL、Rockafellar 1976）。sm-MGDA（`2510.22065`）只在本地有全文，未复核，按「原文（未复核）」处理，不支撑任何新意判断。
