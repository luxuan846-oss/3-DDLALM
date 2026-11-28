# 非凸约束优化中的 CQ 与正则性条件：文献调研（2026-11-27）

**核心结论**：在一般非凸硬约束优化中，无约束规范（constraint qualification，CQ，即保证局部最优解满足一阶 KKT 必要条件的正则条件）时，局部极小点未必存在有限 KKT 乘子；现有无 CQ 算法分别证明了 scaled KKT / Fritz John（FJ，允许目标梯度系数为零的广义一阶必要条件）、允许乘子无界的近似 KKT（AKKT，序列一阶最优性条件）、弱驻点、已知可行初值下的近似 KKT 外层界或「近似 KKT 与不可行违约临界点二选一」等输出保证及其上界，而追求无缩放 $\epsilon$-KKT 的现有复杂度分析普遍施加紧集一致 LICQ、非奇异/PŁ 型违约梯度条件、扩展 MFCQ 或 Slater 型条件。复合优化问题 $\min_x f(x) + h(A(x))$ 在 $f, A \in C^1$ 且外层函数 $h$ 全域有限、凸时，次微分链式法则在全空间处处成立；引入分裂提升约束 $A(x) - y = 0$ 后，联合 Jacobian 处处行满秩，满足全局线性无关约束规范（LICQ，即有效约束梯度线性无关），且其最小行奇异值至少为 $1$ ；当 $h$ 进一步全局 $L_h$-Lipschitz 时，提升问题任意 KKT 乘子（以及满足 $q \in \partial h(y)$ 的提升证书乘子）自动满足 $\lVert q \rVert \le L_h$ ，无需对内层 Jacobian $J_A(x)$ 施加满秩或正奇异值下界假设。

---

## 总览

### 本文证书定义与计量约定

本文（Fast LRALM）考虑复合优化问题 $\min_x F(x) = f(x) + h(A(x))$ ，其中 $f$ 梯度 Lipschitz，$A$ 光滑且 Jacobian $J_A$ 有界、Lipschitz，$h$ 全域有限、凸且全局 $L_h$-Lipschitz。本笔记将**分裂提升模型的 unscaled $\epsilon$-KKT 证书**定义为：存在 $(x, y, q)$ 满足 $q \in \partial h(y)$ 、$\lVert \nabla f(x) + J_A(x)^\top q \rVert \le \epsilon$ 且 $\lVert A(x) - y \rVert \le \epsilon$ （全部残差均为欧氏范数一次幂，不除以乘子范数）。在本文相应复杂度定理的全部假设及参数选择下，算法输出该证书并给出对应复杂度界（具体定理编号与前提以本文正文相应复杂度定理为准；仅凭上述函数类假设本身不足以推出该证书的存在性，例如取 $f(x) = x$ 、$A = 0$ 、$h = 0$ 时满足上述光滑与 Lipschitz 条件，但驻点残差恒为 $1$ ）。

表 1 按 A、B、C、D、G、E 组顺序汇总 7 份报告覆盖的核心算法与理论文献。表中缩写定义如下：

- **FO**：确定性一阶 oracle（目标与约束函数值、梯度及 Jacobian-向量积）；
- **APG / ACG**：加速近端梯度步 / 加速复合梯度步；
- **SFO**：随机一阶梯度 oracle；
- **OGC / CGC / CFC**：目标随机次梯度 / 约束随机次梯度 / 约束随机函数值调用次数；
- **HVP**：Hessian-向量积调用次数。

表中区分各文献的原文显式界与笔记按指定参数构造追踪所得上界，并逐项标明输出对象（返回点或邻近见证点）、残差幂次及计数单位。

| 文献 | 条件 | 作用位置 | 证明中的作用 | 罚参数 | 复杂度与常数依赖（标明计数对象） | 输出概念（标明点与残差幂次） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Sahin 2019 | 正则条件 Eq. (18)；$g = 0$ 时为 Eq. (21) | 迭代区间 $K$ 上（假设） | 近似驻点推可行性与对偶残差；乘子有界来自可和缩放步长 | 几何增长，证明充分终止上界 $O(\nu^{-1}\epsilon^{-1})$ | FO：原文 Cor. 4.2 显式 $\tilde{\mathcal{O}}(\nu^{-3}\epsilon^{-4})$ （含 $Q^3$ ）；二阶 Cor. 4.3（附式 (23)）$\tilde{\mathcal{O}}(\nu^{-5}\epsilon^{-5})$ （含 $(Q')^5$ ）；式 (30)–(31) 代入观察见正文 | 返回点，$(\epsilon, \beta)$ AL 驻点（一次幂） |
| Li 2021 | Assumption 3 式 (15)；App. B 式 (48) | 全部迭代点（假设） | 推可行性界与控制 AL 势能差；乘子有界来自阻尼步长 | 几何增长，证明充分终止上界 $O(v^{-1}\varepsilon^{-1})$ | APG 步：原文非线性 $\tilde{O}(\varepsilon^{-3})$ 、仿射与凸约束 $\tilde{O}(\varepsilon^{-5/2})$ ；笔记按指定参数追踪上界分别含 $v^{-3}$ 、$v^{-5/2}$ 、$v^{-3}$ | 返回点，$\varepsilon$-KKT（一次幂） |
| Lin 2022 | (i) 凸 Slater；(ii) 全局非奇异 (55)/(6.3)；(iii) 无 CQ + 可行初值 | (i) 可行内点；(ii) 全紧域 $\mathcal{X}$ ；(iii) 初值 | (i) 乘子界与平方可行性界；(ii) 驻点推可行性与吸收增量；(iii) 初始罚项为零 | (i) $\sqrt{k+1}$ ，终止上界 $O(\varepsilon^{-1})$ ；(ii) $(k+1)^{1/3}$ ，终止上界 $O(\varepsilon^{-1})$ ；(iii) 预设固定 $\Theta(\varepsilon^{-2})$ | 近端梯度步：原文 (i) $\tilde{O}(\varepsilon^{-5/2})$ 、(ii) $\tilde{O}(\varepsilon^{-3})$ 、(iii) $\tilde{O}(\varepsilon^{-4})$ ；笔记追踪上界 (i) 含 $M^5$ 、(ii) 含 $\nu^{-7}$ | 返回点，(i)(ii) $\varepsilon$-驻点，(iii) weak $\varepsilon$-驻点（一次幂） |
| Lu 2022 | Assumption 6 式 (14) | 全部迭代点（投影保 $\mathcal{X}$ ） | 与对偶扰动阻尼联合收紧加权对偶平方和，控三项残差 | $\beta_0 r^{1/3}$ ，超参依赖 $\sigma$ | 单循环 FO 迭代：原文 $\mathcal{O}(\epsilon^{-3})$ ；笔记追踪上界互补项瓶颈 $\mathcal{O}(\sigma^{-6}\epsilon^{-3})$ | $1/\beta_r$ 加权返回点；Thm. 1 式 (18a)–(18b) 控驻点与可行平方、互补一次幂；Def. 2 式 (20a)–(20c) 全部一次幂 |
| Liu 2026 | 下界无 CQ（最小正特征值）；IPG 上界含 $\mathbf{A}$ 满行秩 + 相对内点 + 提升目标下有界，加 $[\bar{\mathbf{A}};\mathbf{A}]$ 满行秩或 Hoffman | 全空间 $\mathbb{R}^d$ | 下界注入 $\kappa$ ；IPG 上界 $l_g$ 与 $\mathbf{A}$ 满行秩界乘子，$[\bar{\mathbf{A}};\mathbf{A}]$ 或 Hoffman 控内层对偶强凸/增长 | 无增长罚，预设常数 $\tau = 2L_f$ | 线性张成一阶 oracle 类（禁仿射投影）下界 $\Omega(\kappa \epsilon^{-2})$ ；IPG 上界 $O(\kappa \epsilon^{-2}\log(\epsilon^{-1}))$ （Hoffman 分支见正文） | 返回点 `(SP)` $\epsilon$-驻点 / 邻近见证点 `(P)` near $\epsilon$-驻点（一次幂） |
| Zuo 2026a | 局部非奇异 LNSC（Assumption 2） | $B$-可行集（归纳证明保持） | 反证推近可行性；封顶常数 $\bar{\beta} = O(\sigma^{-2})$ 控曲率 | 有界常数上界 $\bar{\beta} = O(\sigma^{-2})$ | FO：原文 $O(\epsilon^{-2})$ ，笔记追踪上界 $O(\sigma^{-6}\epsilon^{-2})$ ；APG / Vaidya 算术代价见正文 | 返回点，$\epsilon$-KKT（一次幂） |
| Zuo 2026b | 比较 ext-rCRCQ、RCQ、MFCQ、GNSC、LNSC | 可行点 / 紧子水平集 / 全集 $\mathcal{X}$ | 残差子水平集 $\mathcal{X}_0$ 紧致下证 ext-rCRCQ (Prop. 3.6) 与 RCQ (Prop. 3.2) 蕴含原系统 LNSC，MFCQ (Prop. 3.4) 蕴含 `(1.3)` LNSC；$\lVert J_h(x) \rVert \le L$ 下证 GNSC (Prop. 3.1) 蕴含 `(1.1)` LNSC | 理论研究（无算法） | 理论蕴含与反例分离（无复杂度） | 约束系统正则性 |
| Liu 2026b | 一致 Slater 型 CQ（Assumption 2） | 违约带（证明近端见证点进入） | 导出次微分组合下界 $\theta$ ，控违约概率与乘子界 | 预设常数 $\beta = \Theta(\theta^{-1})$ ，平滑 $\nu = \Theta(\epsilon)$ | 随机 oracle（需带宽条件）：原文 OGC/CGC $O(\epsilon^{-4})$ 、CFC $O(\epsilon^{-6})$ ；笔记追踪上界分别含 $\theta^{-6}$ 、$\theta^{-9}$ ；无 CQ 仅罚驻点 | 返回点为期望 $(\epsilon, \epsilon)$-KKT 点；其近端见证点为期望 $\epsilon$-KKT 点，两点期望距离至多 $\epsilon$ （一次幂） |
| Li 2024 | 全局正则条件 Assumption 3 式 (7) | 全紧域 $\mathcal{X}$ （近端保域） | 推均方可行性界与控制子问题间隙 $B_F$ ；乘子增长受阻尼步长控制 | 几何增长，证明充分终止上界随 $\varepsilon^{-1}$ 增长 | SFO：原文 $O(\varepsilon^{-5})$ ；v1 式 (8) 首项主导下笔记追踪上界 $O(v^{-4}\varepsilon^{-5})$ （另有已发表勘误，全文未核对） | 返回点，期望 $\varepsilon$-KKT（均方残差 $\le \varepsilon^2$ ） |
| Huang 2026 | Slater + 局部误差界 EBC（指数 $d \in [1, 2]$ ） | Slater 全局；EBC 于 KKT 邻域（两种情形分别估计） | Slater 给全局乘子界；EBC 控近端偏差并定 $\epsilon^{-2d}$ 阶 | 无二次罚；预设常数 $p \gt L$ | 投影梯度 FO：原文 $O(\epsilon^{-2d}\ln(\epsilon^{-1}))$ ；无 EBC 仍保留 Slater 达 $O(\epsilon^{-4}\ln(\epsilon^{-1}))$ | 返回点，$\epsilon$-KKT（一次幂） |
| Dahal 2026 | Slater 条件（不要求 $\mathbf{A}$ 行满秩） | 全局可行内点与紧域 $\mathcal{X}$ | 与阻尼步长协同界定乘子 $B_p$ ，推可行性与互补界 | $\beta_0 \sqrt{k+1}$ ，证明充分终止上界 $O(\varepsilon^{-1})$ | 近端梯度步：原文光滑 $\tilde{\mathcal{O}}(\varepsilon^{-2.5})$ 、复合 $\tilde{\mathcal{O}}(\varepsilon^{-3})$ ；笔记追踪上界分别含 $B_p^5$（调参 $B_p^3$ ）与 $B_p^8$ | 光滑返回点 $\varepsilon$-KKT；复合邻近见证点 near $\varepsilon$-KKT（一次幂） |
| Shi 2026 | (i) 无 CQ；(ii) 扩展 MFCQ（Assumption 5）；(iii) 奇异值下界 | (ii) 全部迭代点（假设）；(iii) 驻点集 | 复杂度中作误差界将违约驻点转为可行性与互补松弛 | 预设固定 $\beta_0 T^\iota = \Theta(\epsilon^{-1})$ ，不依赖 CQ | SFO：无 CQ 与有 CQ 均 $O(\epsilon^{-4})$ / $O(\epsilon^{-3})$ ；有 CQ 笔记追踪互补瓶颈上界含 $(Z/\delta)^8$ / $(Z/\delta)^6$ | 随机抽取返回点；驻点与可行性为平方期望、互补为一次幂 |
| El Bourkhissi 2025a | (i) 紧集一致 LICQ；(ii) 严格鞍点 + 假设乘子有界 | (i) 紧水平集（归纳保持）；(ii) 假设紧集 | (i) 一阶恒等式推乘子界、控对偶差与 Lyapunov 下降 | (i) 预设常数 $\rho = \Omega(\sigma^{-8})$ ；仿射 $\Omega(\sigma^{-2})$ | 外层 / Jacobian 评估：原文 Thm. 3 显式 $\mathcal{O}(\sqrt{\rho}\,\epsilon^{-2})$ ；仿射 Cor. 1 为 $\mathcal{O}(\sigma^{-2}\epsilon^{-2})$ （更高 $\sigma$ 幂次不进主表，见正文） | 返回点，$\epsilon$-1o / $\epsilon$-2o 解（一次幂） |
| El Bourkhissi 2025b | 水平次微分正则 Assumption 2-(iii) | 包含迭代的紧集 $\mathcal{S}$ （假设） | 仅在 Lemma 3 导出与 $\rho$ 无关乘子界并控可行性 | 固定 $\tau$ 时 $\Theta(\tau \sigma^{-1}\epsilon^{-1})$ ；取 $\tau = \Theta(\epsilon^\eta)$ 时 $\Theta(\sigma^{-1}\epsilon^{\eta - 1})$ （仅 $\eta = 1$ 与 $\epsilon$ 无关） | 外层 FO（不含子问题内层代价）：原文 $\mathcal{O}(\epsilon^{-3})$ ，笔记追踪上界 $\mathcal{O}(\tau^{-2}\sigma^{-1}\epsilon^{-3})$ ；取 $\tau = \Theta(\epsilon^\eta)$ 原文 $\mathcal{O}(\epsilon^{-(3+2\eta)})$ | 返回点，$\epsilon$-1o 解（一次幂）；无 CQ 仅可行性驻点 |
| Zhu 2026 | 局部乘子正则 Assumption 2.2；$r_{\mathbf{y}} = 0$ 加 Assumption 4.1 | 近可行域（计数证明进入）；KKT 集 | 好迭代界定乘子使截断边界未触及，恢复原锥 KKT | 预设固定常数，按 $\Delta_0$ 与 $\delta^{-2}$ 选取 | 外层近端线性步：$r_{\mathbf{y}} \gt 0$ 为 $\mathcal{O}((\delta^{-4} + \bar{\sigma}^{-2})\epsilon^{-3})$ ；$r_{\mathbf{y}} = 0$ 为 $\mathcal{O}(\epsilon^{-2})$ | 返回点，原锥 $\epsilon$-KKT（一次幂） |
| Liu 2026 (NR-LALM) | 开集 $\mathcal{U}$ 上一致 LICQ（下界 $\sigma$ ） | 开集 $\mathcal{U}$ （确定归纳保持；随机重启） | 压制步长、推乘子界与增量误差界、支持固定罚 Lyapunov 下降 | 预设常数 $\rho = \Omega(\sigma^{-6})$ | 固定 $\delta$ 原文期望界：确定性 FO 与线性求解 $O(\varepsilon^{-2})$ ；随机目标梯度 $O(\varepsilon^{-3})$ 、确定性约束与线性求解 $O(\varepsilon^{-2})$ （重启因子与笔记追踪见正文，不进主表） | 返回点，确定一次幂 / 随机均方 $\varepsilon$-KKT pair |
| Deng 2026 | 综述 LICQ、MFCQ、RCQ、Slater、CPLD、正则条件、SOSC | 可行点 / 迭代序列 / KKT 邻域 | 归纳乘子存在、强对偶、AM-驻点、局部无 CQ 收敛与复杂度 | 综述固定罚与无界罚适用条件 | 综述汇总（无新算法复杂度；Table 2 口径差异见正文） | KKT / M-驻点 / AM-驻点 |
| Zhu 2026 (LSALM) | 正交管状邻域自动满足局部一致 CQ（Eq. 4.3） | 管状邻域（势下降计数证明进入） | 对偶阻尼绕开全局 LICQ；局部 UCQ 去截断投影并恢复可行性 | 预设常数 $\rho \gt 2\Delta_0 / \delta^2$ | 单循环显式 FO 与近端步：原文 $\mathcal{O}(\epsilon^{-3})$ ；笔记追踪局部上界 $\mathcal{O}(\bar{\sigma}^{-4}\epsilon^{-3})$ | 返回点，$\epsilon$-KKT（一次幂） |
| Xie 2021 | 紧水平集一致 LICQ（下界 $\sigma$ ） | 紧水平集（归纳证明保持） | 乘子一致界、对偶步长控制与 Lyapunov 下降 | 常数或 $\Theta(\sigma^{-4}\epsilon^{-\eta})$ | 外层非自适应 $O(\epsilon^{\eta - 2})$ （自适应追踪含 $\sigma^{-4}$ ）；非线性 Newton-CG 迭代追踪上界 $O(\sigma^{-12}\epsilon^{-2\eta - 7/2})$ 、HVP $\tilde{O}(\sigma^{-14}\epsilon^{-5\eta/2 - 15/4})$ （线性见正文） | 返回点，$\epsilon$-1o / $\epsilon$-2o 解（一次幂） |
| Alacaoglu 2024 | (I) 线性最小正特征值 $\delta$ ；(II)(III) 非线性 Assumption (A5) | (I) 值域全局；(II)(III) 迭代点（假设） | (I) 控对偶上升；(II)(III) 误差界控变罚势能扰动与可行性 | (I) 预设常数 $\Theta(L_f/\delta)$ ；(II) $k^{1/4}$ ；(III) $k^{1/5}$ | SFO 样本：原文 (I) $\tilde{O}(\varepsilon^{-3})$ 、(II) $\tilde{O}(\varepsilon^{-4})$ 、(III) $\tilde{O}(\varepsilon^{-5})$ （笔记追踪上界见正文，线性 Case I 幂次不代表非线性情形） | 随机抽取返回点，期望 $\varepsilon$-KKT（一次幂） |
| Kong 2023 | Slater 内点 (B4) + 最小正奇异值 + $h$ Lipschitz | 静态问题级（全 $\mathcal{H}$ ） | 无阻尼无投影导出一致乘子界 | 几何倍增，证明充分终止阈值上界 $O(\Gamma \varepsilon^{-1})$ | ACG 步：间歇更新笔记追踪上界 $\tilde{O}(\Gamma^{5/2}\varepsilon^{-5/2})$ ；每步更新 $\tilde{O}(\Gamma^3 \varepsilon^{-3})$ | 返回点，$(\hat{\rho}, \hat{\eta})$-近似驻点（一次幂） |
| Boob 2023 | (i) 凸鞍点；(ii) Strong MFCQ；(iii) Strong Feasibility | (ii) 全可行集；(iii) 单点 $\bar{x} \in X$ | 保证近端子问题 Slater 成立与一致乘子界 $B$ | 无罚参数；固定近端权重 | ConEx 步（按平方残差 $\varepsilon$ ）：全随机笔记追踪上界 $O(B^8 \varepsilon^{-3})$ ；光滑确定 $O(B^{7/2}\varepsilon^{-3/2})$ | 返回点距可行 $\varepsilon$-KKT 见证点平方距离（期望）$\le \delta$ ；见证点驻点残差平方 $\le \varepsilon$ 、互补一次幂 $\le \varepsilon$ |
| Ma 2020 | Uniform Slater（双常数） | $\epsilon^2$-下水平集（归纳证明保持） | 保证子问题严格可行与乘子界 $O(\sigma_\epsilon^{-1/2})$ | 无罚参数；常数 $\hat{\rho}$ | 次梯度步：确定非光滑 $O(\sigma_\epsilon^{-1/2})$ 乘 $\rho_\epsilon^{-7/2}\epsilon^{-4}$ ；全随机 $\tilde{O}(\sigma_\epsilon^{-3})$ 乘 $\rho_\epsilon^{-4}\epsilon^{-6}$ | 随机选出返回点；Def. 1 逐点距近端见证点 $\le \epsilon$ ；Thm. 1 给随机指标高概率期望平方距离 $\le \epsilon^2$ 保证 |
| Cartis 2011 | 无 CQ | 全空间光滑与 $f$ 下有界（假设） | 模型下降与 $\rho$ 达证明终止上界 $O(\epsilon^{-1})$ 触发违约临界终止 | steering 增长，无界且迭代有界时证明终止上界 $O(\epsilon^{-1})$ | FO 评估（SIOPT 发表版）：有界 $\rho$ 为 $O(\bar{\rho}^3 \epsilon^{-2})$ ；无界且迭代有界为 $O(\epsilon^{-5})$ | 返回点，unscaled $\epsilon$-KKT 或违约临界（一次幂） |
| Cartis 2014/2017 | 无 CQ | $c$ 全空间，$f$ 于可行邻域（归纳保持） | 单边 merit 保不变式与归一化系数，分离 scaled KKT 与退化点 | 无增长罚参数 | FO 评估（2017 勘误，在 Thm. 2.9 三重容差条件下）：$O(\epsilon_d^{-2})$ ，对 $L_g$ 与 $L_J$ 呈线性阶，无正则常数 | 返回点，scaled KKT 或违约临界（一次幂） |
| Facchinei 2021 | (i) 无 CQ；(ii) 处处 eMFCQ | (i) 闭凸集 $K$ 等；(ii) 极限点 / 全 $K$ | 无 CQ 时 ghost penalty 两种情形控阈值；eMFCQ 给乘子界 $M$ | 隐式分析罚（不入算法） | 外层强凸子问题求解次数：无 CQ $O(\delta^{-4})$ ；可行初值 $O(\delta^{-3})$ ；处处 eMFCQ $O((mM)^2 \delta^{-2})$ | 返回点，$\delta$-广义驻点（scaled KKT 或违约临界，一次幂） |
| Jia 2025 | (i) 无 CQ + 可行初值；(ii) $\sigma$-strong MFCQ | (i) 初值可行（归纳保持）；(ii) 子问题解 | 无 CQ 归一化权重控下降；有 CQ 推乘子界 $B = O(\sigma^{-1})$ | 无罚参数；常数 $\hat{\rho}$ | 次梯度调用：无 CQ $O(\epsilon^{-4})$ ；有 CQ 笔记追踪上界 $O(\sigma^{-3}\epsilon^{-4})$ | 返回点可行，距可行 $\epsilon$-FJ（有 CQ 为 $\epsilon$-KKT）见证点至多 $\epsilon$ ；见证点驻点残差至多 $\epsilon$ 、各互补误差至多 $\epsilon^2$ |
| Curtis 2024 / Berahas 2021 | 开凸集上 Jacobian 奇异值一致正下界（LICQ） | 开凸集 $\mathcal{X}$ （假设迭代停留） | KKT 系统唯一可解、法向步长界与 KKT 逆界 $\kappa_d$ | 自适应 $\ell_1$ merit 参数 $\tau_k$ | SQP 迭代：Curtis 随机 $\tilde{O}(\varepsilon^{-4})$ （确定 $O(\varepsilon^{-2})$ ）；Berahas 仅渐近收敛 | 返回点；Curtis Cor. 1 控条件期望下驻点平方与违约 $\ell_1$ 之和（开方目标容差见正文）；Berahas 仅给渐近结论 |
| Birgin 2016 | 无 CQ（解释 T3 用 MFCQ / Łojasiewicz） | 水平集 $L(\epsilon_P^2)$ （单调证明保持） | 目标跟踪函数保迭代可行邻域并输出无缩放乘子 | 无增长罚参数 | $p$ 阶导数评估（取 $\epsilon_P$ 与 $\epsilon_D$ 均为 $\epsilon$ ）：$O(\epsilon^{1 - (1 + \sigma_2)(p + 1)/p})$ ；一阶 $O(\epsilon^{-3})$ 至 $O(\epsilon^{-5})$ | 返回点，三分：F2 可趋于不可行违约驻点、T3 近可行带内小违约梯度、T4 unscaled 近似 KKT（一次幂） |
| Birgin 2020 | 无 CQ（Theorems 3.5–3.6 无 $\rho$ 有界假设） | 紧盒 $[\ell, u]$ （强制保持） | 紧盒与保护框定 $\rho_{\max}$ 为 $O(\delta_{\mathrm{low}}^{-1})$ 与不可行诊断 | 几何倍增，证明最坏上界 $O(\delta_{\mathrm{low}}^{-1})$ | 外层为 $N(\delta_{\mathrm{low}}, \varepsilon)$ 加对数项；总评估为 Thm. 3.6 原式（乘每轮统一内层代价界，见正文） | 返回点，近似 AKKT 或不可行驻点（一次幂） |
| Andreani 2008/2011 | 2008 CPLD 推 KKT；2011 AKKT 无需 CQ | 可行点 / 局部极小点 | 2011 Theorem 2.1 证局部极小点满足 AKKT($I$)，取 $I = \emptyset$ 得 AKKT | 2011 证明用内-外罚序列 | 理论最优性条件（无复杂度） | AKKT($I$) / AKKT |

---

## 每篇一节

### A 组

#### 1. Sahin et al. (2019) — Inexact ALM

*版本说明*：核定预印本为 `arXiv:1906.11357v2`（NeurIPS 2019 Vol. 32, pp. 13943–13955）。NeurIPS 2019 发表版 Corollary 4.2 原误印为 $\tilde{\mathcal{O}}(\epsilon^{-3})$ ，`arXiv:1906.11357v2`（以及 Lin–Ma–Xu 2022 Footnote 2 与 Li et al. 2021 Remark 1）已修正为 $\tilde{\mathcal{O}}(\epsilon^{-4})$ ；Deng et al. (2026) Table 2 仍按早期口径记为 APG $\mathcal{O}(\epsilon^{-3})$ 与 Trust Region $\mathcal{O}(\epsilon^{-5})$ 。

**1. 条件与作用位置**。该文采用面向增广 Lagrange 框架、含次微分距离项的几何正则条件（Theorem 4.1, Eq. (18), Sec. 4, pp. 4–5）：

$$
\nu \|A(x_k)\| \le \operatorname{dist}\left(-DA(x_k)^\top A(x_k), \frac{\partial g(x_k)}{\beta_{k-1}}\right), \quad \forall k \in K = [k_0 : k_1]
$$

仅当非光滑项为零（$g = 0$ ）且可行集 $\{x : A(x) = 0\}$ 非空时，该式退化为 Eq. (21)：$\lVert DA(x)^\top A(x) \rVert \ge \nu \lVert A(x) \rVert$ 。在此特例下，将 Polyak–Łojasiewicz（PŁ，即梯度范数平方下界控制函数值与最优值之差）条件 $\frac{1}{2}\lVert \nabla V(x) \rVert^2 \ge \mu (V(x) - V^*)$ 应用于 $V(x) = \frac{1}{2}\lVert A(x) \rVert^2$ （可行集非空故 $V^* = 0$ ），直接得到 $\lVert DA(x)^\top A(x) \rVert \ge \sqrt{\mu} \lVert A(x) \rVert$ ，即 $\mu = \nu^2$ （原文 Eq. (21) 后印有额外因子）。该条件仅假设在迭代区间 $K$ 的迭代点列上成立，正文将其解释为约束集邻域的局部条件，未证明迭代自动滞留于该邻域。原文（Sec. 4, p. 5）指出 $g = 0$ 时 Eq. (18) 弱于 Mangasarian–Fromovitz 约束规范（MFCQ，即等式约束梯度线性无关且存在严格进入有效不等式内部的方向）："When $g = 0$, it is also easy to see that (18) is weaker than the Mangasarian-Fromovitz (MF) condition in nonlinear optimization [10, Assumption 1]." 及 "We may think of (18) as a local condition, which should hold within a neighborhood of the constraint set $\{x : A(x) = 0\}$ rather than everywhere in $\mathbb{R}^d$."

**2. 证明作用与常数依赖**。乘子一致有界 

$$
\lVert y_k \rVert \le y_{\max}
$$

 来自 Algorithm 1 Step 3–4 的可和缩放对偶步长（Eq. (41)），与 Eq. (18) 无关。Eq. (18) 在 App. B（Eqs. (36)–(47)）中将内层近似驻点转化为约束违反度界（Eq. (43)），再回代对偶残差（Eq. (45)）与二阶 Weyl 不等式（Eq. (47)）导出外层收敛率 $Q / \beta_{k-1}$ （$Q = \Theta(\nu^{-1})$ ，Eq. (19)）。原文引句（Sec. 4, p. 5）："The key geometric condition in Theorem 4.1 is (18) which, broadly speaking, ensures that the primal updates of Algorithm 1 reduce the feasibility gap as the penalty weight $\beta_k$ grows." 罚参数几何增长 $\beta_k = b^k$ ，证明中充分终止上界为 $O(\nu^{-1}\epsilon_f^{-1})$ ，算法参数不依赖 $\nu$ 。原文显式界如下：一阶 APGM 复杂度（Corollary 4.2, Eq. (22)/(29)）保留 $Q^3$ 形式，记为 $\tilde{\mathcal{O}}(\nu^{-3}\epsilon^{-4})$ ；二阶信任域版（Corollary 4.3, Eq. (24)/(35)，附加一致界假设 Eq. (23)）保留 $(Q')^5$ 形式，记为 $\tilde{\mathcal{O}}(\nu^{-5}\epsilon^{-5})$ 。另据本笔记对 App. A.1 式 (30)–(31) 的代入观察：将式 (30) 的充分终止尺度

$$
\beta_K = \frac{Q}{\epsilon_f}
$$

直接代入式 (31) 前一行的四次幂项可得含 $Q^4$ 的代数上界 $\tilde{\mathcal{O}}(\nu^{-4}\epsilon_f^{-4})$ （原文式 (31) 末行印作 $Q^3$ ）。

**3. 与无 CQ 或复合提升的关系**。该文未给出无 Eq. (18) 时的定量复杂度；Sec. 4（p. 6）指出全域凸 Lipschitz 函数 $g$ 的有界次微分在 Eq. (18) 中引入 $O(1/\beta_k)$ 误差："On the other hand, when $g$ is a convex and Lipschitz contiunous function defined on the whole space, subdifferential set will be bounded [54, Theorem 23.4]."

---

#### 2. Li et al. (2021) — Rate-Improved iALM

*版本说明*：核定书目为 `arXiv:2007.01284v2` 及 AISTATS 2021（PMLR Vol. 130, pp. 2170–2178）；arXiv v2 另含 Appendix B 的一般凸约束扩展。

**1. 条件与作用位置**。主设定对非线性等式约束假设含次微分距离项的正则条件 Assumption 3（Eq. (15)），App. B 扩展至仿射等式加凸不等式假设 Assumption 4（Eq. (48)）：

$$
v \|\mathbf{c}(\mathbf{x}^k)\| \le \operatorname{dist}\left(-J_c(\mathbf{x}^k)^\top \mathbf{c}(\mathbf{x}^k), \frac{\partial h(\mathbf{x}^k)}{\beta_{k-1}}\right), \quad \forall k \ge 1
$$

条件直接假设在全部迭代点列上成立（紧致域 $\operatorname{dom}(h)$ 由近端步保持）。Sec. 3.1（p. 6）在两类具体实例上于全集验证了 Eq. (16)（从而推出 Eq. (15)）：Claim 1 针对多面体与仿射等式，要求两者有公共点；Claim 2 针对球约束与仿射等式，要求 $\mathbf{A}$ 行满秩且球内部存在等式可行点。与 Sahin 2019 不同，Remark 4（p. 6）明确说明该条件与 Slater 条件（即存在严格满足不等式约束的可行内点）及 MFCQ 的强弱关系未知："It is unclear whether Assumption 3 is stronger or weaker than other common regularity conditions such as the Slater's condition and the MFCQ condition."

**2. 证明作用与常数依赖**。对偶乘子界来自阻尼对偶步长（Theorem 2 的 Eqs. (13)–(14) 给出一致界 $y_{\max}$ ；Theorem 3 的 Eq. (17) 给出 $O(k^{q+1})$ 界）。Assumption 3 承担两项功能：在 Eq. (38) 由内层驻点推出可行性界 $O(v^{-1}\beta_{k-1}^{-1})$ ，并在 Eq. (41) 控制每轮增广 Lagrange 初始函数值上界（常数 $\tilde{c} = O(v^{-2})$ ），防止势能差随 $\beta_k$ 发散，从而降低总 APG 复杂度阶。原文引句（Remark 4, p. 6）："The intuition of using Assumption 3 is to ensure near feasibility of a near-stationary point to the AL function." 与 "Notice that we only require the existence of $v$ but do not need to know its value in our algorithm." 罚参数几何增长，证明中充分终止上界为 $O(v^{-1}\varepsilon^{-1})$ （App. B 为 $O(v^{-2}\varepsilon^{-1})$ ），外层参数不依赖 $v$ 。原文 Theorems 2、4 给出总 APG 迭代复杂度显式界：非线性等式 $\tilde{O}(\varepsilon^{-3})$ ，仿射等式与一般凸约束均为 $\tilde{O}(\varepsilon^{-5/2})$ ；笔记按证明指定参数式 (39)–(45) 与 (61)–(70) 追踪所得常数上界分别含 $v^{-3}$ 、$v^{-5/2}$ 与 $v^{-3}$ 。

**3. 与无 CQ 或复合提升的关系**。该文未给出无 CQ 定量复杂度，并在 Sec. 1.1（p. 2）与 Remark 4（p. 6）指出："It is impossible to find a (near) feasible solution of a general nonlinear system in polynomial time. [...] Without any regularity conditions on the nonconvex constraints, one cannot even achieve feasibility."

---

#### 3. Lin, Ma, Xu (2022) — iPPP

*版本说明*：核定书目为预印本 `arXiv:1908.11518v4`（Assumption 4 为 Eq. (55), p. 15）与发表版 *Comput. Optim. Appl.* 82(1):175–224, 2022（`DOI:10.1007/s10589-022-00358-y`，Assumption 4 为 Eq. (6.3), p. 195）。

**1. 条件与作用位置**。该文分三套设定：(i) 凸约束采用 Slater 条件（Assumption 2B）与仿射矩阵行满秩；(ii) 非凸约束采用**全局一致非奇异条件**（Assumption 4, v4 Eq. (55) / 期刊版 Eq. (6.3)）：

$$
\nu \sqrt{\|[\mathbf{f}(\mathbf{x})]_+\|^2 + \|\mathbf{c}(\mathbf{x})\|^2} \le \operatorname{dist}\left(J_{\mathbf{c}}(\mathbf{x})^\top \mathbf{c}(\mathbf{x}) + J_{\mathbf{f}}(\mathbf{x})^\top [\mathbf{f}(\mathbf{x})]_+, -\mathcal{N}_{\mathcal{X}}(\mathbf{x})\right), \quad \forall \mathbf{x} \in \mathcal{X}
$$

该条件作用在紧致域 $\mathcal{X} = \operatorname{dom}(g)$ 的全体点上（近端步保持迭代在 $\mathcal{X}$ 内），等价于带集合指示函数 $\iota_{\mathcal{X}}$ 的约束违反度函数满足指数为 $1/2$ 的全局 Kurdyka–Łojasiewicz（KL）不等式（期刊版 Sec. 6.2, p. 195："Note that the global Kurdyka-Łojasiewicz inequality satisfied by $h$ above is exactly (6.3)."）。期刊版 Appendix 3（p. 218）以反例证明其与 MFCQ 互不蕴含："Hence, we conclude that the MFCQ assumption of [8] and Assumption 4 do not imply each other." 正文引句（v4 Sec. 6.2, p. 15）："We make Assumption 4 as a global condition because we aim at establishing a global (rather than local) complexity result." (iii) 初始可行设定（Assumption 5）完全不设 CQ，仅要求初始点可行。

**2. 证明作用与常数依赖**。(i) Slater 条件在 Lemma 3 中保证精确近端子问题 KKT 乘子存在且一致有界于 $M_{\mathrm{dual}}$ ；Lemma 4 控制等式与不等式**平方残差之和**，右端含 $4\widehat{\varepsilon}_k D$ 除以 $\beta_k$ 与乘子平方除以 $\beta_k^2$ 项，在匹配的内层精度 $\widehat{\varepsilon}_k$ 下平方和为 $O(\beta_k^{-2})$ 、残差范数为 $O(\beta_k^{-1})$ ；原文总近端梯度步为 $\tilde{O}(\varepsilon^{-5/2})$ ，笔记追踪上界含 $M_{\mathrm{dual}}^5$ 。(ii) 纯罚方法无显式对偶递推，Assumption 4 在 Eq. (61) 由内层驻点残差推出可行性界，并吸收递增 $\beta_k$ （按 $\beta(k+1)^{1/3}$ 增长，证明终止上界为 $O(\varepsilon^{-1})$ ）引起的势能增量和（Eq. (67)），算法参数不依赖 $\nu$ ；原文总复杂度为 $\tilde{O}(\varepsilon^{-3})$ ，笔记按证明指定参数追查 Eq. (59) 与 Corollary 2 得截断和上界 $\mathcal{C}_2 = O(\nu^{-8/3})$ 与总复杂度上界 $\tilde{O}(\nu^{-7}\varepsilon^{-3})$ 。(iii) 无 CQ 初始可行设定采用预设固定大罚参数 $\beta = \Theta(\varepsilon^{-2})$ ，仅靠目标函数值差推出可行性界 $O(\beta^{-1/2})$ ，总复杂度为 $\tilde{O}(\varepsilon^{-4})$ （无正则常数），但无法界定互补松弛。

**3. 与无 CQ 或复合提升的关系**。Theorem 4 与 Corollary 3 给出了无 CQ 基准：凭借初始可行点以 $\tilde{O}(\varepsilon^{-4})$ 近端梯度步求得 weak $\varepsilon$-stationary point（不含近似互补松弛 Eq. (3c)）。Remark 5（v4 p. 19）引句："Notice that in Corollary 3, we only guarantee a weak $\varepsilon$-stationary point because no constraint qualification (CQ) is assumed. Without a CQ, even a global optimal solution is not guaranteed to be a KKT point."

---

#### 4. Lu (2022) — GDPA

**1. 条件与作用位置**。针对闭凸集 $\mathcal{X}$ 上光滑非凸不等式约束 $g(\mathbf{x}) \le 0$ ，采用 Assumption 6（Eq. (14)）：

$$
\sigma \|g_+(\mathbf{x})\| \le \operatorname{dist}\left(J^\top(\mathbf{x}) g_+(\mathbf{x}), -\mathcal{N}_{\mathcal{X}}(\mathbf{x})\right)
$$

证明（Lemma 3, Eq. (131)）直接将该条件作用于全部迭代点 $\mathbf{x}_{r+1} \in \mathcal{X}$ （投影保持于 $\mathcal{X}$ 内），对初始点无可行性要求。原文（Sec. 3.1, p. 5）引句："Due to the nonconvexity of the constraints, we need the following regularity condition to ensuring the feasibility of solutions with the functional nonconvex constraints."

**2. 证明作用与常数依赖**。乘子界由对偶扰动阻尼 $\tau$ （满足 

$$
\tau = \beta_r \gamma_r
$$

 属于 $(0, 1)$ ，其中 $\beta_r$ 为罚参数、$\gamma_r$ 为扰动参数）与正则条件联合建立：仅用扰动阻尼与 $\lVert g_+ \rVert^2 \le G$ 仅得下述加权平方和为 $\mathcal{O}(T)$ 而无法推出收敛（Lemma 8）；Assumption 6 在 Lemma 3 中给出活跃对偶分量界，配合下界（Eq. (212)）

$$
\tau \gt 1 - \frac{\sigma}{\sqrt{66 U_J^2 + \sigma^2}}
$$

将加权对偶平方和收紧至 $\mathcal{O}(T^{1/3})$ （Lemma 4, Eq. (28)）。原文引句（Sec. 3.3, p. 6, `arXiv:2207.05650v2`）："The main idea of having a sharper upper bound of dual variable $\lambda$ or sum of the last term on RHS of (23) is using the regularity condition (14)" 罚参数按 $\beta_0 r^{1/3}$ 递增，在 $T = \mathcal{O}(\epsilon^{-3})$ 时达 $\mathcal{O}(\epsilon^{-1})$ ，超参 $\tau, \beta_0$ 与原始步长常数显式依赖 $\sigma$ （Eqs. (212), (260)–(261)）。输出为按 $1/\beta_r$ 加权的迭代点（Eq. (19)）：Theorem 1 式 (18a)–(18b) 同时控制驻点平方残差与可行性平方残差（均为 $\mathcal{O}(T^{-2/3})$ ）以及一次幂互补松弛（$\mathcal{O}(T^{-1/3})$ ）；Corollary 1 对应 Definition 2 式 (20a)–(20c) 全部一次幂的 $\epsilon$-approximate KKT 定义，给出主界 $\mathcal{O}(\epsilon^{-3})$ 次单循环 FO 迭代。笔记追查 Appendix D 常数得驻点项上界 $\mathcal{O}(\sigma^{-3/2}\epsilon^{-3})$ 、可行性项上界 $\mathcal{O}(\sigma^{-3}\epsilon^{-3})$ ，互补松弛项（Eq. (272)）为瓶颈上界 $\mathcal{O}(\sigma^{-6}\epsilon^{-3})$ 。

**3. 与无 CQ 或复合提升的关系**。未给出无 CQ 复杂度；Sec. 3.3（p. 7）明言去除 Assumption 6 将导致无法证明 GDPA 收敛到 KKT 点（引自 Sec. 3.3, p. 7，其中对应平方加权和见下式）："resulting in failure to show the convergence GDPA to KKT points."

$$
\sum_{r=1}^T \alpha_r^2 \|\boldsymbol{\lambda}_r\|^2 \sim \mathcal{O}(T)
$$

---

### B 组（Xu 组 2023–2026）

#### 5. Liu, Lin, Xu (2026) — Lower Complexity Bounds & IPG

*版本说明*：正式发表版（*Math. Oper. Res.* 51(2):1659–1682, 2026, `DOI:10.1287/moor.2023.0377`）对应下界终稿 **`arXiv:2502.17770v2`**（含 §1.3 指向扩展稿的说明与 Claim 2）；§4 近最优上界算法 `IPG` 的定理与公式（Assumptions 4–6, Eqs. (4.44)–(4.46)）出自扩展预印本 **`arXiv:2307.07605v1`**。

**1. 条件与作用位置**。研究仿射等式约束复合问题 `(P)` $\min f_0(\mathbf{x}) + \bar{g}(\bar{\mathbf{A}}\mathbf{x} + \bar{\mathbf{b}})$ s.t. $\mathbf{A}\mathbf{x} + \mathbf{b} = \mathbf{0}$ 及其分裂形式 `(SP)` 。下界分析（`2502.17770v2` / `2307.07605v1` Assumption 1）针对论文规定的线性张成一阶 oracle 与两类算法类（`Assumption 2` / `Algorithm Class 1` 与 `Assumption 3` / `Algorithm Class 2`，允许调用一阶梯度、矩阵向量乘及近端算子，禁止向仿射可行集精确投影），在全空间不假设 $\mathbf{A}$ 或 $[\bar{\mathbf{A}}; \mathbf{A}]$ 行满秩，用最小正特征值定义联合条件数 $\kappa([\bar{\mathbf{A}}; \mathbf{A}])$ （硬实例本身满行秩）。上界算法 `IPG`（`2307.07605v1` Sec. 4, p. 21）要求精确可行初值与三层条件：

1. **几何与有界性条件（Assumption 4）**：提升目标下有界 $\inf_{\mathbf{x}, \mathbf{y}} F(\mathbf{x}, \mathbf{y}) \gt -\infty$ ，$f_0$ 全局 $l_f$-Lipschitz，$\bar{g}$ 全局 $l_g$-Lipschitz，$\mathbf{A}$ 行满秩，且存在 `(SP)` 可行点使 $\bar{\mathbf{y}} \in \operatorname{relint}(\operatorname{dom}(\bar{g}))$ 。原文引句（`2307.07605v1` Sec. 4, p. 21）："$f_0$ is $l_f$-Lipschitz continuous; $\bar{g}$ is $l_g$-Lipschitz continuous; $\mathbf{A}$ has a full-row rank. There exists a feasible point $(\bar{\mathbf{x}}, \bar{\mathbf{y}})$ of (SP) such that $\bar{\mathbf{y}}$ is in the relative interior of $\mathbf{dom}(\bar{g})$."
2. **内层对偶求解条件（二选一）**：Assumption 5 要求 $[\bar{\mathbf{A}}; \mathbf{A}]$ 行满秩（用于为内层对偶子问题提供强凸模数）；或 Assumption 6 要求 $\bar{g}$ 为多面体支集函数（提供对偶二次增长 Hoffman 常数）。
3. **Hoffman 分支附加条件**：`Corollary 4.1(b)` 式 (4.45) 要求齐次约束 $\bar{\mathbf{b}} = \mathbf{0}$ 且 $\mathbf{b} = \mathbf{0}$ ；非齐次情形 `Corollary 4.1(c)` / `4.2(c)` 额外假设外层序列 $\{\mathbf{x}^{(k)}\}$ 有界。

**2. 证明作用与常数依赖**。下界构造（`2502.17770v2` §2.4 & Claim 2；`2307.07605v1` §§2–3）将全局链式矩阵 $\mathbf{H}$ 划分为 $\ell_1$ 正则项 $\bar{\mathbf{A}}$ 与硬约束 $\mathbf{A}$ ，在罚阈值 $\beta \gt (50\pi + 1 + \|\mathbf{A}\|)\sqrt{m}\epsilon$ （`2307.07605v1` Eq. (2.7)）下强制 $\bar{\mathbf{A}}\mathbf{x}^* = \mathbf{0}$ ，把 $m = \Theta(\kappa([\bar{\mathbf{A}}; \mathbf{A}]))$ 注入下界，且 `2502.17770v2` Claim 2 证得比值下界

$$
\frac{\kappa([\bar{\mathbf{A}}; \mathbf{A}])}{\kappa(\mathbf{A})} \ge \frac{3m_2}{4}
$$

可任意大。上界 `IPG`（`2307.07605v1` §4）无增长罚参数（预设常数 $\tau = 2L_f$ ）：$\bar{g}$ 的 $l_g$-Lipschitz 性直接界定第一对偶分量（`Lemma 4.2`），$\mathbf{A}$ 行满秩使 $\mathbf{A}\mathbf{A}^\top$ 非奇异并由式 (4.15) 界定第二分量 $\mathbf{z}_2$ ；Assumption 5 给出对偶强凸模数使每次重启步数为 $\Theta(\kappa([\bar{\mathbf{A}}; \mathbf{A}]))$ 。在所述线性张成一阶 oracle 模型与算法类下，下界为 $\Omega(\kappa([\bar{\mathbf{A}}; \mathbf{A}]) L_f \Delta \epsilon^{-2})$ ；`IPG` 上界在 Assumption 5 下为 $O(\kappa([\bar{\mathbf{A}}; \mathbf{A}]) L_f \Delta \epsilon^{-2} \log(\Delta / \epsilon))$ （对 $l_f$, $l_g$ 仅对数依赖），在 Assumption 6 齐次分支式 (4.45) 下将条件数替换为 $\sqrt{\lambda_{\max}([\bar{\mathbf{A}}; \mathbf{A}][\bar{\mathbf{A}}; \mathbf{A}]^\top)} \cdot \theta(\bar{\mathbf{A}}, \mathbf{A}, \mathbf{C})$ （含矩阵范数与 Hoffman 常数一次幂，非齐次有界序列分支另含与界相关的常数）。

**3. 与无 CQ 或复合提升的关系**。`2307.07605v1` Theorem 4.2（p. 29）利用 $\bar{g}$ 全域有限凸 Lipschitz 性直接应用 Clarke 链式法则，无需对 $\bar{\mathbf{A}}$ 附加 CQ。对于分裂系统 `(SP)` 的联合约束 Jacobian：

$$
J_{\mathrm{SP}} = \begin{bmatrix} \bar{\mathbf{A}} & -\mathbf{I} \\ \mathbf{A} & \mathbf{0} \end{bmatrix}
$$

由第二列块 $-\mathbf{I}$ 与 $\mathbf{0}$ 可知，联合提升 Jacobian 行满秩（全局 LICQ）**仅需且等价于 $\mathbf{A}$ 行满秩**；原文 `IPG` 上界分析额外假设 $[\bar{\mathbf{A}}; \mathbf{A}]$ 行满秩（Assumption 5）旨在为消去原始变量后的负对偶子问题提供强凸模数以控制内层加速对偶求解复杂度，而纯复合问题不含外部硬约束 $\mathbf{A}\mathbf{x} + \mathbf{b} = \mathbf{0}$ 。

---

#### 6. Zuo, Lin, Liu, Xu (2026a) — SEPi-Prox

**1. 条件与作用位置**。采用**局部非奇异条件（Local NSC, Assumption 2, Eq. (2.1), `arXiv:2611.19887v1` Sec. 2, p. 5）**：存在 $\sigma, B \gt 0$ ，对任意 $x \in \mathcal{X}$ 且 $\|g(x)\| \le B$ 成立

$$
\sigma \|g(x)\| \le \operatorname{dist}\left(J_g(x)^\top g(x), -\mathcal{N}_{\mathcal{X}}(x)\right)
$$

条件仅作用于 $B$-可行集 $U$ ；要求近可行初值 $\|g(x^0)\| \le B/2$ 与足够大初值 $\beta_0$ ，**Lemma 3.1 通过数学归纳法严格证明全部迭代留在 $U$ 内**（Sec. 3, p. 7："The first one shows that all iterates remain in the $B$-feasible set so that (2.1) applies throughout."）。

**2. 证明作用与常数依赖**。在平滑欧氏精确罚框架下，Local NSC 承担双重功能：(i) Proposition 2.2（在 Lemma 3.1 保证 $x^{k+1} \in U$ 的前提下）证明当 

$$
\beta_k \ge 2(\|\nabla f(x^k)\| + l_r + 1)/\sigma
$$

 且线性化模型的步长位移与子问题驻点误差充分小时，子问题近似驻点满足近可行界 $\|g(x^{k+1})\| \lt \nu_k \le \epsilon / 2$ ；(ii) Lemma 3.2 证明非减罚参数被与 $\epsilon$ 无关的常数上界 $\bar{\beta} = O(\sigma^{-2})$ 封顶（Eq. (3.7)），从而有效乘子 $\|\lambda^k\| \le \bar{\beta}$ 与回溯近端曲率 $\bar{\rho} = O(\sigma^{-2})$ 一致有界。罚参数更新显式依赖 $\sigma$ 与 $B$ 。Theorem 3.5（Eq. (3.8)）给出外层与 FO 复杂度上界 $O(\epsilon^{-2})$ （匹配光滑无约束一阶 oracle 下界），笔记追查 Eqs. (3.7)–(3.8) 得关于 $\sigma^{-1}$ 的上界为 $O(\sigma^{-6}\epsilon^{-2})$ ；内层配 APG 总算术代价上界为

$$
\tilde{O}\left(\mathcal{C}_{\mathrm{FO}}\epsilon^{-2} + (dn + \mathcal{C}_r)\epsilon^{-5/2}\right)
$$

配对偶割平面 Vaidya 法为 

$$
\tilde{O}((\mathcal{C}_{\mathrm{FO}} + dn^2 + n\mathcal{C}_r + n^{3.373})\epsilon^{-2})
$$

 。

**3. 与无 CQ 或复合提升的关系**。未给出无 CQ 复杂度。对于平滑范数精确罚（逼近 $f(x) + r(x) + \beta \|g(x)\|$ ），该文分设两条充分结果（均无需二阶充分条件，结论均为近可行 $\|g(x)\| \lt \nu$ ，允许非零残差）：Proposition 2.1 针对平滑罚模型 `(SP)`，在 $\|g(x)\| \le B$ 、$\epsilon \in (0, 1)$ 与 $\beta \ge (\|\nabla f(x)\| + l_r + 1)/\sigma$ 下证明其 $\epsilon$-近似驻点满足 $\|g(x)\| \lt \nu$ ；Proposition 2.2 针对近端线性化子问题，在 $\|g(x)\| \le B$ 、$\beta \ge 2(\|\nabla f(x^k)\| + l_r + 1)/\sigma$ 且线性化模型位移与子问题驻点误差充分小时证明近似驻点满足 $\|g(x)\| \lt \nu$ 。

---

#### 7. Zuo, Lin, Liu, Xu (2026b) — 五类 CQ 与正则性条件综述

**1. 条件与作用位置**。系统刻画非线性约束系统 `(C0)`（等式加不等式）、`(C1)`（纯等式）与 `(C2)`（纯不等式）及其松弛变量等价系统 `(1.1)`、`(1.3)` 的五类条件（`arXiv:2611.00526v1` Sec. 2, Eqs. (2.1)–(2.5)）：(i) 扩展松弛常秩约束规范（extended rCRCQ，作用于 `(C1)` 可行点局部邻域）；(ii) 一致 Robinson 约束规范（uniform RCQ，即 

$$
J_g(\bar{x})\mathcal{T}_{\mathcal{X}}(\bar{x}) = \mathbb{R}^n
$$

 ，无集合约束时化为 LICQ，作用于 `(C1)` 全体可行点）；(iii) 一致 MFCQ（作用于 `(C2)` 全体可行点，Proposition 3.3 证其等价于松弛系统 `(1.3)` 的 RCQ）；(iv) 全局非奇异条件（GNSC，全集 $\mathcal{X}$ ）；(v) 局部非奇异条件（LNSC，残差子水平集 $\|g(x)\| \le B$ ）。

**2. 证明作用与常数依赖**。该文为理论蕴含与反例分离研究（无算法复杂度），各命题前提与结论如下：

- **Propositions 3.2 与 3.6**：对纯等式系统 `(C1)`，在存在 $B_0 \gt 0$ 使残差子水平集 $\mathcal{X}_0 := \{x \in \mathcal{X} : \|g(x)\| \le B_0\}$ 紧致的前提下，一致 RCQ（Proposition 3.2）与 extended rCRCQ（Proposition 3.6）分别严格蕴含 `(C1)` 的 LNSC。
- **Proposition 3.4**：对纯不等式系统 `(C2)`，在存在 $B_0 \gt 0$ 使残差子水平集 $\mathcal{X}_0 := \{x \in \mathcal{X} : \|[h(x)]_+\| \le B_0\}$ 紧致的前提下，一致 MFCQ 严格蕴含**松弛重构系统 `(1.3)`** 的 LNSC（"If uniform MFCQ holds for the constraint system (C2), then the slack-variable reformulation (1.3) satisfies LNSC."）。
- **Proposition 3.1**：对混合系统 `(C0)`，在存在 $L \gt 0$ 使全集满足雅可比有界 $\|J_h(x)\| \le L$ 的前提下，GNSC 严格蕴含**松弛重构系统 `(1.1)`** 的 LNSC。

Examples 1–3 与 Burer–Monteiro 非负矩阵分解聚类实例（Proposition 4.1 & Remarks 1–2）严格分离各条件。引句（Sec. 4, p. 14）："The following two remarks explain that, under the condition in (4.2), the constraint system in (4.3) violates both GNSC and extended rCRCQ, even though it satisfies uniform RCQ and LNSC by Proposition 4.1."

**3. 与无 CQ 或复合提升的关系**。在紧残差子水平集与雅可比有界前提下，明确了五类条件在对应系统（原系统或松弛重构系统）上汇入 LNSC 的严格层次。

---

#### 8. Liu, Xu (2026b) — 3S-Econ

**1. 条件与作用位置**。针对有界闭凸集 $\mathcal{X}$ 上期望弱凸非光滑不等式约束（`arXiv:2501.19214v3`, *SIAM J. Optim.* 36(2):1125–1153），采用**一致 Slater 型 CQ（Assumption 2, Eq. (2.1), Sec. 2.1, p. 8）**：存在 $B_g \gt 0$ 、$B \gt 0$ 与 $\overline{\rho} \gt \rho_g \ge 0$ ，对任意满足 $0 \lt g_+(\mathbf{x})$ 且 

$$
g_+(\mathbf{x}) \le B_g
$$

 的 $\mathbf{x} \in \mathcal{X}$ ，存在 $\mathbf{y} \in \operatorname{relint}(\mathcal{X})$ 使

$$
\max_{i \in [m]} g_i(\mathbf{y}) + \frac{\overline{\rho}}{2}\|\mathbf{y} - \mathbf{x}\|^2 \le -B
$$

随机复杂度定理（Theorem 2.5, Proposition 3.7）另需带宽条件 

$$
B_g \gt m\rho_g D^2
$$

 。初始点任意，Algorithm 3.1 在整个 $\mathcal{X}$ 上优化平滑罚函数；Theorem 2.5 通过充分大常数罚权重与 Moreau 近端点值上界严格证明近端见证点 $\widehat{\mathbf{x}}^*$ 必满足 $g_+(\widehat{\mathbf{x}}^*)$ 不超过 $B_g$ 。输出证书严格区分两点（Definition 1.3 & Theorem 2.5）：**返回点 $\mathbf{x}^*$ 是期望 $(\epsilon, \epsilon)$-KKT 点，其近端见证点 $\widehat{\mathbf{x}}^*$ 是期望 $\epsilon$-KKT 点，两点期望距离 $\mathbb{E}[\lVert \mathbf{x}^* - \widehat{\mathbf{x}}^* \rVert]$ 至多为 $\epsilon$ **（各项残差均为一次幂）。

**2. 证明作用与常数依赖**。Lemma 2.2 由一致 Slater 型 CQ 推出违约点处约束次微分凸组合加法锥的最小范数不低于 $\theta := \sqrt{2B(\overline{\rho} - \rho_g)}$ ；Theorem 2.5 据此控制违约事件概率，导出见证点的期望 $\epsilon$-KKT 证书，对应乘子由 Huber 平滑 $[0, 1]$ 截断与预设常数罚参数 $\beta = \Theta(\theta^{-1})$ 一致界定在 $[0, \beta]^m$ 。罚参数 $\beta$ 、平滑参数 $\nu = \Theta(\epsilon)$ 与步长 $\alpha = \Theta(\epsilon^2)$ 均显式依赖 $\theta$ 。在 Assumptions 1–3 与带宽条件下，Proposition 3.7 给出一般随机分布下 OGC/CGC 复杂度上界 $O(\epsilon^{-4})$ 与 CFC 复杂度上界 $O(\epsilon^{-6})$ （有限和 CFC 为 $O(N + \sqrt{N}\epsilon^{-4})$ ）；笔记追查 Eqs. (2.10), (3.12)–(3.13) 得关于 $\theta$ 的上界为 OGC/CGC $O(\theta^{-6}\epsilon^{-4})$ 与 CFC $O(\theta^{-9}\epsilon^{-6})$ 。

**3. 与无 CQ 或复合提升的关系**。Theorem 3.4 与 Corollary 3.6 在完全不假设 Assumption 2 时仍给出定量复杂度上界（$O(\overline{\epsilon}^{-4}\max\{1, \overline{\epsilon}/\nu\})$ 次随机次梯度及对应随机函数值调用），但输出仅为平滑罚目标 $F^\nu$ 的 Moreau 包络近似驻点，不保证原问题可行性。Lemma 2.3 给出非光滑正部精确罚在带状违约区内排除不可行近似驻点的罚阈值 $\beta \gt (l_f + \epsilon) / \theta$ 。

---

#### 9. Li et al. (2024) — Stoc-iALM

**1. 条件与作用位置**。针对期望非线性等式约束复合优化（`arXiv:2212.09513v1`, *Comput. Optim. Appl.* 87(1):117–147, 2024），假设**全局违反度梯度正则条件（Assumption 3, Eq. (7), Sec. 2, p. 5）**：存在 $v \gt 0$ ，对任意 $\mathbf{x} \in \mathcal{X} = \operatorname{dom}(h)$ 满足

$$
v \|\mathbf{c}(\mathbf{x})\| \le \operatorname{dist}\left(-J_{\mathbf{c}}(\mathbf{x})^\top \mathbf{c}(\mathbf{x}), \mathcal{N}_{\mathcal{X}}(\mathbf{x})\right)
$$

条件作用在整个紧致定义域 $\mathcal{X}$ （近端映射自动保持），原始初值任意。

**2. 证明作用与常数依赖**。算法维护的对偶序列增长界来自自适应阻尼对偶步长（Eq. (5)），不依赖 CQ。Assumption 3 在 Theorem 1（Eq. (13)）中由子问题驻点导出均方可行性界 $O(v^{-2}\beta_{k-1}^{-2})$ ，并在 Lemma 5（Eq. (35)）中控制每轮子问题初始间隙 $B_F = O(v^{-2})$ 。罚参数按 $\beta_0 \sigma^k$ 几何增长，证明中充分终止外层轮数上界为 $K = O(\log_\sigma(v^{-1}\varepsilon^{-1}))$ 。原文 Theorem 3 给出 SFO 总复杂度显式界 $O(\varepsilon^{-5})$ （输出期望均方 $\varepsilon$-KKT 点）。对 `arXiv:2212.09513v1` 式 (8) 的条件化代数观察如下：若式 (8) 第一项主导（或取可和阻尼序列），笔记追踪上界为 $O(v^{-4}\varepsilon^{-5})$ ；v1 中常数阻尼与式 (8) 第二项系数存在参数耦合。另据出版社公开页确认，该文已发表期刊勘误（*Comput. Optim. Appl.* 89(2):575–578, 2024, `DOI:10.1007/s10589-024-00598-0`），受付费墙限制未核对勘误全文内容。

**3. 与无 CQ 或复合提升的关系**。未给出无 CQ 复杂度；Sec. 2（p. 5）指出："Due to nonconvexity of the constraints in (1), one may not even find a near-feasible point in polynomial time."

---

#### 10. Huang, Lin, Xu (2026) — iMELa

**1. 条件与作用位置**。针对有界多面体上光滑凸不等式约束非凸优化（`arXiv:2502.19764v2`），同时假设：(i) **Slater 条件（Assumption 3.1F）**（全局可行内点）；(ii) **指数 $d \in [1, 2]$ 的局部误差界条件（Local EBC, Assumption 3.3, Eq. (9)）**，作用于 KKT 点集 $\mathcal{X}^*$ 的 $\delta$-邻域。Proposition 3.4 证明 KKT 点集上的局部 LICQ 严格强于 $d = 1$ 局部 EBC（$\gamma = 16 / \zeta^2$ ）："If the constraints of (1) satisfy the local LICQ in (10), then Assumption 3.3 holds, but not vice versa." 初始点任意，原文不假设迭代滞留邻域，而是在 Proposition 5.5 证明（App. C.3）中按两种情形分别估计：残差小时由紧性反证引理进入邻域启用局部 EBC，残差大时切换至无误差界全局后备估计 Lemma 5.4。

**2. 证明作用与常数依赖**。Slater 条件在 Lemma 4.1 中保证对偶乘子全局一致有界 

$$
\|\boldsymbol{\lambda}^{(t)}\| \le M_{\boldsymbol{\lambda}} = \Theta(g_{\min}^{-1})
$$

 ，从而固定子问题光滑常数。局部 EBC 在势函数下降式 (25) 中控制近端可行偏差，经 Young 不等式令近端中心步长 $\theta(\epsilon) = \Theta(\epsilon^{2(d-1)})$ ，导出总一阶投影梯度复杂度上界 $O(\epsilon^{-2d}\ln(\epsilon^{-1}))$ （Theorem 5.6）。无二次罚项，近端系数 $p \gt L$ 为预设常数，$\theta(\epsilon)$ 显式依赖 $\gamma, R(\delta)$ 与 $M_{\boldsymbol{\lambda}}$ 。笔记追查常数上界：$d = 1$ 时对 $\gamma$ 为一次幂（局部 LICQ 下对 $\zeta^{-1}$ 为二次幂）；$d \in (1, 2]$ 主项对 $\gamma$ 为 $\gamma^{d-1}$ 次幂、对 $g_{\min}^{-1}$ 为 $d^2 - d + 5/2$ 次幂。

**3. 与无 CQ 或复合提升的关系**。Lemma 5.4 证明去除局部 EBC 与 LICQ、**仍保留 Assumption 3.1（含凸约束 Slater 条件）** 时，全局自动成立指数 $d = 2$ 类比界，从而无需局部误差界即可以 $O(\epsilon^{-4}\ln(\epsilon^{-1}))$ 总梯度复杂度求得真 $\epsilon$-KKT 点。引句（Sec. 5, p. 9）："However, when (26) does not hold, the local EBC is unavailable. In this case, we resort to the following global result, which holds without any error bound assumption."

---

#### 11. Dahal, Liu, Xu (2026) — DPALM

**1. 条件与作用位置**。针对紧凸域 $\mathcal{X}$ 上仿射等式加光滑凸不等式约束弱凸优化（`arXiv:2311.09065v3`, *Math. Program. Comput.* 18(3):579–628, 2026），采用 **Slater 条件（Assumption 3, Sec. 2, p. 9）**：存在 $\mathbf{x}_{\mathrm{feas}} \in \operatorname{int}(\mathcal{X})$ 使 $\mathbf{A}\mathbf{x}_{\mathrm{feas}} = \mathbf{b}$ 且 $g_{\min} \gt 0$ ，**不假设 $\mathbf{A}$ 行满秩**（仅用 $\mathbf{A}\mathbf{A}^\top$ 最小正特征值）。原文 Algorithm 1 初始化行要求原始初值 $\mathbf{x}^0 \in \mathcal{X}$ 任意，而对偶初值须满足 $\mathbf{y}^0 \in \operatorname{Range}(\mathbf{A})$ 且 $\mathbf{z}^0 \ge \mathbf{0}$ 。

**2. 证明作用与常数依赖**。Slater 条件与自适应阻尼对偶步长 

$$
\alpha_k \le \beta_k
$$

 协同在 Lemma 1 中保证对偶乘子一致有界于

$$
B_p = \Theta\left(\max\left\{r_{\mathcal{X}}^{-1}\sigma_+^{-1}, g_{\min}^{-1}\sigma_+^{-1}, g_{\min}^{-1}\right\}\right)
$$

在 Lemmas 2–3 中导出 $O(1/\beta_k)$ 可行性与互补松弛界；阻尼序列 $v_k$ 使罚参数按 $\beta_0 \sqrt{k+1}$ 增长（证明充分终止上界为 $O(\varepsilon^{-1})$ ；无阻尼全步则需更快增长且复杂度上界退化至 $\tilde{\mathcal{O}}(\varepsilon^{-3})$ ）。三类设定外层迭代上界均为 $\mathcal{O}(\varepsilon^{-2})$ ；原文总近端梯度步显式界：光滑目标为 $\tilde{\mathcal{O}}(\varepsilon^{-2.5})$ （输出 $\varepsilon$-KKT 点），复合目标 $l \circ \mathbf{c}$ 为 $\tilde{\mathcal{O}}(\varepsilon^{-3})$ （输出邻近见证点意义下的 near $\varepsilon$-KKT 点）。笔记追查对 $B_p$ 的上界依赖分别为 $\tilde{\mathcal{O}}(B_p^5 \varepsilon^{-2.5})$ （按 Remark 3 调选 $\beta_0$ 降至 $\tilde{\mathcal{O}}(B_p^3 \varepsilon^{-2.5})$ ）与 $\tilde{\mathcal{O}}(B_p^8 \varepsilon^{-3})$ 。

**3. 与无 CQ 或复合提升的关系**。Sec. 3.2（Assumption 6, Lemmas 9–10, Theorems 3–4）处理光滑映射与全域有限凸 $M_l$-Lipschitz 函数 $l$ 的复合目标 $f = l \circ \mathbf{c}$ ：链式法则与近端线性 Moreau 平滑自动成立，**对内层非线性映射 $\mathbf{c}(\mathbf{x})$ 无需附加 CQ**，仅需外部显式约束满足 Slater 条件。

---

### C 组

#### 12. Shi, Wang, Wang (2026) — MLALM

**1. 条件与作用位置**。针对随机目标加确定性光滑非凸等式与不等式约束（预印本 `mlalm-8.pdf`），主正则条件为 **Assumption 5（扩展 MFCQ 线性系统，Sec. 4.1, Eq. (40), p. 18）**："There exist positive constants $\delta$ and $Z$ such that for any $t \ge 1$ the linear system [...] has a solution $z^t \in -N_X^*(x^t)$ with $\lVert z^t \rVert \le Z$." 该条件直接假设在全部迭代点（含不可行点）上成立；作者在 **Appendix D（Proposition D.1 后，PDF p. 46）** 事后说明："As can be seen, Assumption 5 is required on all infeasible iterates, depending on a specific algorithm's behavior." Appendix D 另在简化无集合设定下给出仅作用于可行性驻点集 $Y^\star$ 的奇异值下界 Assumption D.2（需额外假设随机序列落于紧集，仅证依概率收敛，无复杂度）。

**2. 证明作用与常数依赖**。算法对偶迭代 $\lambda^t$ 的有界性仅来自约束有界与衰减对偶步长（Lemma 2），无需 CQ。在复杂度分析（Proof of Theorem 5, p. 25）中，Assumption 5 直接充当误差界，将无 CQ 的违约驻点界 Eq. (58) 转为平方可行性界 Eq. (59) 与一次幂互补松弛界 Eq. (60)。全部算法参数（预设固定罚 $\beta_0 T^\iota = \Theta(\epsilon^{-1})$ 、步长与动量）均不依赖 $(\delta, Z)$ 。原文 SFO 复杂度显式界：任意初值 $O(\epsilon^{-4})$ （Theorem 5），初始 $\sqrt{\epsilon}$-可行 $O(\epsilon^{-3})$ （Corollary 2）。笔记追查 Eqs. (59)–(61) 得互补松弛项成为正则常数瓶颈上界，分别含 $O((Z/\delta)^8 \beta_0^{-4} \epsilon^{-4})$ 与 $O((Z/\delta)^6 \beta_0^{-3} \epsilon^{-3})$ 。

**3. 与无 CQ 或复合提升的关系**。Theorem 4 与 Corollary 1 给出完全无 CQ 时的 SFO 复杂度上界：$O(\epsilon^{-4})$ （任意初值）与 $O(\epsilon^{-3})$ （近似可行初值），但输出退化为同时满足原始与违约平方驻点条件 Eqs. (50)–(51) 的 $\epsilon$-stationary point，无法排除不可行驻点（Sec. 4.1, p. 18）："Like in most penalty methods for nonconvex constrained optimization, the iterates generated by MLALM may get trapped around an infeasible stationary point, when no constraint qualification is assumed."

---

#### 13. El Bourkhissi, Necoara (2025a) — L-AL / ALSSF (`arXiv:2301.08345v2`)

**1. 条件与作用位置**。针对 $C^2$ 光滑非线性等式约束 $\min f(x)$ s.t. $F(x) = 0$ ：主设定（Sec. 4）采用 **Assumption 2-(ii)**，要求在任意紧集 $\mathcal{S} \subseteq \mathbb{R}^n$ 上一致满足 

$$
\|J_F(x)\| \le M_F
$$

 且最小奇异值不低于 $\sigma \gt 0$ （紧集一致 LICQ，$m \le n$ ）。引句（Sec. 2, p. 7）："Conditions (ii) hold when $F(\cdot)$ is differentiable on a neighborhood of $\mathcal{S}$ and satisfies an LICQ condition over $\mathcal{S}$ (hence, $m \le n$)." 结合紧水平集假设 Assumption 1 与近可行初值 Eq. (11)，**Lemma 7 通过联合数学归纳证明原始迭代滞留紧水平集且对偶有界**（注：附录推导用到 $\rho \ge 3\rho_0$ 而正文 Eq. (18) 仅写 $2\rho_0$ 项）。严格鞍点设定（Sec. 5, Algorithm 3）省去 LICQ，以直接假设原始紧集滞留与对偶有界 $\|\lambda^k\| \le M$ 为代价。

**2. 证明作用与常数依赖**。Algorithm 1 无投影无阻尼，乘子有界性完全来自 LICQ 与线性化对偶更新导出的恒等式 Eq. (41)。最小奇异值下界 $\sigma$ 给出乘子界（Eq. (43)）、将对偶差控为原始差（Lemma 2，含 $\sigma^{-4}$ ）、在 Lemma 4 中吸收 Lyapunov 正对偶上升项，并同步推出驻点性与可行性（Lemma 5）。非线性 $F$ 下罚参数 $\rho$ 为与 $\epsilon$ 无关的预设常数，Eq. (18) 主导项为 $\Omega(\sigma^{-8})$ ，Theorem 3（PDF p. 18）同时要求下界参数 $\underline{\beta} = \mathcal{O}(\sqrt{\rho})$ ，原文显式给出外层 / Jacobian 评估次数上界 $\mathcal{O}(\sqrt{\rho}\,\epsilon^{-2})$ ；仿射 $F$ （Corollary 1）原文显式给出 

$$
\mathcal{O}(\kappa_A^2 L_f (\bar{P} - \underline{P})\epsilon^{-2})
$$

 次矩阵向量乘，即 $\mathcal{O}(\sigma^{-2}\epsilon^{-2})$ 。关于非线性情形下将 Eq. (18) 阈值及 Lemma 8 中 $\bar{\gamma}$ 代入 Theorem 3 所涉及的更高 $\sigma$ 幂次（$\sigma^{-8}$ 或 $\sigma^{-10}$ ），因还依赖势函数差与正则化参数的联合选择且未获独立推导，本调研仅作备注而不纳入表 1 主表。

**3. 与无 CQ 或复合提升的关系**。未分析无 CQ 复杂度或不可行驻点，亦无复合提升分析。

---

#### 14. El Bourkhissi, Necoara, Patrinos, Tran-Dinh (2025b) — LIPAL (`arXiv:2503.01056v1`)

**1. 条件与作用位置**。针对含一般 proper lsc 非光滑项 $g$ 的非线性等式约束问题，采用基于水平次微分 $\partial^\infty g$ （描述函数非 Lipschitz 渐近方向的奇异次微分）的 **Assumption 2-(iii)**：在包含全部原始迭代的紧集 $\mathcal{S}$ 上，存在 $\sigma \gt 0$ 使

$$
\sigma \|F(x)\| \le \mathrm{dist}\left(-J_F(x)^\top F(x), \partial^\infty g(x)\right)
$$

当 $g$ 局部 Lipschitz 时 $\partial^\infty g = \{0\}$ ，退化为 $\sigma \|F(x)\| \le \|J_F(x)^\top F(x)\|$ 。全文未证明 $\{x^k\} \subset \mathcal{S}$ ，而是将其显式列为全部引理与定理的假设（Theorem 1, p. 11）："Suppose that Assumptions 1, 2, and 3 hold on some compact set $\mathcal{S}$ on which the primal sequence $\{x^k\}_{k \ge 0}$ belongs to." 初值需近可行 Eq. (17)。

**2. 证明作用与常数依赖**。证明将对偶扰动 $\tau \in (0, 1)$ 与 CQ 完全解耦：对偶扰动单独提供粗糙乘子界 $(\rho/\tau)\Delta$ 、Lyapunov 单调下降与原始驻点界；Assumption 2-(iii) 仅在 **Lemma 3（Eq. (9)）** 切入，导出与 $\rho$ 无关的乘子界并使扰动偏差项 $\tau / (\rho\sigma) \le \epsilon / 2$ 从而推出 $\epsilon$-可行性。罚参数 $\rho = \Theta(\tau \sigma^{-1}\epsilon^{-1})$ 与近端系数 $\beta = \Theta(\tau^{-1}\sigma^{-1}\epsilon^{-1})$ 显式依赖 $\sigma$ ；固定 $\tau$ 时原文外层 FO 评估复杂度上界为 $\mathcal{O}(\epsilon^{-3})$ （不含子问题内层求解代价，笔记追踪上界为 $\mathcal{O}(\tau^{-2}\sigma^{-1}\epsilon^{-3})$ ，Theorem 1）。在 Remark 2 的参数推导中，明确取 $\tau = \Theta(\epsilon^\eta)$ （$\eta \in [0, 1]$ ）且固定其余量时，罚尺度为 $\Theta(\sigma^{-1}\epsilon^{\eta - 1})$ ：当 $0 \lt \eta \lt 1$ 时 $\rho$ 仍随精度提高而增长，仅当 $\eta = 1$ 时得到与精度无关的尺度 $\Theta(\sigma^{-1})$ ；对应原文外层上界为 $\mathcal{O}(\epsilon^{-(3 + 2\eta)})$ （笔记追踪上界为 $\mathcal{O}(\sigma^{-1}\epsilon^{-(3 + 2\eta)})$ ）。

**3. 与无 CQ 或复合提升的关系**。无 CQ 时未给定量复杂度，仅由 Lemma 14 证明聚点满足可行性问题一阶条件 Eq. (69)。

---

#### 15. Zhu, Li (2026) — Smoothed Prox-Linear ALM (`arXiv:2607.08954v2`)

**1. 条件与作用位置**。针对纯复合不等式约束 

$$
\min_{\mathbf{x} \in \mathcal{X}} h_0(c_0(\mathbf{x}))
$$

 s.t. 

$$
h_i(c_i(\mathbf{x})) \le 0
$$

 （$h_i$ 全域有限凸 $L_h$-Lipschitz，$c_i \in C^2$ ），采用**局部乘子正则条件（Assumption 2.2）**：仅作用于近可行域 $\mathcal{R}_\delta$ （$\|G(\mathbf{x})_+\| \le \delta$ ），要求近积极线性化次梯度正线性组合到法锥距离不低于 $\bar{\sigma}\|\boldsymbol{\mu}\|$ （光滑情形等价于可行集上 MFCQ，Lemma 2.1）。无对偶正则化设定（$r_{\mathbf{y}} = 0$ ）另在 KKT 集附加分段线性、严格互补、提升 LICQ 与内点性（Assumption 4.1）。要求**可行初始点** $\mathbf{x}^0$ ；进入机制由证明建立：Proposition 4.5 结合 Lyapunov 下降计数证明在常数级大 $\rho$ 下至少 $N_K$ 步同时落入近可行域且步长小。

**2. 证明作用与常数依赖**。迭代全程先验对偶有界来自人工紧集截断 $\mathcal{Y}$ （半径 $R_{\mathbf{y}}$ ）。Assumption 2.2 仅在 **Proposition 4.6** 的好迭代上导出有效乘子界，从而证明人工截断边界**未触及**（

$$
\|\mathbf{y}^k\|_1 \lt R_{\mathbf{y}}
$$

 ），恢复原对偶锥 $\mathbb{R}_+^d$ 下的真 $\epsilon$-KKT 证书。$r_{\mathbf{y}} = 0$ 时 Assumption 4.1 经 Robinson 强正则性（即广义方程解映射在局部单值且 Lipschitz 连续）导出局部对偶误差界（Proposition 4.3）。原文引句（Sec. 4.1, p. 11）："In our analysis, Assumption 2.2 bounds the multipliers at the good iterates, whereas Assumption 4.1 provides the local solution stability needed to establish the dual error bound in Proposition 4.3." 罚参数为与 $\epsilon$ 无关的预设常数：

$$
\rho = \Theta\left(\frac{\Delta_0}{\delta_{\mathrm{cq}}^2}\right)
$$

与 $R_{\mathbf{y}}$, $r_{\mathbf{x}}$ 一并显式依赖局部正则常数。外层近端线性步复杂度上界：$r_{\mathbf{y}} \gt 0$ 为 $\mathcal{O}((\delta_{\mathrm{cq}}^{-4} + \bar{\sigma}^{-2})\epsilon^{-3})$ ；$r_{\mathbf{y}} = 0$ 为 $\mathcal{O}(\epsilon^{-2})$ （含非显式强正则常数）。

**3. 与无 CQ 或复合提升的关系**。无 Assumption 2.2 时，$r_{\mathbf{y}} \gt 0$ 仅得截断极小极大问题的 $\epsilon$-驻点而无法还原原锥 KKT。对于复合结构，Sec. 1（p. 3）指出 $h_i$ 全域有限凸 $L_h$-Lipschitz 使链式法则无需附加资格条件；算法不引入等式提升，Remark 4.4（p. 14）明言带符号等式乘子会破坏其 prox-linear 子问题凸性。

---

### D 组

#### 16. Liu et al. (2026) — NR-LALM (`arXiv:2608.19847v1`)

**1. 条件与作用位置**。针对光滑非线性等式约束 $\min f(x)$ s.t. $c(x) = 0$ （含随机目标与确定性约束），在开集 $\mathcal{U} \subseteq \mathbb{R}^n$ 上假设 **Assumption 2.1(iii)（一致 LICQ）**：对一切 $x \in \mathcal{U}$ 与 $u \in \mathbb{R}^m$ 成立 $\|\nabla c(x) u\| \ge \sigma \|u\|$ （$\sigma \gt 0$ ，蕴含 $m \le n$ ）。引句（Sec. 2.1, p. 4）："Condition (iii) is uniform LICQ on $\mathcal{U}$ and, in particular, implies $m \le n$." 与 "The following assumptions are imposed on an open set $\mathcal{U}$. We do not assume that the generated iterates lie in this set; that property is proved in Theorem 2.10." 确定性下由 Assumption 2.5 的 $\Delta$-缓冲邻域与 Theorem 2.10 归纳证明迭代与连线段留在 $\mathcal{U}$ 内；随机局部正则下由集合 $\mathcal{X}_\delta$ 的精确成员检验重启机制控制有限步越界概率不超过 $\delta$ （Theorem 3.7）。初值需满足 $\|\lambda_0\| \le \Lambda$ 与 $\rho \|c(x_0)\| \le \Lambda$ 。

**2. 证明作用与常数依赖**。乘子一致有界 $\|\lambda_k\| \le \Lambda$ 由局部一致 LICQ 与轨迹局部化归纳证明（Lemma 2.6），无需对偶阻尼或乘子投影。一致 LICQ 同时在预解式 (2.7) 中提供对偶曲率 $\beta + \rho \sigma^2$ 压制原步长、通过扰动恒等式 (2.2) 导出乘子增量误差界 (2.9)（含 $\sigma^{-2}$ ）、使一步记忆 Lyapunov 函数 (2.10) 在固定罚参数下吸收对偶上升项，并推出约束违反度界（Lemma 2.11）。Proposition 2.4 给出一组与 $\varepsilon$ 无关的预设充分参数构造（$\beta \ge \beta_0$ 、$\rho = \tau_\rho \beta = \Omega(\sigma^{-6})$ ，显式依赖 $\sigma$ 与光滑常数）。

原文显式复杂度界如下：

- **确定性 NR-LALM（Theorem 2.12, Eq. (2.16)）**：需 $K = \lceil C_{\mathrm{det}} \varepsilon^{-2} \rceil + 1 = \mathcal{O}(\varepsilon^{-2})$ 次迭代、FO 与精确 SPD 线性求解（笔记代入 Proposition 2.4 充分阈值追踪所得确定性上界为 $\mathcal{O}(\sigma^{-3}\varepsilon^{-2})$ ；二阶校正变体 NR-LALM+SOC 放宽阈值后确定性追踪上界可达 $\mathcal{O}(\sigma^{-5/3}\varepsilon^{-2})$ ）。
- **随机 NR-LALM（Corollary 3.8, Eq. (3.14)，输出均方 $\varepsilon$-KKT pair）**：在重启机制下分两层给出——单次尝试长度取

$$
K = \left\lceil \frac{C_{\mathrm{st}}}{(1 - \delta)\varepsilon^2} \right\rceil + 1
$$

含重启的期望确定性迭代、约束/Jacobian 计算与线性求解次数为 $O(K / (1 - \delta))$ ，展开后的主项含因子 $(1 - \delta)^{-2}$ （固定 $\delta$ 时为 $\mathcal{O}(\varepsilon^{-2})$ ）；期望随机梯度调用次数由式 (3.14) 给出：

$$
\mathbb{E}[N_{\mathrm{grad}}] \le \frac{\lceil K / Q \rceil B + 2 K b}{1 - \delta}
$$

按每次尝试 $O(K^{3/2})$ 代入时，显式因子为 $(1 - \delta)^{-5/2}$ 并另含批大小常数（固定 $\delta$ 时为 $\mathcal{O}(\varepsilon^{-3})$ ）。笔记由 Proposition 2.4 充分参数追踪得 $C_{\mathrm{st}} = O(\sigma^{-9})$ ，因批大小等其余常数随 $\sigma$ 的联合尺度未获独立确认，表 1 仅采用固定 $\delta$ 下原文显式期望界 $O(\varepsilon^{-2})$ 与 $O(\varepsilon^{-3})$ 。

**3. 与无 CQ 或复合提升的关系**。全文围绕固定罚参数与经典乘子更新在一致 LICQ 下的收敛与复杂度，未分析无 CQ 复杂度、不可行驻点或复合提升问题。

---

#### 17. Deng et al. (2026) — ALM 综述 (`arXiv:2510.16827v1`, *SIAM Review* 68(3))

**1. 条件与作用位置**。系统梳理 ALM 文献中的正则条件谱系：(i) 可行点 LICQ（Definition 2.2）与 MFCQ（Definition 2.3）保证局部极小点乘子存在（Theorem 2.6）；(ii) 复合锥约束可行点 Robinson CQ（Sec. 2.3.3，经典 NLP 下退化为 MFCQ）；(iii) 凸问题与锥凸约束 Slater 条件（Definition 2.4、Assumption 5.6(V)）；(iv) 非 Lipschitz 目标的松弛常正线性相关条件（relaxed CPLD，即有效约束梯度正线性相关性质在局部邻域保持不变）与基本规范 BQ（Sec. 4.1）；(v) 迭代序列上的复杂度正则条件 Assumption 5.6(III)（同 Sahin 2019 / Li 2021）；(vi) 局部无 CQ 收敛所需的二阶充分最优性条件（SOSC，Eq. (5.3)，即 Lagrange 函数 Hessian 在临界锥上严格正定）、半孤立平静性与强变分凸性（Sec. 5.2）。

**2. 证明作用与常数依赖**。

- **强对偶与有限罚阈值**：凸问题在 Slater 条件下对任意固定 $\rho \gt 0$ 成立 AL 强对偶（Theorem 2.8）；非凸问题在目标下有界及相应 level-boundedness 条件下，Theorem 2.10 通过令 $\rho \to +\infty$ 给出渐近强对偶保证；同时 Corollary 2.13 指出存在有限充分罚阈值当且仅当支持精确罚表示，Sec. 2.1.7 指出二次增广函数常无有限阈值（原文保留限定词 "often"），而尖锐增广函数（如 $\ell_1$ 范数）在温和条件下支持有限阈值。
- **全局无 CQ 渐近收敛**：在 Assumption 5.1（同时对光滑部分、非光滑项与闭集投影等对象作规定）下，Practical ALM（Algorithm 1）以内层误差趋零生成序列；Theorem 5.3 先给出聚点可行的充分条件（$\{\rho_k\}$ 有界或 AL 值一致有上界），并在子序列满足 **$q$-attentive convergence**（点列收敛于极限点且函数值趋于**极限点处的函数值**，即 $q(x^k) \to q(x^*)$ ）的前提下导出渐近 Mordukhovich 驻点（AM-stationarity）；Proposition 5.4 在 Assumption 5.1 下证明每个聚点均为不可行度量最小化问题 (5.1) 的 M-驻点（该结论本身不意味着聚点必然不可行）："Suppose Assumption 5.1 holds. A sequence $\{x^k\}$ of iterates is generated by Algorithm 1 with $\epsilon \to 0$. Then each accumulation point $x^*$ of $\{x^k\}$ is an M-stationary point of the feasibility problem"
- **局部无 CQ 线性收敛**：Theorem 5.5（引 Fernández–Solodov）证明在 KKT 对满足 SOSC 时，无需任何 CQ 或乘子唯一性，大常数罚参数即可实现局部 Q-线性收敛："Notably, this analysis does not require a constraint qualification or uniqueness of Lagrange multipliers." Table 2 汇总非凸 ALM 复杂度（注：Table 2 将 Sahin 2019 记为 $\mathcal{O}(\epsilon^{-3})$ 、将 Xie & Wright 2021 记为 $\mathcal{O}(\epsilon^{-2})$ 梯度复杂度，与 A 组及 G 组核查口径存在差异）。

**3. 与无 CQ 或复合提升的关系**。综述指出无 Assumption 5.6 条件时非凸复杂度分析无法获得可行性（Remark 5.7），且未给出无 CQ 定量复杂度；Sec. 9 将非凸全局常数罚参数分析列为未充分探索方向。

---

#### 18. Zhu et al. (2026) — LSALM (`arXiv:2604.04130v1`)

**1. 条件与作用位置**。针对正交约束 $\bm{X}^\top \bm{X} = \bm{I}_n$ 上的非光滑弱凸复合优化，不外加抽象 CQ 假设，而是直接证明约束在管状邻域 $\|G(\bm{X})\| \le \delta$ （$\delta \in (0, 1)$ ）上自动满足**局部一致 CQ（Eq. (4.3)）**：$\sigma_{\min}(\bm{X}) \ge \sqrt{1 - \delta} \gt 0$ ，从而 

$$
2\sqrt{1 - \delta} \|G(\bm{X})\|_F \le 2 \|\bm{X} G(\bm{X})\|_F
$$

 （Remark 4.6）。外围紧集 $\mathcal{X}$ 包含秩亏矩阵，不满足全局 LICQ。初始点要求精确可行；Proposition 4.5 与 4.7 通过势函数下降计数证明在常数级大 $\rho$ 下正比例迭代落入管状邻域且满足 $\bm{X}^{k+1} \in \operatorname{int}(\mathcal{X})$ 与 $\bm{Y}^k \in \operatorname{int}(\mathcal{Y})$ 。

**2. 证明作用与常数依赖**。采用三层解耦机制：(i) 紧集投影 $\mathcal{Y}$ 提供全程先验乘子界 $R_{\bm{Y}}$ ；(ii) 对偶 Tikhonov 阻尼 $-(\varepsilon / 2)\|\bm{Y}\|_F^2$ 绕开全局 LICQ 缺失，诱导对偶 $\varepsilon$-强凹性与误差界（Lemma 4.3），决定 $\beta = \mathcal{O}(\varepsilon)$ 与 $\mathcal{O}(\epsilon^{-3})$ 复杂度上界；(iii) 管状邻域局部一致 CQ 在好迭代上反解出 

$$
\|\bm{Y}^k\|_F \lt R_{\bm{Y}}
$$

 （Proposition 4.7），使投影边界未触及，从而从对偶差分恢复可行性（Lemma 4.9）。原文引句（Remark 3.7(ii), p. 8）："This perturbation acts as a Tikhonov regularization that analytically induces strong concavity in the dual function allowing us to establish a strict dual error bound and effectively bypass the reliance on the global Linear Independence Constraint Qualification (LICQ)." 罚参数 $\rho \gt 2(\Phi^0 - f_{\min}) / \delta^2$ 为预设固定常数，对偶阻尼 $\varepsilon = \Theta(\epsilon)$ 。单循环显式 FO 与近端步复杂度原文为 $\mathcal{O}(\epsilon^{-3})$ ，笔记追查中间常数得关于局部下界 $\bar{\sigma} := \sqrt{1 - \delta}$ 的上界 $\mathcal{O}(\bar{\sigma}^{-4}\epsilon^{-3})$ 。

**3. 与无 CQ 或复合提升的关系**。虽用对偶阻尼绕开全局 LICQ，但去除人工对偶投影并恢复原问题 $\epsilon$-KKT 仍依赖正交约束在管状邻域自动具备的局部一致 CQ；完全无局部 CQ 时的复杂度未给出。

---

### G 组（正则常数进入复杂度的代表工作）

#### 19. Xie, Wright (2021) — Proximal AL

*版本说明*：核定书目为 `arXiv:1908.00131v4` 及发表版 *J. Sci. Comput.* 86:38, 2021（`DOI:10.1007/s10915-021-01409-y`），原文约束梯度矩阵按列排列为 $\nabla c(x) \in \mathbb{R}^{n \times m}$ 。Deng 2026 Table 2 将其梯度复杂度简记为 $\mathcal{O}(\epsilon^{-2})$ 。

**1. 条件与作用位置**。针对光滑非线性等式约束 $c(x) = 0$ ，**Assumption 2(ii)**（Sec. 2, p. 8）在紧水平集 $\mathcal{S} = S_{\hat{\alpha}}^0$ 上假设一致最小奇异值下界 $\sigma_{\min}(\nabla c(x)) \ge \sigma \gt 0$ （等价于紧集上一致 LICQ）。引句（Sec. 2, p. 8）："(ii) holds when $c(x)$ is smooth on a neighborhood of $S$ and satisfies an LICQ condition over $S$, and (iii) holds if $\nabla c(x)$ is locally Lipschitz continuous on $S$." 外层迭代与子问题水平集留在 $S_{\hat{\alpha}}^0$ 内由 Lemmas 3–4 归纳严格证明保持（Newton-CG 试探点位于二阶光滑邻域 $\mathcal{N}_{\hat{\alpha}}$ 列为假设 Assumption 5(a)）；初值需近可行 

$$
\|c(x_0)\|^2 \le \min\{C_0 / \rho, 1\}
$$

 。

**2. 证明作用与常数依赖**。一致 LICQ 在 Lemma 3 中给出无阻尼无投影的乘子一致界（Eq. (21)）：

$$
\|\lambda_k\| \le \frac{M_f + \beta D_S + 1}{\sigma}
$$

并在 Lemma 2（Eqs. (10)–(11)）中以常数 $C_1 = \Theta(\sigma^{-4})$ 用原始步长控制对偶步长平方，从而借充分大罚参数 $\rho_\eta = \Theta(\sigma^{-4}\epsilon^{-\eta})$ （$\eta \in [0, 2]$ ，二阶与总复杂度需 $\eta \in [1, 2]$ ）压制 Lyapunov 上升项并推出可行性。罚参数强依赖 $\sigma$ （Algorithm 3 几何试探可免预知 $\sigma$ ）。笔记追查证明中 $\sigma \to 0^+$ 的上界幂次（区分外层与内层计数单位）：非自适应外层迭代 $O(\sigma^0 \epsilon^{\eta - 2})$ （$\sigma^{-4}$ 被 $\rho_\eta$ 吸收），自适应外层 $O(\sigma^{-4}\epsilon^{\eta - 2})$ ；非线性 $c$ 下子问题 Hessian Lipschitz 常数 $L_{k,H} = O(\rho) = O(\sigma^{-4}\epsilon^{-\eta})$ ，导致 Newton-CG 总迭代出现 $L_{k,H}^3$ 放大，一阶 $\epsilon$-1o 追踪上界达 $O(\sigma^{-12}\epsilon^{-2\eta - 7/2})$ （$\eta = 1$ 时 $O(\sigma^{-12}\epsilon^{-11/2})$ ）、二阶 $\epsilon$-2o 达 $O(\sigma^{-12}\epsilon^{-2\eta - 5})$ （$\eta = 1$ 时 $O(\sigma^{-12}\epsilon^{-7})$ ），大 $n$ HVP 追踪上界分别达 $\tilde{O}(\sigma^{-14}\epsilon^{-5\eta/2 - 15/4})$ 与 $\tilde{O}(\sigma^{-14}\epsilon^{-5\eta/2 - 11/2})$ ；线性 $c$ 下 $L_{k,H} = O(\sigma^0)$ ，Newton-CG 总迭代对 $\sigma$ 为 $\sigma^0$ （$\eta = 2$ 时 $O(\epsilon^{-3/2})$ 与 $O(\epsilon^{-3})$ ），大 $n$ HVP 对 $\sigma$ 降至 $\sigma^{-1}$ 。

**3. 与无 CQ 或复合提升的关系**。主算法无无-CQ 复杂度定理；Remark 2(i) 指出 Phase I 预处理若失败则在 $O(\epsilon^{-3/2})$ 步终止于 $\|c(x)\|^2$ 的不可行驻点。

---

#### 20. Alacaoglu, Wright (2024) — Single Loop STORM ALM/QPM

**1. 条件与作用位置**。针对随机非凸光滑目标配三类等式约束（`arXiv:2311.00678`）：(i) **Case (I) 确定性线性等式 $Ax = b$**：用 $A^\top A$ 的最小非零特征值 $\delta = \sigma_{\min}^+(A)^2 \gt 0$ （Eq. (1.3)），不要求 $A$ 行满秩，作用于 $\operatorname{Range}(A)$ 全局；(ii) **Case (II) 确定性光滑非线性等式**与 **Case (III) 随机光滑非线性等式**（含 ALM 扩展）：假设 **Assumption (A5)**（Sec. 3.1, p. 7），在全部迭代点 $x_k \in X$ 处满足

$$
\mathsf{d}\left(\nabla c(x)^\top c(x), -N_X(x)\right) \ge \delta \|c(x)\|
$$

此处 $\delta$ 为一阶奇异值量纲，直接假设沿轨迹成立。引句（Sec. 3.1, p. 7）："We also use a generalization of the full rank assumption on the Jacobian. [...] Let us note that this is implied by assuming LICQ in the whole space." 三类设定初值均任意。

**2. 证明作用与常数依赖**。(i) **线性 Case (I)** 中 Eq. (1.3) 控制预设常数罚 $\rho = \Theta(L_f / \delta)$ 的对偶上升项并反推可行性，但常数步长使乘子无一致上界，势能下界转由伸缩求和反证（Lemma B.8）；初始步长参数强依赖 $\delta$ （$k_0 = \Theta(\delta^{-12})$ ）；原文总 SFO 样本复杂度显式界为 $\tilde{O}(\varepsilon^{-3})$ （原文明确以精度依赖为分析重点）。本笔记按证明指定常数追踪所得两项上界（均仅标为笔记追踪上界，且仅属线性 Case (I)，不能用作一般非线性等式的代价）：任意初值为

$$
\tilde{O}\left(\delta^{-21/2}\varepsilon^{-3} + \delta^{-11}\varepsilon^{-2}\right)
$$

（按线性矩阵奇异值 $\sigma = \sqrt{\delta}$ 对应 $\sigma^{-21}\varepsilon^{-3} + \sigma^{-22}\varepsilon^{-2}$ ）；可行初值同样包含两项之和：

$$
\tilde{O}\left(\delta^{-9}\varepsilon^{-3} + \delta^{-10}\varepsilon^{-2}\right)
$$

因独立改变两参数时第二项与第一项之比为 $\varepsilon / \delta$ ，仅在显式限定参数范围（例如 $\varepsilon \le \delta$ ）时第一项才可吸收第二项。(ii) **非线性 Cases (II)/(III)** 中递增罚参数 $\rho k^{1/4}$ 或 $\rho k^{1/5}$ 及步长**完全不依赖 $\delta$** （ALM 乘子有界来自归一化可和衰减对偶步长 Eq. (D.4)）；(A5) 充当误差界控制变罚势能扰动和 $O(\delta^{-2})$ （Lemma C.3）并推可行性；原文总 SFO 样本复杂度显式界为 Case (II) $\tilde{O}(\varepsilon^{-4})$ 与 Case (III) $\tilde{O}(\varepsilon^{-5})$ ，笔记追查并补齐附录平方项后的追踪上界分别含 $\delta^{-4}$ 与 $\delta^{-5}$ 。

**3. 与无 CQ 或复合提升的关系**。未分析无 CQ 复杂度；Remark 3.4 说明 Cases (II)/(III) 可将投影替换为近端算子以支持凸非光滑复合项；Sec. 5 将确定性非线性约束常数罚 ALM 列为开放问题。

---

#### 21. Kong, Melo, Monteiro (2023) — IAIPAL

**1. 条件与作用位置**。针对确定性线性等式约束非光滑复合非凸问题 $\min f(z) + h(z)$ s.t. $Az = b$ ，**不要求 $A$ 行满秩**，而是组合三项静态问题级条件：(i) Slater 型严格内点条件 (B4)，存在 $\bar{z} \in \operatorname{int}(\mathcal{H})$ 使 $A\bar{z} = b$ （Slater 半径 $\bar{d} \gt 0$ ，几何比 $\theta_D := D / \bar{d}$ ）；(ii) 非零线性算子 $A$ 的最小正奇异值 $\sigma_A^+ \gt 0$ （条件数 

$$
\theta_A := \|A\| / \sigma_A^+
$$

 ，Lemma 3.8）；(iii) $h$ 在紧凸有效域 $\mathcal{H}$ 上 $L_h$-Lipschitz（(B2)）。允许任意不可行初值 $z_0 \in \mathcal{H}$ 与 $p_0 = 0$ ，由证明保持 $z_k \in \mathcal{H}$ 与 $p_k \in A(\mathbb{R}^n)$ 。

**2. 证明作用与常数依赖**。上述三条件在无对偶阻尼、无投影、无步长衰减的经典乘子更新下，借 Lemmas 3.8–3.11 与 Proposition 3.12 归纳导出独立于罚参数 $c$ 与迭代步 $k$ 的乘子一致上界

$$
\|p_k\| \le \frac{\theta_D \kappa_0}{\sigma_A^+} \quad \text{(Eq. 3.27)}
$$

进而控制可行性、驻点残差与外层迭代数。引句（Sec. 3, p. 18）："The following technical result establishes the boundedness of the sequence of Lagrange multipliers $\{p_k\}$ if instead (B4) is assumed, and hence $\bar{d} \gt 0$." 罚参数几何倍增，证明中充分终止阈值上界为 $O(\Gamma \varepsilon^{-1})$ ，算法参数仅需 $m_f$, $L_f$, $\|A\|$ 而不依赖 $\bar{d}$ 或 $\sigma_A^+$ 。记组合正则常数

$$
\Gamma := \theta_A \theta_D \propto \bar{d}^{-1}(\sigma_A^+)^{-1}
$$

笔记按 Theorem 2.4 与 Corollary 2.5 追踪所得总 ACG 步数上界为：间歇对偶更新 $\tilde{O}(\Gamma^{5/2}\varepsilon^{-5/2})$ （对 $\bar{d}^{-1}$ 与 $(\sigma_A^+)^{-1}$ 均为 $5/2$ 次幂）；每步完整更新 $\tilde{O}(\Gamma^3 \varepsilon^{-3})$ （驻点项 3 次幂，可行项 $5/2$ 次幂）。

**3. 与无 CQ 或复合提升的关系**。未给出无 (B4) 复杂度；Sec. 3（p. 18）明言当 $\bar{z} \in \partial \mathcal{H}$ 时 $\bar{d} = 0$ 致乘子界失效。

---

#### 22. Boob, Deng, Lan (2023) — ConEx & Inexact PPM

**1. 条件与作用位置**。针对紧凸集 $X$ 上纯不等式函数约束优化（确定性、半随机与全随机），设四层 CQ：(i) 凸情形假设存在鞍点；(ii) 非凸 Algorithms 2–3 采用 **Strong MFCQ（Assumption 3.2）**（可行集每点满足定性非光滑 MFCQ，无定量常数）配严格可行初值（Assumption 3.3），外迭代严格可行性由归纳证明保持；(iii) 非凸 Algorithm 4 采用 **Strong Feasibility（Assumption 3.15, Eq. (3.39)）**：存在单点 $\bar{x} \in X$ 满足 

$$
\psi_i(\bar{x}) \le -2\mu_i D_X^2
$$

 ，允许任意不可行初值 $x_0 \in X$ ；(iv) 凸约束特例退化为标准 Slater 条件。引句（Sec. 3, p. 21）："All the points in the feasible set of problem (1.1) satisfy MFCQ."

**2. 证明作用与常数依赖**。CQ 保证局部极小满足 KKT 且每个强凸近端子问题均满足 Slater 条件并具一致乘子界 

$$
\lVert y_k^* \rVert_1 \le B
$$

 （以下写作 $B$ ）：Strong MFCQ 通过反证得存在性未知路径依赖常数 $B$ （Theorem 3.10，外层复杂度上界 $O(B \varepsilon^{-1})$ ）；Strong Feasibility 通过 Lemma 3.17 给出显式常数 

$$
B \propto \gamma_{\mathrm{Slater}}^{-1} := (\mu_{\min} D_X^2)^{-1}
$$

 （Eq. (3.43)）。无罚参数，但 Algorithm 4 外迭代数、子问题精度 $\Theta(\varepsilon / B^2)$ 与内层 ConEx 步长均显式依赖 $B$ 。输出证书严格区分返回点与可行见证点（Definitions 3.3–3.4）：返回点 $\hat{x} \in X$ 为（随机）$(\varepsilon, \delta)$-KKT 点，即存在可行 $\varepsilon$-KKT 见证点 $x \in X$ 使平方距离 $\lVert x - \hat{x} \rVert^2 \le \delta$ （随机版取期望），且在见证点 $x$ 处驻点残差平方不超过 $\varepsilon$ 、互补松弛 

$$
\sum_i \lvert y^{(i)} \psi_i(x) \rvert \le \varepsilon
$$

 为一次幂。笔记追查 Corollary 3.20 得可行初值（不可行初值括号内）总 ConEx 步数上界为光滑确定 $O(B^{7/2}\varepsilon^{-3/2})$ （$B^{9/2}$ ）、光滑半随机 $O(B^3 \varepsilon^{-2})$ （$B^4$ ）、非光滑确定/半随机 $O(B^5 \varepsilon^{-2})$ （$B^6$ ）、全随机 $O(B^8 \varepsilon^{-3})$ （$B^9$ ），对 $\gamma_{\mathrm{Slater}}^{-1}$ 同指数。

**3. 与无 CQ 或复合提升的关系**。无无-CQ 复杂度定理；Eq. (3.6) 给出无严格可行性时 KKT 失效反例，Proposition 3.6 后指出无 MFCQ 时乘子界在边界可能发散至无穷。

---

#### 23. Ma, Lin, Yang (2020) — IQRC

**1. 条件与作用位置**。针对紧凸集 $\mathcal{X}$ 上弱凸非光滑不等式约束 

$$
g(x) := \max_i f_i(x) \le 0
$$

 （`arXiv:1908.01871v3`），采用 **Uniform Slater's Condition（Assumption 1B, Sec. 3, p. 3）**：存在双常数 $\sigma_\epsilon \gt 0$ 与 $\rho_\epsilon \gt 0$ ，使对任意 $\epsilon^2$-可行点 $x \in \mathcal{X}$ 均有

$$
\min_{y \in \mathcal{X}}\left\{g(y) + \frac{\rho + \rho_\epsilon}{2}\|y - x\|^2\right\} \lt -\sigma_\epsilon
$$

引句（Sec. 2, p. 3）："Strong feasibility condition is stronger than our uniform Slater's condition but, on the other hand, is easier to verify. The relative strength between (strong) MFCQ and the uniform Slater's condition is unknown." 要求 $\epsilon^2$-可行初值，迭代列 $\epsilon^2$-可行性由证明归纳保持（随机版经 union bound 高概率保持）。

**2. 证明作用与常数依赖**。Uniform Slater 保证每个强凸近端子问题 Eq. (9) 严格可行且借强凸性与 Young 不等式给出优于常规 $\sigma_\epsilon^{-1}$ 的乘子一致界 $\bar{\lambda} = O(\sigma_\epsilon^{-1/2})$ （Lemma 1），进而在 Theorem 1 中控制外层约束误差项、在随机内层 Algorithm 3 中控制虚拟队列高概率界 $\Lambda = \tilde{O}(\sigma_\epsilon^{-1})$ 。无罚参数，但子问题容差 $\hat{\epsilon}$ 与内层步数显式依赖 $\sigma_\epsilon$ 与 $\hat{\rho} - \rho \le \rho_\epsilon$ 。输出证书严格区分逐点定义与高概率期望定理：Algorithm 1 返回均匀随机选出的迭代点 $x_R$ ；Definition 1（Eq. (5), p. 5）将逐点 **nearly $\epsilon$-stationary point** 定义为距精确近端见证点 $\widehat{x}$ 的欧氏距离满足 $\|\widehat{x} - x\| \le \epsilon$ ；Theorem 1（p. 5）则给出高概率期望平方距离保证——以至少 $1 - \delta$ 概率满足

$$
\mathbb{E}_R\|x_R - \widehat{x}_R\|^2 \le \epsilon^2, \qquad g(x_R) \le \epsilon^2
$$

并由 Eq. (7) 诱导见证点 $\widehat{x}$ 满足精确可行、$O(\epsilon)$ 一次幂对偶残差与 $O(\epsilon^2)$ 二次幂互补松弛。总次梯度步数上界：确定性非光滑（Theorem 2）显式为

$$
O\left(\sigma_\epsilon^{-1/2} \rho_\epsilon^{-7/2} \epsilon^{-4}\right)
$$

确定性光滑拓展（Remark 2）为 $O(\epsilon^{-3})$ ；全随机非光滑（Theorem 3，笔记追查 Supp Eqs. (12)–(17)）为

$$
\tilde{O}\left(\sigma_\epsilon^{-3} \rho_\epsilon^{-4} \epsilon^{-6}\right)
$$

**3. 与无 CQ 或复合提升的关系**。未给出无 Uniform Slater 时的复杂度定理；Remark 1 仅针对无可行初值提供 $O(\epsilon^{-4})$ 预极小化 $g(x)$ 的保证。

---

### E 组（无 CQ 复杂度、SQP 奇异值与 AKKT 理论）

*范围与文献说明*：本组正文核读 Cartis–Gould–Toint、Facchinei 等、Jia–Grimmer、Curtis / Berahas、Birgin 等与 Andreani 等；Grapiglia & Yuan (2021, `arXiv:1906.05622`, *IMA J. Numer. Anal.*) 未单设专节，但在 E 组综合中单独列出其已知可行初值下的有界与无界罚参数结果。Qi & Wei (2000)（CPLD 源头文）受出版商付费墙封锁，标注为 `[全文不可达]`。

#### 24. Cartis, Gould, Toint (2011) — Composite Exact Penalty

*版本说明*：本节与总览表统一采用发表版 *SIAM J. Optim.* 21(4):1721–1739（`DOI:10.1137/11082381X`）Theorem 3.2 式 (3.20)–(3.21) 的复杂度界；早期技术报告版 RAL-TR-2011-005 因未计入初始罚值 $\Phi(x_0$, $\rho_k) = O(\bar{\rho})$ 的一阶 $\bar{\rho}$ 因子，曾记为 $O(\bar{\rho}^2 \epsilon^{-2})$ 与 $O(\epsilon^{-4})$ 。

**1. 条件与作用位置**。求解无约束复合问题 $\min f(x) + h(c(x))$ 并特化至光滑等式约束 NLP 精确罚 $f(x) + \rho \|c(x)\|$ 。**全部定理不假设任何 CQ**。假设 $f, c \in C^1(\mathbb{R}^n)$ 、$h$ 全空间凸且 $L_h$-Lipschitz、梯度与 Jacobian 在步长线段上全局 Lipschitz、$f$ 全空间下有界；Theorem 3.2(ii) 额外假设主迭代列 $\{x_k\}$ 有界。

**2. 证明作用与常数依赖**。信任域/二次正则化参数自适应更新，不依赖正则常数。罚参数 $\rho_k$ 由 steering 机制 (3.14) 自适应递增；当无 CQ 导致 $\rho_k$ 无界且主迭代有界（梯度界 $M_g$ ）时，证明中一旦达到充分终止阈值（Eq. (3.24)）

$$
\rho_{k-1} \ge \frac{M_g}{(1 - \xi)\epsilon}
$$

必然触发违约临界终止。无约束复合问题 FO 评估复杂度上界为 $O(\epsilon^{-2})$ ；精确罚 NLP（发表版 Theorem 3.2）在 $\rho_k \le \bar{\rho}$ 时为 $O(\bar{\rho}^3 \epsilon^{-2})$ （Eq. (3.20)），在 $\rho_k$ 无界且主迭代有界时为 $O(\epsilon^{-5})$ （Eq. (3.21)），均不含正则常数。

**3. 与无 CQ 或复合提升的关系**。输出为严格二选一（Theorems 3.1–3.2）：若 

$$
\|c(x_k)\| \le \kappa_c \epsilon
$$

 则为 unscaled $\epsilon$-KKT 点，否则为违约度量 $\|c(x)\|$ 的不可行临界点（满足 $\|J(x_k)^\top \tilde{y}\| \le \epsilon$ ）。引句（Theorem 3.2(ii)）："Then Algorithm 3.1 will terminate either with an approximate KKT point of (1.3) or an infeasible critical point of the feasibility measure (3.9)"

---

#### 25. Cartis, Gould, Toint (2014 & 2017 Corrigendum) — SSSD

**1. 条件与作用位置**。针对光滑非凸 NLP，2014 文与 2017 勘误（`DOI:10.1007/s10107-016-1016-4`，本节按 2017 勘误版陈述）均**明文声明不假设也不需要任何 CQ**（2017 Sec. 2.1, p. 3）："Thus no constraint qualification will be presumed or required in the definition of our algorithm or in its analysis." 仅假设 $c$ 全局 $L_J$-光滑、$f$ 在可行集邻域 $C_1$ （及扩充邻域）上 $L_g$-光滑且上下有界；Phase 2 通过单调不增信任域半径与目标跟踪不变式 

$$
\varphi(x_k; t_k) = \epsilon_p
$$

 严格证明迭代及试探点留在邻域内（2017 Lemma 2.3 修补 2014 试探点越界漏洞）。

**2. 证明作用与常数依赖**。2014 文 Lemma 3.5 误宣称以 $O(\epsilon^{-2})$ 求得 unscaled $\epsilon$-KKT 点；2017 勘误证伪该引理（"Unfortunately, the proof of Lemma 3.5 in that paper uses a result from an earlier paper in an incorrect way, and indeed the result of the lemma is false."），将 Phase 2 merit 函数替换为单边 $\max(f(x) - t, 0) + \|c^-(x)\|$ （Eq. (2.20)）。Theorem 2.9 要求三重容差条件：

$$
0 \lt \epsilon_p \le \kappa_{C_1}, \qquad 0 \lt \epsilon_d \lt \min\{1, \epsilon_p\}, \qquad \epsilon_p + \epsilon_d \le \epsilon_c
$$

在此前提下，Lemma 2.8 保证归一化乘子

$$
\|(\nu_k, z_k)\|_D = 1
$$

按 $\nu_k \gt 0$ 或 $\nu_k = 0$ 分离 scaled KKT 与退化违约临界点，且互补松弛由 

$$
\epsilon_p + \epsilon_d \le \epsilon_c
$$

 控制。无增长罚参数；Theorem 2.9 给出总 FO 评估复杂度上界 $O(\epsilon_d^{-2})$ ，常数对 $L_g$ 与 $L_J$ 呈线性阶，无正则常数。

**3. 与无 CQ 或复合提升的关系**。该算法在无 CQ 下以 $O(\epsilon_d^{-2})$ 一阶评估上界输出 **scaled KKT**（残差除以 $\|(y_k$, $1)\|_D$ ，与 FJ 条件同构）或违约临界点二选一。原文总结句（2017 Sec. 3 Conclusion）："Our new algorithm and analysis reveals a worst-case complexity bound of $O(\epsilon^{-2})$ function and derivative evaluations to find either an approximate (scaled) KKT point or an approximate stationary point of the violation of the constraints."

---

#### 26. Facchinei et al. (2021) — Ghost Penalties

**1. 条件与作用位置**。针对闭凸集 $K$ 上 $C^{1,1}$ 光滑非凸不等式约束 $g(x) \le 0$ （`arXiv:1709.03384v3`）：主复杂度定理（Theorems 1(i), 2, 3, 4；Corollaries 1–2）**完全不假设 CQ 亦不假设可行性**，需闭凸集 $K$ 紧致（Sec. 6 提供替代强迫条件）以及 Theorem 2 所需的 Assumptions A, C1, D 与精度范围条件；强结果（Theorem 1(ii), Corollary 3）假设扩展 MFCQ（eMFCQ，即违约最大活性约束梯度与法锥 $N_K(x)$ 无非零正线性相关），分别作用于极限点与全集 $K$ 。迭代留在 $K$ 内由凸性自动证明保持。

**2. 证明作用与常数依赖**。非光滑精确罚 

$$
W(x; \varepsilon) = f(x) + \varepsilon^{-1}\max_i g_i(x)_+
$$

 作为「ghost penalty」仅用于分析而不进入算法更新：无 CQ 下按子问题乘子是否一致有界分两种情形估计，未触发终止时保持罚阈值下界 $T^{\nu_i} \gt \delta / (2B)$ ，裂项导出至多 $O(\delta^{-4})$ 次外层强凸子问题求解在步骤 (S.2) 或 (S.4) 终止（已知可行初值降为 $O(\delta^{-3})$ ，加一致凸近似 UCA 降为 $O(\delta^{-2})$ ）；处处 eMFCQ 导出子问题乘子全局界 $M$ ，排除退化分支并将上界提升至 $O((mM)^2 \delta^{-2})$ （可行初值 $O(mM \delta^{-2})$ ）。

**3. 与无 CQ 或复合提升的关系**。无 CQ 输出 $\delta$-广义驻点（Definition 3）：scaled-KKT 点（Eq. (55)，极限随乘子有界或无界分别收敛至 KKT 或 FJ 点）或不可行违约驻点（Eqs. (54)/(56)）。引句（Sec. 5.1, p. 24）："Passing to the limit in (55), if the corresponding sequence $\xi^k$ is bounded, $\bar{x}$ is a KKT point of problem (P). If, instead, $\xi^k$ is unbounded, $\bar{x}$ must be a FJ point"

---

#### 27. Jia, Grimmer (2025) — Proximal-Guided SSM

*版本说明*：核定预印本 `arXiv:2212.00927v3`（2024-03-15）与发表版 *SIAM J. Optim.* 35(2), 2025。

**1. 条件与作用位置**。针对无界闭凸域 $X$ 上弱凸非光滑不等式约束 

$$
g(x) := \max_i g_i(x) \le 0
$$

 ：(i) 无 CQ / 无 Slater 点设定（Theorem 3.2）设 Assumptions A–D（弱凸、下有界、次梯度有界与**已知可行初值 $x_0$**）；(ii) 有 CQ 设定（Theorem 3.3）另对每个强凸近端子问题 (2.11) 假设 **$\sigma$-strong MFCQ**（Assumption E）。Lemma 3.5 归纳证明在到达指定驻点证书之前，外层迭代严格保持原问题可行 $g(x_k) \le 0$ ；强凸性与下有界性自动证明子问题可行集直径有界（无需 $X$ 紧致）。

**2. 证明作用与常数依赖**。无罚参数，近端参数 $\hat{\rho} \gt \max(\rho, 1)$ 为常数。无 CQ 时借加权函数

$$
L_k = \gamma_k^0 F_k + \gamma_k G_k, \qquad \gamma_k^0 + \gamma_k = 1
$$

Theorem 3.2 证明当 $\gamma_k^0 = 0$ 时返回点即为式 (2.10) 的精确驻点（精确 FJ 点），当 $\gamma_k^0 \gt 0$ 时由 $1/\gamma_k^0 \ge 1$ 获不依赖乘子界的下降，总次梯度复杂度上界 $O(\epsilon^{-4})$ （无正则常数）。有 $\sigma$-strong MFCQ 时，Lemma 3.4 给出一致乘子界 $B = (M + \hat{\rho} D)/\sigma$ ，内层容差显式依赖 $B$ ，总次梯度复杂度上界为 $O((1 + B)^3 \epsilon^{-4}) = O(\sigma^{-3}\epsilon^{-4})$ 。

**3. 与无 CQ 或复合提升的关系**。凭借可行初值与到达证书前的可行性保持避免收敛到可行域外不可行驻点。输出证书严格区分返回点与邻近见证点（Definitions 2.1–2.4, Eqs. (2.5)–(2.8), Sec. 2, p. 8）：无 CQ 时（Theorem 3.2）**返回点 $x$ 可行，距一个可行 $\epsilon$-FJ 见证点 $x'$ 至多 $\epsilon$ ；见证点 $x'$ 的归一化驻点残差至多 $\epsilon$ ，各互补误差 

$$
\lvert \gamma_i g_i(x') \rvert
$$

 至多 $\epsilon^2$ **；有 $\sigma$-strong MFCQ 时（Theorem 3.3）同样区分两点，**返回点 $x$ 可行，距一个可行 $\epsilon$-KKT 见证点 $x'$ 至多 $\epsilon$ ；见证点 $x'$ 的驻点残差至多 $\epsilon$ ，各互补误差 

$$
\lvert \lambda_i g_i(x') \rvert
$$

 至多 $\epsilon^2$ **。引句（Sec. 1, p. 3）："As a result, one need not worry about the proposed method becoming infeasible and converging to a stationary point outside the feasible region."

---

#### 28. Curtis, O'Neill, Robinson (2024) 与 Berahas et al. (2021) — Stochastic SQP

**1. 条件与作用位置**。两文针对随机光滑目标配确定性非线性等式约束 $c(x) = 0$ （`arXiv:2112.14799v2` 与 `arXiv:2007.10525v1`），均设 **Assumption 1**：在包含全部随机迭代点（Berahas 2021 含试探点）的开凸集 $\mathcal{X}$ 上，Jacobian $J = \nabla c^\top$ 的奇异值一致远离零（Berahas 2021 Sec. 2, p. 4："The assumption that the singular values of $\nabla c^T$ are bounded away from zero is equivalent to the linear independence constraint qualification (LICQ)."），配套矩阵 $H_k$ 仅要求在 Jacobian 零空间 $\ker J_k$ 上一致正定（模量 $\zeta \gt 0$ ，非全空间正定）。两文均将迭代留在 $\mathcal{X}$ 内直接列为假设，且 Berahas 2021 在实验中剔除违反 LICQ 的算例。

**2. 证明作用与常数依赖**。奇异值一致正下界联合零空间正定性保证 KKT 线性系统唯一可解、导出法向步长界 $\kappa_v$ 与 KKT 矩阵逆一致上界 $\kappa_d$ （用于控制随机梯度误差传播）。关于 $\ell_1$ merit 参数正下界：Berahas 2021 的 **Lemma 16** 仅在**确定性部分**证明 $\tau_k$ 最终稳定于正下界 $\tau_{\min} \gt 0$ ；其**随机部分**另将轨迹分为稳定事件 $E_{\tau,\mathrm{small}}$ 与趋零事件 $E_{\tau,0}$ 等多个事件（仅在有界噪声 Proposition 35 等附加条件下证明正下界）。Berahas 2021 仅证渐近收敛，无 $\varepsilon$-复杂度界；Curtis 2024 在确定性下为 $O(\varepsilon^{-2})$ 次 SQP 迭代，随机主结果（Theorem 2 & Corollary 1, p. 25）条件于 Lemma 12 所涉事件 $\mathcal{E}$ ，直接控制的条件期望量为

$$
\mathbb{E}\left[\kappa_H^{-2}\lVert \nabla f(X_{K^*}) + J_{K^*}^\top Y_{K^*}^{\mathrm{true}} \rVert^2 + \lVert c(X_{K^*}) \rVert_1 \mid \mathcal{E}\right]
$$

当 $s_{\max}$ 满足 $O(\log k_{\max})$ 时，以高概率使该量及对应开方后的目标容差（驻点残差期望 $\le \varepsilon$ 且 

$$
\mathbb{E}[\sqrt{\lVert c(X_{K^*}) \rVert_1} \mid \mathcal{E}] \le \varepsilon
$$

 ）成立需 $\tilde{O}(\varepsilon^{-4})$ 次迭代。两文均未追踪对 $\sigma_{\min}(J)$ 的显式幂次。

**3. 与无 CQ 或复合提升的关系**。两文均强依赖 LICQ，未分析秩亏或可行性驻点退化，文中的步长正交分解 

$$
d_k = u_k + v_k
$$

 仅是满行秩下的分析工具，两个分量无需显式计算（Berahas 2021 Sec. 2.2, p. 6："We emphasize that the components $u_k$ and $v_k$ do not need to be computed explicitly for any $k \in \mathbb{N}$. They are merely tools for our analysis."）。

---

#### 29. Birgin et al. (2016) — FTarget Unscaled KKT

**1. 条件与作用位置**。针对 $C^p$ 光滑非凸等式与不等式约束 NLP（`DOI:10.1137/15M1031631`），**有限终止与复杂度定理完全不假设 CQ**。仅在水平集 

$$
L(\epsilon_P^2) = \{x \mid \theta(x) \le \epsilon_P^2\}
$$

 上假设 $f$ 上下有界且梯度有界 $\kappa_\nabla$ ；Phase 2 由光滑目标跟踪函数

$$
\Phi(x, t_k) = \theta(x) + [f(x) - t_k]_+^2
$$

与单调子求解器自动证明保持全部迭代留在 $L(\epsilon_P^2)$ 内。

**2. 证明作用与常数依赖**。无增长罚参数，超参不依赖正则常数或乘子界。配 $p$ 阶模型（单步率 $\alpha = (p + 1)/p$ ）与退化判定阈值函数

$$
\psi(\epsilon_D) = \sigma_1 \epsilon_D^{\sigma_2}, \qquad \sigma_2 \in [1, 2]
$$

Theorem 3.6 给出两阶段总 $p$ 阶导数评估复杂度上界（无正则常数）；当取单容差 

$$
\epsilon_P = \epsilon_D = \epsilon
$$

 时，Phase 2 主导总阶为 $O(\epsilon^{1 - (1 + \sigma_2)(p + 1)/p})$ ：一阶 $p = 1$ 时，$\sigma_2 = 1$ 为 $O(\epsilon^{-3})$ ，$\sigma_2 = 2$ 为 $O(\epsilon^{-5})$ ；二阶 $p = 2$ 时分别为 $O(\epsilon^{-2})$ 与 $O(\epsilon^{-3.5})$ 。

**3. 与无 CQ 或复合提升的关系**。Algorithm 2.1（Sec. 2.1.2）明确区分三类终止输出：(i) **Step T4** 返回 **unscaled $\epsilon$-KKT 点**（残差不除以乘子范数，聚点必为 AKKT 点）；(ii) **Step F2**（Phase 1）在可行性恢复阶段可能趋于真正不可行的违约驻点；(iii) **Step T3**（Phase 2）在近可行带内达到小违约梯度：

$$
\lVert \nabla \theta(z) \rVert \le \sigma_1 \epsilon_D^{\sigma_2}
$$

对于 Step T3 的极限解释，在容差序列满足比值上界 

$$
\omega = \limsup \epsilon_D / \epsilon_P \lt \infty
$$

 及聚点（或可行集紧致）前提下，退化极限点必**违反**对应性质：$\sigma_2 = 1$ 对应违反 $\xi$-一致正线性无关，$\sigma_2 \in (1, 2)$ 对应违反 MFCQ，$\sigma_2 = 2$ 对应 $\theta$ 违反 Łojasiewicz 不等式（等价地，若全体可行点满足相应性质且可行集紧致，则充分大 $j$ 下不会终止于 Step T3，仅可终止于 Step T4 返回 AKKT 点）。引句（Sec. 4 *Discussion*，作者报告 p. 17，期刊 p. 963）："With $\sigma_2 = 2$, we obtain the maximal quality of the algorithmic results in the sense that the FTarget algorithm stops when an approximate KKT point (without scaling) is found or when a very weak property (Łojasiewicz inequality) does not hold in the limit."

---

#### 30. Birgin, Martínez (2020) — Safeguarded PHR ALM

**1. 条件与作用位置**。针对紧盒 $[\ell, u]$ 上光滑等式与不等式约束（`arXiv:1907.02401v1`, *Optim. Methods Softw.* 35(5):885–920, 2020），**全部 6 个复杂度定理完全无 CQ**，且 Theorems 3.5–3.6 放弃罚参数有界假设（亦不假设可行域非空）。全局界作用于紧盒 $[\ell, u]$ ，子问题约束强制保持迭代在紧盒内，初值任意。

**2. 证明作用与常数依赖**。保护框乘子 $(\bar{\lambda}^k, \bar{\mu}^k)$ 的有界性来自算法显式保护框（safeguarding），而式 (5) 更新后的输出乘子 $(\lambda^{k+1}, \mu^{k+1})$ 允许无界，并满足精确梯度恒等式（Sec. 2, p. 4）：

$$
\nabla f(x^k) + \nabla h(x^k)\lambda^{k+1} + \nabla g(x^k)\mu^{k+1} = \nabla \mathcal{L}_{\rho_k}(x^k, \bar{\lambda}^k, \bar{\mu}^k)
$$

紧盒连续性与保护框在 Theorem 3.5（Eq. (28)）中给出最坏罚参数上界 $\rho_{\max}$ 为 $O(\delta_{\mathrm{low}}^{-1})$ 。罚参数有界时外层迭代上界为精度序列达阈值步数 $N(\varepsilon)$ 加 $O(\log(\delta^{-1}))$ （Theorems 3.1–3.2）；无有界假设时，Theorem 3.5（Eq. (27)）给出完整外层迭代上界

$$
K_{\mathrm{out}} \le N(\delta_{\mathrm{low}}, \varepsilon) + \frac{\log(\rho_{\max}/\rho_1)}{\log\gamma}\cdot\frac{\log(\delta/c_{\mathrm{big}})}{\log\tau}
$$

若内层每轮统一成本界为 

$$
c_{\mathrm{inner}} \rho_{\max}^v \varepsilon_{\min,3}^{-q}
$$

 （其中 $\varepsilon_{\min,3}$ 由 Eq. (49) 的容差序列定义），Theorem 3.6 原式给出的总评估上界为该统一内层成本界乘以上述完整外层次数界：

$$
c_{\mathrm{inner}} \rho_{\max}^v \varepsilon_{\min,3}^{-q} \left(N(\delta_{\mathrm{low}}, \varepsilon) + \frac{\log(\rho_{\max}/\rho_1)}{\log\gamma}\cdot\frac{\log(\delta/c_{\mathrm{big}})}{\log\tau}\right)
$$

仅当另行选定并分析具体容差日程后方可进一步化简该式；全式不含正则常数，但显式依赖内层求解器常数、容差日程、保护框与紧盒全局界。

**3. 与无 CQ 或复合提升的关系**。输出二选一：近似 AKKT 点（Eqs. (30)–(32)，输出乘子允许无界）或不可行近似驻点（Eq. (29)）。引句（Sec. 3, p. 10）："In fact, the bound $\rho_{\max}$ on the penalty parameter for the algorithm is defined by (28), which not only grows with $1/\delta_{\mathrm{low}}$, but also depends on global bounds of the problem $c_{\mathrm{lips}}$ and $c_f$."

---

#### 31. Andreani et al. (2008) 与 Andreani, Haeser, Martínez (2011) — AKKT 理论

**1. 条件与作用位置**。**Andreani et al. (2008)**（*SIAM J. Optim.* 18(4):1286–1309）全文未出现 AKKT 术语，仅在 Theorem 4.2 证明前半段（Eqs. (4.9)–(4.11)）于不使用 CPLD 时从保护型 ALM 导出近似 KKT 序列，随后叠加 CPLD 证出可行极限点满足 KKT。**Andreani, Haeser, Martínez (2011)**（*Optimization* 60(5):627–641, Sec. 2, Eqs. (2)–(4)）正式定义光滑规划的序列最优性条件 AKKT($I$) 与 AKKT（取 $I = \emptyset$ ）：存在收敛到可行点 $x^*$ 的序列 $\{x^k\}$ 与（允许无界的）乘子序列使 Lagrange 梯度趋零且非有效不等式乘子为零。

**2. 证明作用与常数依赖**。Andreani et al. (2011) **Theorem 2.1（Sec. 2.1, p. 5）** 经内-外罚收敛引理证明：在 $I$ 满足 Sufficient Interior Property 时，任意局部极小点无需任何 CQ 均满足 AKKT($I$)（取 $I = \emptyset$ 即得经典 AKKT）。引句："Theorem 2.1. Let $x^*$ be a local minimizer of (1) and assume that $I \subset \{1, \ldots, p\}$ satisfies the Sufficient Interior Property. Then, $x^*$ satisfies AKKT($I$)." 该文为最优性条件理论，无复杂度界。

**3. 与无 CQ 或复合提升的关系**。AKKT 成为 Birgin et al. (2016) 与 Birgin & Martínez (2020) 在无 CQ 设定下的输出目标。CPLD 是由相应可行极限证书推出原问题存在有限 KKT 乘子的**充分条件**（Andreani 2008 Theorem 4.2），但 CPLD 既非必要，也不保证任意 AKKT 见证乘子序列有界（例如两个重复等式约束 $x = 0$ 配零目标满足 CPLD，但见证乘子序列 $(k, -k)$ 发散而驻点残差恒为零）；具体算法实际轨迹的乘子界另依其更新式判断。

---

## 无 CQ 的复杂度结果：输出概念与常数依赖（E 组综合）

无 CQ 时，局部极小点未必满足 KKT 条件（Andreani 2011；Lin 2022 Remark 5）。综合本组核查的算法文献（含对照文献 Grapiglia & Yuan 2021, `arXiv:1906.05622`），各篇无 CQ 复杂度分析分别证明了以下五类输出概念及对应上界（不同上界之间的指数差反映的是现有特定算法的分析结果，不能用来证明复杂度下界）：

**1. 现有无 CQ 算法的输出概念分为五类**。

- **scaled KKT 或违约临界点二选一**：残差除以乘子范数 $\|(y, 1)\|_D$ （与 FJ 条件同构），代表为 Cartis et al. (2017) Theorem 2.9 与 Facchinei et al. (2021) Theorem 2。
- **unscaled $\epsilon$-KKT / 近似 AKKT 或违约临界点二选一（含三分支终止）**：残差不除以乘子范数，允许输出乘子随精度无界增长，代表为 Cartis et al. (2011) Theorem 3.2、Birgin et al. (2016) Theorem 3.6（区分 F2、T3、T4 三类终止）与 Birgin & Martínez (2020) Theorems 3.5–3.6。
- **已知可行初值下的近似 KKT 保证**：Grapiglia & Yuan (2021, `arXiv:1906.05622`, Algorithm 1, Theorems 2.7–2.8) 从已知可行初值出发，对达到近似 KKT 的外层迭代次数给出上界——罚参数有界支为对数级外层界，罚参数无界支为 $O(\epsilon^{-2/(\alpha - 1)})$ 外层界（其中 $\alpha \gt 1$ ）。
- **可行 $(\epsilon, \epsilon)$-FJ 点或 weak $\epsilon$-stationary point（依赖已知可行初值）**：借助可行初值与可行性保持（或固定大罚参数）避免可行域外不可行驻点，输出为可行 FJ 证书（Jia & Grimmer 2025 Theorem 3.2，返回点可行且距可行 $\epsilon$-FJ 见证点至多 $\epsilon$ ）或不含互补松弛的 weak $\epsilon$-驻点（Lin et al. 2022 Theorem 4）。
- **无可行性保证的驻点**：同时控制原始与违约平方驻点条件（Shi et al. 2026 Theorem 4），或仅控制平滑罚函数 Moreau 包络驻点（Liu & Xu 2026b Corollary 3.6）。

**2. 各无 CQ 算法的一阶复杂度上界汇总**。下列上界均不含正则常数逆幂，其余固定量依各论文设定而异（除光滑 Lipschitz 常数、梯度/函数值全局界与初值函数差外，部分方法另含内层求解器常数、容差日程或保护框参数）：

- **允许乘子缩放（scaled KKT 二选一）**：Cartis et al. (2017) 目标跟踪法在 Theorem 2.9 三重容差条件下证得 $O(\epsilon_d^{-2})$ FO 评估上界；Facchinei et al. (2021) 证得 $O(\delta^{-4})$ （无可行初值）与 $O(\delta^{-3})$ （可行初值）次外层强凸子问题求解上界。
- **无缩放 unscaled KKT / AKKT（二选一或三分）**：Birgin et al. (2016) 一阶 FTarget（取 $\epsilon_P = \epsilon_D = \epsilon$ ）证得 $O(\epsilon^{-3})$ （$\sigma_2 = 1$ ）至 $O(\epsilon^{-5})$ （$\sigma_2 = 2$ ）FO 评估上界；Cartis et al. (2011) 发表版精确罚在 $\rho_k$ 无界且主迭代有界时证得 $O(\epsilon^{-5})$ FO 评估上界；Birgin & Martínez (2020) safeguarded ALM 的 Theorem 3.6 总评估上界为每轮统一内层代价界 $c_{\mathrm{inner}} \rho_{\max}^v \varepsilon_{\min,3}^{-q}$ 乘以完整外层次数界（含 $N(\delta_{\mathrm{low}}, \varepsilon)$ 、容差日程、保护框与紧盒全局界）。
- **已知可行初值下的近似 KKT 外层界**：Grapiglia & Yuan (2021) Theorems 2.7–2.8 分别证得对数级（罚参数有界）与 $O(\epsilon^{-2/(\alpha - 1)})$ （$\alpha \gt 1$ ，罚参数无界）外层迭代上界。
- **已知可行初值排除域外不可行驻点**：Jia & Grimmer (2025) 弱凸非光滑下证得 $O(\epsilon^{-4})$ 次梯度调用上界（可行 FJ 证书）；Lin et al. (2022) 证得 $\tilde{O}(\varepsilon^{-4})$ 近端梯度步上界（weak $\varepsilon$-驻点）。

**3. 与有 CQ 算法上界的对比**。在有 CQ 文献中，按各自证书与计数单位分列：Zuo et al. (2026a) 在局部非奇异条件 LNSC 下证得 $O(\epsilon^{-2})$ 次 FO 评估（笔记追踪上界含 $\sigma^{-6}$ ）；NR-LALM 在一致 LICQ 下证得确定性 $O(\varepsilon^{-2})$ 次 FO 与线性求解；El Bourkhissi & Necoara (2025a) 在紧集一致 LICQ 下证得 Theorem 3 显式 $\mathcal{O}(\sqrt{\rho}\,\epsilon^{-2})$ 次外层 Jacobian 评估（其中 $\rho = \Omega(\sigma^{-8})$ ）；Xie & Wright (2021) 在紧水平集一致 LICQ 下证得非自适应外层 $O(\epsilon^{\eta - 2})$ 迭代，而非线性 Newton-CG 总迭代笔记追踪上界含 $\sigma^{-12}$ 、HVP 总成本笔记追踪上界含 $\sigma^{-14}$ ；线性等式随机算法 Alacaoglu & Wright (2024) Case (I) 原文显式 SFO 界为 $\tilde{O}(\varepsilon^{-3})$ ，笔记追踪上界在任意初值下为 $\tilde{O}(\delta^{-21/2}\varepsilon^{-3} + \delta^{-11}\varepsilon^{-2})$ 、在可行初值下为 $\tilde{O}(\delta^{-9}\varepsilon^{-3} + \delta^{-10}\varepsilon^{-2})$ （仅限线性情形，不代表一般非线性等式）；随机 SQP（Berahas 2021、Curtis 2024）以 LICQ 保证 KKT 线性系统可解与逆矩阵界 $\kappa_d$ ，未追踪 $\sigma_{\min}(J)$ 的显式幂次。

---

## 复合问题：资格条件、提升约束 LICQ 与乘子界、精确罚的前提（F 组综合）

综合 F 组四个子专题（Q3(a)–Q3(d)）的核查结论，复合优化模型 $\min_x f(x) + h(A(x))$ 具有三项内生结构性质，同时与硬约束精确罚存在明确条件分界。

### 1. 原复合问题的次微分链式法则处处成立（Q3(a)）

当 $f : \mathbb{R}^n \to \mathbb{R}$ 与 $A : \mathbb{R}^n \to \mathbb{R}^m$ 为 $C^1$ 光滑映射，且 $h : \mathbb{R}^m \to \mathbb{R}$ 在全空间 $\mathbb{R}^m$ 取有限值、凸时（此处无需 $h$ 全局 Lipschitz，亦无需对 Jacobian $\nabla A(x)$ 施加满秩或任何 CQ），以下三步在全空间每一点自动成立：

1. 全域有限凸函数 $h$ 在开凸集 $\mathbb{R}^m$ 上严格连续（局部 Lipschitz）（Rockafellar & Wets 1998, Example 9.14, p. 359："A finite convex function $f$ on an open, convex set $O \subset \mathbb{R}^n$ is strictly continuous on $O$."）。
2. 局部 Lipschitz 等价于水平次微分恒为零：$\partial^\infty h(A(x)) = \{0\}$ （Rockafellar & Wets 1998, Theorem 9.13, p. 358）。
3. 链式法则与求和法则资格条件 $\nabla A(x)^\top y = 0, y \in \partial^\infty h(A(x)) \implies y = 0$ 恒真，从而 Fréchet 次微分与极限次微分在全空间每一点重合且精确等于

$$
\partial (f + h \circ A)(x) = \nabla f(x) + \nabla A(x)^\top \partial h(A(x))
$$

（Rockafellar & Wets 1998, Theorem 10.6 & Corollary 10.9, pp. 427–431；Drusvyatskiy & Paquette 2019, Theorem 3.1, p. 512："For the composite function $F$, defined in (3.1), the Fréchet and limiting subdifferentials at any point $x \in \mathbb{R}^d$ coincide and admit the representation $\partial F(x) = \partial g(x) + \nabla c(x)^* \partial h(c(x))$."）。据此，**每个局部极小点必满足一阶必要条件 $0 \in \nabla f(\bar{x}) + \nabla A(\bar{x})^\top \partial h(A(\bar{x}))$ ，且每个驻点都能配上一个提升问题的 KKT 乘子**（注：此性质不保证问题一定存在有限驻点，例如 $f(x) = \arctan x$ 、$A = 0$ 、$h = 0$ 目标下有界却无有限驻点）。当 $h$ 允许取 $+\infty$ 时，Lewis & Wright (2016, Example 4.1) 给出了横截性资格条件失效的例子。

### 2. 提升约束 $A(x) - y = 0$ 的全局 LICQ 与乘子界 $\lVert q \rVert \le L_h$（Q3(b)）

**全局 LICQ 与奇异值下界**。引入辅助变量 $y = A(x) \in \mathbb{R}^m$ 构造等价提升问题 $\min_{x, y} f(x) + h(y)$ s.t. $c(x, y) := A(x) - y = 0$ ，其联合 Jacobian $J = [\nabla A(x), -I]$ 满足

$$
J J^\top = \nabla A(x)\nabla A(x)^\top + I_m \succeq I_m
$$

因此对全空间任意 $(x, y)$ ，联合 Jacobian 处处行满秩（满足全局 LICQ），且其最小行奇异值恒满足 $\sigma_{\min}(J) \ge 1$ ，纯违约梯度不等式 $\lVert J^\top c \rVert \ge \lVert c \rVert$ 在全空间成立，无需对 $\nabla A(x)$ 假设满秩。

**提升 KKT 乘子界**。对提升问题的任意 KKT 点，或关于原始变量 $(x, y)$ 与乘子 $q$ **共同取临界**的增广 Lagrange 临界点（Bolte, Sabach, Teboulle 2018, Proposition 3.1, `arXiv:1801.03013v1` Sec. 3.1, PDF p. 10, Eqs. (3.3)–(3.5)："the three relations (3.3), (3.4) and (3.5) reduce to $0 = \nabla f_0(x) + \nabla F(x)^T y$ and $0 \in \partial h(F(x)) - y$."），由乘子方程得 $A(x) = y$ ，再由关于 $y$ 的一阶条件得 $q \in \partial h(y)$ 。结合 $h$ 全局 $L_h$-Lipschitz 连续（Rockafellar & Wets 1998, Theorem 9.13 式 `9(3)`），立得任意提升 KKT 乘子满足一致界 $\lVert q \rVert \le L_h$ （欧氏范数自对偶）。若在固定乘子 $q$ 下仅对原始变量 $(x, y)$ 精确取驻点求解增广 Lagrange 子问题，关于 $y$ 的一阶条件为 $q + \rho(A(x) - y) \in \partial h(y)$ ，此时相同上界 $L_h$ 作用于 $q + \rho(A(x) - y)$ ；算法每步乘子的界须由其更新式给出。

**与其他分裂算法分析条件的比较**。不同分裂文献控制对偶增量或乘子有界的方式因算法与函数类而异：Li & Pong (2015)、Bolte et al. (2018) 与 Boț & Nguyen (2020) 在其各自非凸非光滑设定中采用 $x$ 块算子满射性或一致正则假设以用原始步长控制对偶增量；Hallak & Teboulle (2023) 采用自适应机制省去 $\nabla F$ 满射性，而在 Assumption 3 中直接假设生成的原始-对偶序列有界；El Bourkhissi & Necoara (2026, *Comput. Optim. Appl.* 93:689–727, Sec. 2, Assumption 1(iv), p. 695) 对两块问题 $F(x) + Gy = 0$ 仅要求线性块 $G$ 行满秩（取 $G = -I$ 自动满足），同时其收敛定理要求对应块函数光滑（Assumption 1(ii)）；线性约束对照文献（Zhang & Luo 2020, 2022）在多面体上借相对内点或全局对偶误差界去除线性矩阵 $A$ 行满秩假设。需注意，$h$ 全局 $L_h$-Lipschitz 本身只界定次梯度范数而不控制相邻次梯度之差（例如 $h(y) = \lvert y \rvert$ 在零点两侧趋近时原始步长趋零而次梯度差仍为 $2$ ）。

### 3. $\ell_1$ 与一般范数精确罚的前提与阈值（Q3(c)）

精确罚函数将硬约束转入复合目标，其四类不同结论（给定局部解的保留、邻域内其他罚极小点的排除、精确子问题解的 KKT 性质、近似解的近可行性）按条件与结论强度分列如下：

**局部极小点结论（三类有出处结果）**：

1. **平静性（calmness）充要判据**：给定约束局部解 $\bar{x}$ 、指定扰动模型与精确罚函数 $P_{\bar{u},\alpha}$ ，$\bar{x}$ 是 $P_{\bar{u},\alpha}$ 的局部极小点（对一切 $\alpha \ge \bar{\alpha}$ ）当且仅当原问题在 $\bar{x}$ 处以模数 $\bar{\alpha}$ 平静（Burke 1991a, *An exact penalization viewpoint of constrained optimization*, *SIAM J. Control Optim.* 29(4):968–998, Theorem 2.1, p. 973；Burke 1991b, *Calmness and exact penalization*, *SIAM J. Control Optim.* 29(2):493–497, Theorem 1.1, p. 494），无需可微性、CQ 或 SOSC，此结果不保证严格局部极小。
2. **严格约束局部解加 MFCQ 的有限阈值与邻域内其他罚极小点的排除**：在光滑 NLP 中，Han & Mangasarian (1979, Theorem 4.4) 证明在严格约束局部解处附加 MFCQ 时，充分大罚权下该点是罚函数的局部极小点（Nocedal & Wright 2006, Theorem 17.3 引 Theorem 12.1；单纯要求「严格局部解且存在 KKT 乘子」不足以保证有限阈值，例如 $\min u^2 - t^2$ s.t. $t^4 = 0$ 在原点为严格局部解且零乘子满足 KKT，但给定任意有限正 $\mu$ ，取满足 $0 \lt t^2 \lt 1/\mu$ 的非零 $t$ ，在 $(0, t)$ 处罚值为 $-t^2 + \mu t^4 \lt 0$ ）。对于邻域内精确罚的其它局部极小点必可行且达相同最优值，Burke (1991a, Corollary 2.3.1, p. 975) 单列**充分条件**：约束系统满足模数 $\kappa_1$ 的度量正则（光滑有限维下等价于 MFCQ）且目标 $\kappa_2$-局部 Lipschitz，并取

$$
\alpha \gt \kappa_1 \kappa_2
$$

（该条件充分非必要，例如 $\min 0$ s.t. $x^2 = 0$ 在原点违反 MFCQ 却对一切 $\mu \gt 0$ 保持唯一局部极小点）。
3. **满足 SOSC 时的乘子范数阈值与严格局部极小保证**：在 Nocedal & Wright (2006, Theorem 17.3) 中，附加 Theorem 12.6 的二阶充分条件（SOSC）且 $\mu \gt \mu^* := \lVert \lambda^* \rVert_\infty$ （一般范数为对偶范数 $\lVert \lambda^* \rVert_D$ ）时，$x^*$ 为 $\phi_1$ 的**严格局部极小点**；Burke (1991a) 进一步给出带基本 CQ（MFCQ）的多乘子 SOSC 阈值 $\alpha \gt \max_{y \in K\text{-}T(\bar{x})} \lVert y \rVert^\circ$ （Theorem 4.6）与不要求基本 CQ 的单乘子 SOSC 阈值 $\alpha \gt \lVert \bar{y} \rVert^\circ$ （Theorem 4.7，均给出二次增长即严格局部极小）。

**驻点与近似驻点对应关系**：

- Nocedal & Wright (2006, Example 17.2) 说明罚权重低于阈值时原解**可能**失去精确罚驻点性质；Theorem 17.4（p. 509）不预设 CQ 失效，而是对任意固定点 $\hat{x}$ 证明：若 $\hat{x}$ 对一切 $\mu \gt \hat{\mu}$ 均为 $\phi_1(\cdot; \mu)$ 的方向驻点，则 $\hat{x}$ 可行时满足 KKT 条件，不可行时必为违约度量的不可行驻点。
- 在算法与子问题层面，无 CQ 时精确罚算法在罚参数发散情形下输出「近似 KKT 或违约度量不可行临界点」二选一，但各自附加不同有界前提：Cartis et al. (2011, Theorems 3.1–3.2) 在 $f$ 全空间下有界且主迭代列 $\{x_k\}$ 有界下证得二选一终止；Diouane, Gollier, Orban (2024, *A nonsmooth exact penalty method for equality-constrained optimization: complexity and implementation*, `arXiv:2410.02188v1`, Sec. 4 p. 7 & Theorem 4.5 p. 9) 在 $f$ 下有界且迭代梯度有界 $\lVert \nabla f(x_k) \rVert \le \kappa_g$ 下证得二选一终止（Sec. 4 同时说明在违反度驻定与范数次梯度条件下，若该点满足 MFCQ 则可推出乘子为零且可行）。
- 在充分正则条件下消除不可行解或得到近可行性的三项具体结果须分列：(i) **Yawen Cui, Qiankun Shi, Xiao Wang, Xiantao Xiao (2025)**（*An Exact Penalty Method for Stochastic Equality-Constrained Optimization*, 2025-11-06 手稿，Appendix A p. 20 起，Theorem A.1 p. 21）在 Assumptions 1.1、5.1（强 LICQ 最小奇异值下界 $\nu$ ）与 (1.2) 下，仅针对指定确定性罚子问题 (A.1) 的**精确极小解**证明当 $\rho \gt M_1 / (1 - \zeta)$ 时 $c(x_k) = 0$ 且为原问题 KKT 点；(ii) **Zuo et al. (2026a, Proposition 2.1, p. 5)** 针对平滑罚模型 `(SP)`，在 $B$-可行集与 Local NSC 及 $\beta \ge (\|\nabla f(x)\| + l_r + 1)/\sigma$ 下证明其 $\epsilon$-驻点（$\epsilon \in (0, 1)$ ）满足近可行界 $\|g(x)\| \lt \nu$ ；(iii) **Zuo et al. (2026a, Proposition 2.2, p. 6)** 针对近端线性化模型，在 $B$-可行集、Local NSC、$\beta \ge 2(\|\nabla f(x^k)\| + l_r + 1)/\sigma$ 且线性化模型位移与子问题驻点误差充分小时证明近似驻点满足近可行界 $\|g(x)\| \lt \nu$ （上述两式结论均为近可行，允许非零残差）。

### 4. 违反度梯度不等式 $\lVert \nabla c(x)^\top c(x) \rVert \ge \delta \lVert c(x) \rVert$ 的出处与别名（Q3(d)）

在本次核实的非线性约束复杂度文献中，**Sahin et al. (2019)**（`arXiv:1906.11357v2`, Theorem 4.1 Eq. (18) 与 Sec. 4 Eq. (21)；无约束最小二乘数学源头为 Polyak 1963，后者全文不可达）于 2019 年显式使用该不等式界住约束违反度。各文献条件与别名按结构区分如下：

- **含次微分距离项的正则条件（`Regularity`）**：Sahin et al. (2019) Theorem 4.1 Eq. (18)（作用于迭代区间 $K$ ）与 Li et al. (2021) Assumption 3 Eq. (15)（作用于全部迭代点）。
- **纯违约平方的 `Polyak-Lojasiewicz (PL) condition`**：仅在非光滑项为零（$g = 0$ ）且可行集非空的特例下，Sahin et al. (2019) Eq. (21)（保留其局部/迭代作用域）按 $\frac{1}{2}\lVert \nabla V \rVert^2 \ge \mu(V - V^*)$ 对应 $\mu = \nu^2$ 。
- **`non-singularity condition`**（等价于带集合指示函数的违约全局指数 $1/2$ KL 不等式）：Lin, Ma, Xu (2022) Assumption 4 v4 Eq. (55) / 期刊版 Eq. (6.3)。
- **`minimum singular value condition`**（充分强形式 $\sigma_{\min}(\nabla c(x)) \ge \sigma$ ）：Xie & Wright (2021) Assumption 2(ii)。
- **`PL condition for the constraint violation`**（局域化至管状邻域 $C_R$ ，将二次罚复杂度上界由无 PL 时的 $\tilde{O}(\varepsilon_0^{-2})$ 乘 $\varepsilon_1^{-2}$ 降至 $\tilde{O}(\varepsilon_0^{-1})$ 乘 $\varepsilon_1^{-2}$ ）：Goyens & Grapiglia（本地手稿日期 2025-12-23；公开 arXiv 首版 `arXiv:2601.02134`, 2026-01-05）Assumption A4 Eq. (4.2) 与 Lemma 4.3。
- **`Polyak-Łojasiewicz constraint qualification (PŁCQ)` 与局部等价条件**：Kanzow & Krüger (2026, `arXiv:2606.25567v1`) Definitions 3.5–3.6；在光滑（局部 Lipschitz）约束函数、相应可行聚点及局部正则前提下，Andreani et al. (2025, Theorems 3.2, 4.1，转引自 Kanzow & Krüger 2026 §3) 证明 PŁCQ 与 `Error Bound constraint qualification (EB)` 及 `Relaxed Quasi-Normality (RQN)` 局部等价。

---

## 对本文定位的用处

本文（Fast LRALM）求解复合优化问题 $\min_x F(x) = f(x) + h(A(x))$ （$f$ 梯度 Lipschitz，$A$ 光滑且 Jacobian $J_A$ 有界、Lipschitz，$h$ 全域有限、凸且全局 $L_h$-Lipschitz）。本文可直接由复合结构主张的是：**对内层映射 $A$ 及其 Jacobian $J_A$ 不另加满秩、正奇异值下界或外部 CQ 假设**，同时分裂提升约束自动提供统一的行奇异值下界 $1$ 与提升证书乘子界 $L_h$ ；算法输出**分裂提升模型的 unscaled $\epsilon$-KKT 证书**（$q \in \partial h(y)$ 、$\lVert \nabla f(x) + J_A(x)^\top q \rVert \le \epsilon$ 且 $\lVert A(x) - y \rVert \le \epsilon$ ）以及迭代乘子界与复杂度，引用本文自身相应复杂度定理（在本文相应复杂度定理的全部假设及参数选择下成立）。以下提供可直接引用的规范表述及与现有文献的精确边界。

### 1. 本文可引用的 CQ 叙述清单

- **可写的论断**：当 $f, A \in C^1$ 且外层函数 $h$ 在全空间有限且凸时，水平次微分满足 $\partial^\infty h(A(x)) = \{0\}$ ，次微分链式法则在全空间每一点精确成立，每个局部极小点满足一阶必要条件，每个驻点都能配上一个提升问题的 KKT 乘子，无需 $h$ 全局 Lipschitz，亦无需对 $J_A(x)$ 施加满秩或 CQ 假设。｜**出处**：Rockafellar & Wets (1998) Theorem 9.13 (p. 358)、Example 9.14 (p. 359)、Theorem 10.6 (p. 427) 与 Corollary 10.9 (p. 430)，引句 "A finite convex function $f$ on an open, convex set $O \subset \mathbb{R}^n$ is strictly continuous on $O$."；Drusvyatskiy & Paquette (2019) Theorem 3.1 (p. 512，在 $h$ 凸且全局 Lipschitz 下)，引句 "For the composite function $F$, defined in (3.1), the Fréchet and limiting subdifferentials at any point $x \in \mathbb{R}^d$ coincide and admit the representation $\partial F(x) = \partial g(x) + \nabla c(x)^* \partial h(c(x))$."。

- **可写的论断**：引入分裂变量 $y = A(x)$ 后，提升约束 $c(x, y) := A(x) - y = 0$ 的联合 Jacobian $J = [J_A(x), -I]$ 满足

$$
J J^\top = J_A(x) J_A(x)^\top + I_m \succeq I_m
$$

联合 Jacobian 处处行满秩（满足全局 LICQ），且其最小行奇异值至少为 $1$ ，纯违约梯度不等式 $\lVert J^\top c \rVert \ge \lVert c \rVert$ 在全空间成立，无需对非线性块 $J_A(x)$ 附加 LICQ 假设。｜**出处**：由上述一行代数恒等式直接证明；相近两块结构对照见 El Bourkhissi & Necoara (2026) Sec. 1 (p. 690) 与 Sec. 2 Assumption 1(iv) (p. 695)，引句 "Moreover, assumption (iv) is equivalent to the matrix $G$ having full row rank."（注：该文算法收敛定理另要求相应块函数光滑）。

- **可写的论断**：若 $h$ 全局 $L_h$-Lipschitz 连续，则任意满足 $q \in \partial h(y)$ 的提升 KKT 点（或关于原始变量与乘子共同取临界的增广 Lagrange 临界点）及提升 $\epsilon$-KKT 证书均自动满足 $\lVert q \rVert \le L_h$ ；在固定乘子 $q$ 下对原始变量精确取驻点求解增广 Lagrange 子问题时，相同上界 $L_h$ 作用于 $q + \rho(A(x) - y)$ ；算法每步迭代乘子的界须由其更新式给出。｜**出处**：Bolte, Sabach, Teboulle (2018) Proposition 3.1 (`arXiv:1801.03013v1` Sec. 3.1, PDF p. 10, Eqs. (3.3)–(3.5))，引句 "the three relations (3.3), (3.4) and (3.5) reduce to $0 = \nabla f_0(x) + \nabla F(x)^T y$ and $0 \in \partial h(F(x)) - y$."；Rockafellar & Wets (1998) Theorem 9.13 式 `9(3)` (p. 358)；线性复合对照见 Liu, Lin, Xu (2026, `arXiv:2307.07605v1`) Lemma 4.2 (p. 24)，由 $\bar{g}$ 的 $l_g$-Lipschitz 性直接界定复合块乘子 $\mathbf{z}_1$ 的范数不超过 $l_g$ 。

- **可写的论断**：一般非凸硬约束优化若不假设任何 CQ，局部极小点未必满足 KKT 条件；现有无 CQ 算法按各自初始化、终止分支、残差定义与计数单位，分别建立了 scaled KKT / FJ、允许乘子无界的近似 AKKT、弱驻点、已知可行初值下的近似 KKT 外层界或「近似 KKT 与违约临界点二选一」等保证及其复杂度上界。｜**出处**：Andreani, Haeser, Martínez (2011) Theorem 2.1 (p. 5)；Cartis, Gould, Toint (2017) Sec. 2.1 (p. 3) 与 Sec. 3 Conclusion，引句 "Thus no constraint qualification will be presumed or required in the definition of our algorithm or in its analysis." 与 "Our new algorithm and analysis reveals a worst-case complexity bound of $O(\epsilon^{-2})$ function and derivative evaluations to find either an approximate (scaled) KKT point or an approximate stationary point of the violation of the constraints."；Birgin et al. (2016) Theorem 3.6 (p. 15) & Sec. 4 (p. 16)；Lin, Ma, Xu (2022) Remark 5 (v4 p. 19)，引句 "Without a CQ, even a global optimal solution is not guaranteed to be a KKT point."；Grapiglia & Yuan (2021, `arXiv:1906.05622`) Theorems 2.7–2.8。

- **可写的论断**：现有求解一般非线性等式或不等式约束的代表性 ALM 与罚函数复杂度分析分别施加了紧集一致 LICQ、全局或局部非奇异（PŁ 型违约梯度）条件或扩展 MFCQ，部分算法参数（如罚阈值或对偶扰动）显式依赖未知正则常数，且多篇文献的原文显式界或本笔记按指定参数追踪所得上界对正则常数倒数呈多项式放大（须按论文分别标明等式或不等式设定及外层/FO/HVP 计数单位，例如 Lu 2022 为光滑不等式约束、Xie & Wright 2021 的外层迭代界与 Newton-CG / HVP 总成本分列）；随机 SQP 代表工作（Berahas et al. 2021、Curtis et al. 2024）以开凸集上一致 LICQ 保证 KKT 系统唯一可解与逆矩阵界 $\kappa_d$ ，未追踪最小奇异值的显式幂次。｜**出处**：Sahin et al. (2019, `arXiv:1906.11357v2`) Theorem 4.1 Eq. (18)；Xie & Wright (2021, `DOI:10.1007/s10915-021-01409-y`) Assumption 2(ii) & Theorem 4；Li et al. (2021, `arXiv:2007.01284v2`) Assumption 3 Eq. (15)；Lin, Ma, Xu (2022, `arXiv:1908.11518v4`) Assumption 4 Eq. (55)；Lu (2022) Assumption 6 Eq. (14)；Alacaoglu & Wright (2024) Assumption (A5)；El Bourkhissi & Necoara (2025a) Assumption 2-(ii)；Liu et al. (2026, NR-LALM) Assumption 2.1(iii)；Zuo et al. (2026a) Assumption 2 & Theorem 3.5；Berahas et al. (2021) Assumption 1；Curtis et al. (2024) Assumption 1。

- **可写的论断**：将硬约束化为 $\ell_1$ 或欧氏范数精确罚时，文献按目标区分四类结果：(i) 给定局部解保留为罚函数局部极小点——平静性充要判据（Burke 1991a Theorem 2.1、1991b Theorem 1.1）、严格约束局部解加 MFCQ 的有限阈值（Han & Mangasarian 1979 Theorem 4.4）及附加 SOSC 的严格局部极小阈值（Nocedal & Wright 2006 Theorem 17.3、Burke 1991a Theorems 4.6–4.7）；(ii) 排除邻域内其他罚极小点——度量正则加局部 Lipschitz 与 $\alpha \gt \kappa_1 \kappa_2$ 的充分条件（Burke 1991a Corollary 2.3.1）；(iii) 指定确定性罚子问题的精确极小解推出原问题可行与 KKT——强 LICQ 与罚阈值作为充分条件（Cui, Shi, Wang, Xiao 2025 Appendix A Theorem A.1）；(iv) 平滑罚模型 `(SP)`（Proposition 2.1）及近端线性化模型在位移与驻点误差充分小时（Proposition 2.2）的近似驻点推出近可行 $\|g(x)\| \lt \nu$ ——$B$-可行集上 Local NSC 与相应罚阈值作为充分条件（Zuo et al. 2026a Propositions 2.1–2.2）。本文原生面向无约束复合结构，无需经历由硬约束转向精确罚时的外部阈值与不可行驻点陷阱。｜**出处**：Burke (1991a) Theorem 2.1 (p. 973)、Corollary 2.3.1 (p. 975) 与 Theorems 4.6–4.7 (pp. 985–986)，引句 "If $\alpha \gt \kappa_1 \kappa_2$, then there is a neighborhood of $\bar{x}$ such that any other local minimum $\hat{x}$ of $P_\alpha(x)$ within this neighborhood is such that $f(\bar{x}) = f(\hat{x})$ and $g(\hat{x}) \in C$."；Burke (1991b) Theorem 1.1 (p. 494)；Nocedal & Wright (2006) Theorem 17.3 (p. 507) & Theorem 17.4 (p. 509)；Han & Mangasarian (1979) Theorem 4.4；Cui, Shi, Wang, Xiao (2025) Appendix A Theorem A.1 (p. 21)；Zuo et al. (2026a) Propositions 2.1–2.2 (pp. 5–6)。

### 2. 本文与各条件化结果及无 CQ 结果的核心区别

**1. 准确界定表 1 中 "CQ-free" 的含义与输出对象**。在一般硬约束非凸 NLP 中，不假设 CQ 会使局部极小点未必满足 KKT 条件，现有无 CQ 算法按各自设定分别给出 scaled KKT / FJ、近似 AKKT、弱驻点、已知可行初值下的近似 KKT 外层界或二选一终止（E 组结论）。在本文（Fast LRALM）的复合问题 $\min_x f(x) + h(A(x))$ 中，"CQ-free" 的精确含义是：**不假设任何外部 CQ，也不对内层光滑映射 $A(x)$ 及其 Jacobian $J_A(x)$ 施加满秩、正奇异值下界或算子满射性等正则假设**。复合结构本身保证：在 $f, A \in C^1$ 且 $h$ 全域有限凸时，次微分链式法则处处成立；分裂提升约束 $A(x) - y = 0$ 的联合 Jacobian 处处行满秩（全局 LICQ），且其最小行奇异值至少为 $1$ ；当 $h$ 全局 $L_h$-Lipschitz 时，任意满足 $q \in \partial h(y)$ 的提升证书乘子自动满足 $\lVert q \rVert \le L_h$ 。在本文相应复杂度定理的全部假设及参数选择下（具体定理编号以本文正文为准，不能由结构恒等式代证），Fast LRALM 输出分裂提升模型的 **unscaled $\epsilon$-KKT 证书**（$q \in \partial h(y)$ 、$\lVert \nabla f(x) + J_A(x)^\top q \rVert \le \epsilon$ 且 $\lVert A(x) - y \rVert \le \epsilon$ ）；讨论中须明确区分提升证书乘子 $q$ 、算法迭代乘子与原复合目标 $F(x)$ 在返回点 $x$ 处的次梯度。

**2. 文献中的外部正则常数在本文提升结构中的精确对应**。

- **外部 LICQ / 最小奇异值下界 $\sigma$**（Xie & Wright 2021、El Bourkhissi & Necoara 2025a、NR-LALM、Curtis 2024）：在本文提升约束 $A(x) - y = 0$ 的联合 Jacobian $J = [J_A(x), -I]$ 上，联合 Jacobian 处处行满秩，且其最小行奇异值至少为 $1$ ，不会随 $J_A(x)$ 奇异或秩亏而趋于 $0$ 。
- **纯平方违约梯度非奇异常数**（对应无非光滑项时的 $\lVert J_c^\top c \rVert \ge \nu \lVert c \rVert$ ）：对提升约束 $c(x, y) = A(x) - y$ ，联合 Jacobian 处处行满秩且最小行奇异值至少为 $1$ ，纯平方违约函数 $\frac{1}{2}\|A(x) - y\|^2$ 关于 $(x, y)$ 的梯度在 $y$ 分量上恰为 $-(A(x) - y)$ ，因此纯违约梯度不等式可统一取常数 $1$ 。同时须注意，Sahin 2019 Eq. (18) 与 Li 2021 Eq. (15) 的右端还含目标非光滑项次微分距离 $\partial h(y)/\beta$ ，不能直接代入常数 $1$ （例如取 $A = 0$ 、$h(y) = y$ 、$c = -y = 1/\beta$ 时该距离为零而 $c \neq 0$ ）；全域凸 $L_h$-Lipschitz 性在该类带次微分条件中引入的是量级为 $O(L_h/\beta)$ 的加性误差，须按具体算法分析核验。
- **由 Slater / MFCQ / Strong Feasibility / LICQ 导出的乘子界**（Lin 2022、Kong 2023、Boob 2023、Ma 2020、Huang 2026、Dahal 2026、Zhu & Li 2026、NR-LALM）：在本文提升 KKT 证书（以及任何满足 $q \in \partial h(y)$ 的乘子）中，乘子范数直接受外层凸函数的已知 Lipschitz 常数 $L_h$ 控制，不再依赖未知或可能随约束退化而发散的外部正则常数；算法每步迭代乘子的界则由本文算法自身更新式与对应定理给出。

**3. 本文与其他复合分裂算法的区别**。在现有分裂算法中，Li & Pong (2015)、Bolte et al. (2018) 与 Boț & Nguyen (2020) 在其设定下对 $x$ 块算子施加满射性或一致正则假设以控制对偶增量；Hallak & Teboulle (2023) 虽省去 $\nabla F$ 满射性，但假设原始-对偶序列有界；El Bourkhissi & Necoara (2026) 虽仅对线性块 $G$ 施加行满秩条件，但其算法收敛定理要求相应块光滑；兼含外部硬等式约束 $\mathbf{A}\mathbf{x} + \mathbf{b} = \mathbf{0}$ 的仿射复合问题中，Liu, Lin, Xu (2026) 的 **IPG 上界分析**虽对单独分裂块自动满足 LICQ 与乘子界 $l_g$ ，但仍需 $\mathbf{A}$ 行满秩（保联合提升 LICQ 与界定外部乘子 $\mathbf{z}_2$ ）以及 $[\bar{\mathbf{A}}; \mathbf{A}]$ 行满秩或 Hoffman 误差界（保内层对偶求解复杂度）。本文面向纯复合结构，对内层映射 Jacobian $J_A(x)$ 不另加秩下界或外部 CQ 假设，同时由分裂结构直接给出统一的行奇异值下界 $1$ 与提升 KKT 证书乘子界 $L_h$ 。

#### 本文未假设的正则性：$A$ 的正则性

**1. 提升结构自动满足的条件与本文未假设的条件**。在本文的复合提升模型 $\min_{x, y} f(x) + h(y)$ s.t. $A(x) - y = 0$ 中，提升约束由 $-I$ 块结构自动在全空间满足 LICQ（联合 Jacobian 处处行满秩，最小行奇异值至少为 $1$ ），且任意满足 $q \in \partial h(y)$ 的提升证书乘子由 $L_h$ 界住（$\lVert q \rVert \le L_h$ ）。本文**没有假设**的是内层映射 $A$ 及其 Jacobian $J_A(x)$ 的正则性——例如要求非线性内层 Jacobian 满足一致最小奇异值正下界

$$
\sigma_{\min}(J_A(x)) \ge \nu \gt 0
$$

或要求线性/非线性 $x$ 块算子满射（surjective，即 $\nabla A(x)\nabla A(x)^\top \succeq \nu^2 I$ ）。

**2. 这类 $A$ 正则性在现有文献证明中承担的功能**。核查读书报告中的代表性文献可见，对约束映射或 $x$ 块算子施加一致 LICQ、满射性或满行秩假设，在证明中主要承担提供对偶曲率、控制对偶增量、导出乘子界与支撑固定罚 Lyapunov 下降四项功能：

- **NR-LALM（Liu et al. 2026, `arXiv:2608.19847v1`）**：在开集 $\mathcal{U}$ 上施加一致 LICQ（Assumption 2.1(iii), Sec. 2.1, p. 4：$\lVert \nabla c(x) u \rVert \ge \sigma \lVert u \rVert$ ），引句："Condition (iii) is uniform LICQ on $\mathcal{U}$ and, in particular, implies $m \le n$." 该条件在证明中同时发挥多项核心作用：(i) 在 **Lemma 2.6（Sec. 2.2, p. 7）** 结合扰动乘子恒等式 Eq. (2.2) 归纳证明乘子一致有界 $\lVert \lambda_k \rVert \le \Lambda$ ，引句："Here $\Lambda$ is an a priori analysis constant, but Lemma 2.6 proves—rather than assumes—that every multiplier up to any iteration for which the iterates remain in the regularity region satisfies this bound."；(ii) 在步长**预解式 Eq. (2.7)（Sec. 2.2, p. 7）** 提供分母对偶曲率项 $\beta + \rho \sigma^2$ 以压制原步长；(iii) 在 **Lemma 2.8 与 Eqs. (2.9)–(2.10)（Sec. 2.3, p. 8）** 导出乘子增量误差界（含 $\sigma^{-2}$ ），使一步记忆 Lyapunov 函数在固定罚参数下吸收对偶上升项并由 **Lemma 2.11（Sec. 2.4, p. 10）** 推出约束违反度界。
- **Li & Pong (2015, *SIAM J. Optim.* 25(4):2434–2460, `arXiv:1407.0753v6`)**：针对非凸复合分裂 $Mx - y = 0$ （外层 $P$ 为一般 proper lsc 函数，未假设凸或全局 Lipschitz），**Assumption 1(i) 与 Remark 1（Sec. 3, arXiv p. 5）** 要求线性 $x$ 块算子 $M$ 满射（$M M^* \succeq \sigma I$ ），引句："Point (i) says $M$ is surjective." 该满射性一方面在 **Sec. 2（arXiv p. 3）** 保证一般非光滑 $P$ 下的次微分链式法则成立，引句："In particular, when $M$ is a surjective linear map, using [29, Exercise 8.8(c)] and [29, Exercise 10.7], we see that $\partial(h + P \circ M)(x) = \nabla h(x) + M^* \partial P(Mx)$ for any $x \in \operatorname{dom}(P \circ M)$."；另一方面在 **Theorem 1（Sec. 3, arXiv p. 6）** 中从 $x$ 块最优性条件反解控制对偶增量：

$$
\lVert z^{t+1} - z^t \rVert^2 \le \sigma^{-1} \lVert M^*(z^{t+1} - z^t) \rVert^2
$$

- **Bolte, Sabach, Teboulle (2018, *Math. Oper. Res.* 43(4):1210–1232, `arXiv:1801.03013v1`)**：针对非线性复合分裂 $F(x) = u$ （外层 $h$ 一般 proper lsc 非凸），**Definition 2.3（Sec. 2.2, arXiv p. 7）与 Assumption B（Sec. 2.3, arXiv p. 8）** 要求 $x$ 块映射 $F$ 在信息域上满足一致正则（`uniform regularity`），引句："We say that $F$ is uniformly regular on $S$ with constant $\gamma \gt 0$ if the following holds: $\lVert \nabla F(x)^T v \rVert \ge \gamma \lVert v \rVert$, $\forall x \in S, v \in \mathbb{R}^m$." 在 **Lemma 4.3（Sec. 4.1, arXiv pp. 13–14）** 中，该一致正则条件连同乘子有界假设（引句："Let $\{z^k\}_{k \in \mathbb{N}}$ be a Lagrangian sequence. Assume that the multiplier sequence $\{y^k\}_{k \in \mathbb{N}}$ is bounded by some $\Lambda \gt 0$."）共同用于经 $x$ 块最优性条件控制相邻对偶增量 $\lVert y^{k+1} - y^k \rVert$ 。Hallak & Teboulle (2023, Sec. 4, p. 2344) 亦直接指明这一点，引句："Likewise, Bolte et al. [6], who study a general nonlinear map $F$, does not overcome this difficulty. Not only is the boundedness of the multiplier sequence assumed, but also the surjectivity of the Jacobian $\nabla F$ is required."
- **Boț & Nguyen (2020, *Math. Oper. Res.* 45(2):682–712)**：针对线性提升 $Ax - z = 0$ 的非凸近端 ADMM，**Assumption 1（Sec. 2, p. 689）** 要求 $x$ 块线性算子 $A$ 满射（$\lambda_{\min}(A A^*) \gt 0$ ），借此从 $x$ 块最优性控制对偶序列与增量；**Remark 2 第 1 项（Sec. 2, p. 689，期刊版）** 明确强调其证明功能，引句："It has been noticed also by other authors (see, for instance, Bolte et al. [9]) that the surjectivity of the linear operator is an assumption that at this moment cannot be omitted when aiming to prove convergence for nonconvex Lagrangian-based algorithms."
- **Liu, Lin, Xu (2026, `arXiv:2307.07605v1`)**：在其 `IPG` 上界分析中，**Assumption 4（Sec. 4, p. 21）** 要求外部硬约束矩阵 $\mathbf{A}$ 行满秩，引句："$f_0$ is $l_f$-Lipschitz continuous; $\bar{g}$ is $l_g$-Lipschitz continuous; $\mathbf{A}$ has a full-row rank. There exists a feasible point $(\bar{\mathbf{x}}, \bar{\mathbf{y}})$ of (SP) such that $\bar{\mathbf{y}}$ is in the relative interior of $\mathbf{dom}(\bar{g})$." 在 **Lemma 4.2（Eq. (4.15), Sec. 4, pp. 24–25）** 中，复合块乘子 $\mathbf{z}_1$ 由 $\bar{g}$ 的 $l_g$-Lipschitz 性直接界住，而 $\mathbf{A}$ 行满秩使 $\mathbf{A}\mathbf{A}^\top$ 非奇异，从而由对偶最优性条件界定外部约束乘子 $\mathbf{z}_2$ ，引句："By Assumption 4, $\mathbf{A}\mathbf{A}^\top$ is non-singular, so the optimality condition of (4.3) implies"；此外 **Assumption 5（Sec. 4, p. 21）与 Theorem 4.3（pp. 30–31）** 进一步要求 $[\bar{\mathbf{A}}; \mathbf{A}]$ 行满秩以给内层对偶问题提供强凸模数（或以 **Assumption 6** 的多面体 Hoffman 误差界替代）。
- **对偶正则化绕开全局 LICQ 的文献对照（Zhu et al. 2026, LSALM, `arXiv:2604.04130v1`）**：在正交约束非光滑优化中，LSALM 在外围紧集 $\mathcal{X}$ 存在秩亏矩阵、不满足全局 LICQ 的情况下，采用对偶 Tikhonov 正则化 $-(\varepsilon / 2)\lVert \bm{Y} \rVert_F^2$ 诱导对偶强凹性与对偶误差界（Lemma 4.3），**Remark 3.7(ii)（Sec. 3, p. 8）** 引句："This perturbation acts as a Tikhonov regularization that analytically induces strong concavity in the dual function allowing us to establish a strict dual error bound and effectively bypass the reliance on the global Linear Independence Constraint Qualification (LICQ)."（注：LSALM 脱去人工对偶截断并恢复原问题可行性仍依赖正交约束在管状邻域上的局部一致 CQ。）

**3. 由此确定的本文定位与待本文定理支撑的推断**。综合上述文献证据，本文表 1 中 **"CQ-free"** 的准确含义是：**既不假设任何外部约束规范（CQ），也不假设内层映射 $A$ 及其 Jacobian $J_A$ 的正则性（如一致正奇异值下界或 $x$ 块算子满射）**。在此边界下，以下两项关于本文内部机制的定位判断属于本笔记的推断，需由本文正文相应定理严格支撑：

- 推断：提升约束 $A(x) - y = 0$ 的全局 LICQ 常数 $1$ 仅作用于联合变量 $(x, y)$ ，不提供对偶曲率，也不自动控制相邻对偶增量，因为外层函数 $h$ 非光滑（例如 $h(y) = \lvert y \rvert$ 在零点两侧趋近时原始步长趋零而次梯度差仍为 $2$ ），无法像光滑情形那样仅凭 $y$ 块最优性条件反解出对偶步长差；关于这一结构限制下 $y$ 块更新与对偶变量演化之间的关系，须由本文 Fast LRALM 的原始-对偶步长联系引理与对偶误差界分析（具体定理/引理编号待本文正文补齐）支撑。
- 推断：上述文献中由内层映射 $A$（或其 Jacobian $J_A$ ）正则性换来的对偶增量控制与对偶曲率，在本文 Fast LRALM 中由对偶正则化承担；关于对偶正则化在无 $J_A$ 秩下界条件下建立势函数下降、控制迭代乘子有界性并最终以指定复杂度输出分裂提升模型 unscaled $\epsilon$-KKT 证书的完整证明，须由本文 Fast LRALM 的 Lyapunov 下降引理与主收敛/复杂度定理（具体定理编号待本文正文补齐）支撑。

---

## 核对记录（Claude，2026-11-28）

**流程**。调研指令经 Gemini Carbon 与 Neon 审阅后定稿；Neon 与 Carbon 分 7 组读全文；Neon 执笔；Codex（`gpt-6.2-astra`）针对文案对辩两轮；Claude 逐条核对引句。过程文件（指令、读书报告、两轮意见与回应）存放在会话共享笔记目录的 `cq-gemini/` 下。

**引句核对**。定稿共 65 条英文引句，其中 2 条几乎全由公式构成，无法做文本比对；其余 63 条全部找到原文。核对分两步：先用脚本比对 arXiv HTML 原文和本地 Zotero PDF，匹配 47 条；剩余 16 条（去重后 13 条，来自期刊版、扫描版或作者报告）由 Codex 联网逐字核对，均找到原文，其中 3 条据原文作了修正：
- Lu (2022) 引句：页码 p. 7 更正为 p. 6（`arXiv:2207.05650v2`）。
- Birgin et al. (2016) 引句：「Lojasiewicz」更正为「Łojasiewicz」；位置更正为 Sec. 4 *Discussion*，作者报告 p. 17，期刊 p. 963。
- Boț & Nguyen (2020)：编号更正为 Remark 2 第 1 项。所引英文与期刊版逐字一致；作者稿 p. 8 此处写作 "which"，引用编号为 [11]。

**Codex 第二轮的剩余分歧**。以下几项按裁定只作为「笔记追踪上界」，不进主表：El Bourkhissi–Necoara 2025a 的 $\sigma^{-8}$ 与 $\sigma^{-10}$，NR-LALM 的 $\sigma^{-27/2}$，Alacaoglu–Wright 线性情形的混合界。Stoc-iALM 只记录「已有勘误」，不断定勘误修正的就是 v1 式 (8)。

**定稿可确立的结论**。第一，提升约束 $A(x)-y=0$ 的联合 Jacobian 处处行满秩，最小行奇异值可统一取 1。第二，满足 $q \in \partial h(y)$ 的证书乘子有 $\lVert q \rVert \le L_h$。无 CQ 结果与各正则常数结果之间的比较，以各自定理的假设、输出点和计数单位为准；不同上界之间的指数差，不能当作复杂度下界。

**公式**。有 7 个行内公式位于表格或列表内，含两个及以上下划线。它们无法改成独立公式块，所以保留原样。

**对本文稿件的一处发现（未修改 `.tex`）**。`overleaf/sections/Introduction.tex` 第 11 行写 $h\colon\mathbb{R}^m\to\mathbb{R}\cup\{+\infty\}$ proper closed convex，而 `overleaf/sections/Preliminaries.tex` 中 Assumption 2 要求 $h\colon\mathbb{R}^m\to\mathbb{R}$ 凸且 $L_h$-Lipschitz。本笔记中「链式法则处处成立、乘子以 $L_h$ 为界」依赖 $h$ 有限值，所以引言的问题陈述须与 Assumption 2 一致。
