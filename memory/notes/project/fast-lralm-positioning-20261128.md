# Fast LRALM 定位与卖点口径（2026-11-28 讨论定稿）

**已于 2026-11-29 并入 `core/定位.md`，以那里为准；本文件留档。**

来源：从 alm-reg-survey 分出的讨论（会话名 `1128 | intro | 逻辑 | fast-lralm-positioning`，尚未导出；`memory/dialogue/20261128-intro-文献-claude-alm-regularization-survey.md` 是调研会话的导出，不含定位讨论）。

## 结论

本文只卖自己定理直接给出的两点；NC-C minimax 的 $\epsilon^{-5/2}$ 只作阶的参照。

1. **常数罚的答案**：$\mathcal{C}_\theta$ 在常数罚下有紧复杂度 $\Theta(\epsilon^{-4})$ 与 $\Theta(\epsilon^{-3})$。
2. **Fast**：Fast LRALM 用单循环、常数罚达到 $O(\epsilon^{-5/2})$，越过 $\mathcal{C}_\theta$ 的 $\Theta(\epsilon^{-3})$ 基线。

## 不作卖点的三处（问题类或形式自带的便利）

- **与一般 NC-C minimax 比较**：两类互不包含。他们的类允许关于 $y$ 非线性的耦合，下界针对更大的类。修正：PZL26 的 $g_3$ 在 $K=1$ 时关于 $y$ 线性、对偶域为紧半球，属于 (P)（$h$ 取支撑函数）；该下界能否完整迁移到 (P) 仍待自证，见 `novelty-eps52-20261128.md`。(P) 经共轭改写后，只有当 $h^*$ 在其紧定义域上光滑时才落入他们的类。只写「阶相同」，不写「最优于 (P)」，也不写「覆盖他们覆盖不了的情形」。
- **无需 $\mathcal{A}$ 的正则性**：$h$ 有限且 $L_h$-Lipschitz，乘子自动满足 $\lVert q\rVert\le L_h$，提升约束自动满足 LICQ；ALM 文献需要 CQ 是因为 $h$ 取示性函数（硬约束）。只在问题设定处陈述一次，不进卖点句。相关工作中可平铺提及 Li–Pong 2015、Bolte–Sabach–Teboulle 2018 等在有限 $h$ 下仍假设 $J_A$ 满射。
- **不用对偶投影（projection-free）**：由 Moreau 恒等式，计算 $\mathrm{prox}_{h/\rho}$ 等价于处理共轭项的近端映射（当 $h$ 取紧集支撑函数时本身就是对偶投影）；次梯度有界性 $\lVert \mathbf{q}\rVert\le L_h$ 由问题类自带。$\mathcal{D}_\rho$ 的无约束乘子形式带来的是分析上的有界性代价，不能写成算法卖点。

## Fast LRALM 的核心机理与分析难点（2026-11-28 补充定稿）

- **$\mathcal{D}_\rho$ 与常数罚的配合（为何能直接用 NAG）**：由 `eq:dual-smoothing`，$\mathcal{D}_\rho$ 是 Lagrangian 在对偶变量上的 Moreau 光滑化，对偶变量 $\boldsymbol{\lambda}\in\mathbb{R}^m$ 无约束且梯度 $(1/\rho)$-Lipschitz。加入对偶正则后，$\mathcal{P}_s$ 的对偶块光滑且强凹，可直接应用 Nesterov 加速梯度（NAG）外推；同时常数罚保持原始光滑模有界，使 $\epsilon^{-1}$ 放缩只进入对偶条件数，从而放宽 $\mathcal{C}_\theta$ 对原始中心移动的限制（$\alpha$ 从 $\mathcal{O}(\epsilon)$ 提升至 $\Theta(\epsilon^{1/2})$）。
- **主分析难点（NAG 外推下的乘子有界性）**：同一个无约束性质在引入 NAG 外推（$1+\omega \gt 1$，且 $s=\Theta(\epsilon^{-1})$ 时 $\omega\to 1$）后破坏了 $\mathcal{C}_\theta$ 的凸组合压缩性；而对偶正则给 KKT 残差引入 $\lVert\boldsymbol{\lambda}\rVert/s$ 偏差，必须证明与 $\epsilon$ 无关的一致界才能在 $s=\Theta(\epsilon^{-1})$ 下得到 $\mathcal{O}(\epsilon^{-5/2})$。借助问题类给出的 $\lVert\mathbf{q}\rVert\le L_h$ 与 Khlebnikov 型二次 Lyapunov 函数，Nesterov 外推系数恰好抵消与 $s$ 有关的项，由常数罚提供的稳定裕度 $\tau/\rho$ 保证一致界 $\lVert\boldsymbol{\lambda}^k\rVert \le 6\sqrt{\rho/\tau}\,L_h$（将 $\mathbf{q}$ 的有界性传递给外推后的 $\boldsymbol{\lambda}$）。
- **次分析难点（非单调性与原始漂移）**：NAG 外推破坏对偶最优间隙的单调下降并在外推点引发原始目标漂移，通过基于 NAG 式分析构建的 Lyapunov 函数（含 estimate sequence 距离项）与乘子增量项一并吸收。

## 英文措辞

贡献句：

> With a constant penalty, $\mathcal{C}_\theta$ admits the tight complexities $\Theta(\epsilon^{-4})$ and $\Theta(\epsilon^{-3})$. Fast LRALM goes beyond the $\Theta(\epsilon^{-3})$ barrier of $\mathcal{C}_\theta$ and attains $\mathcal{O}(\epsilon^{-5/2})$ in a single loop with a constant penalty. This order coincides with the optimal order for game stationarity in smooth NC-C minimax optimization [PZL26, ZXS26].

问题设定：

> Since $h$ is finite and $L_h$-Lipschitz, every multiplier satisfies $\lVert q\rVert\le L_h$, so no constraint qualification is required.

## 「first」的用法（查新已完成，可以保留 first）

带全四个限定词（ALM-based、single-loop、constant penalty、Problem (P)）：

> To the best of our knowledge, Fast LRALM is the first ALM-based single-loop method with a constant penalty that attains $\mathcal{O}(\epsilon^{-5/2})$ for Problem (P).

各限定词排除：MC-EGM（单循环 $\epsilon^{-5/2}$，紧对偶域+投影）；Li et al. 2021、Kong et al. 2023（双循环、递增罚 $\tilde{O}(\epsilon^{-5/2})$）；Kim 等 proximal-perturbed Lagrangian（等式约束、需正则性）。正文对 "ALM-based" 只作中性界定（作用于 $\mathcal{D}_\rho$ / $\mathcal{P}_s$ 的无约束乘子更新），不将「无投影 / projection-free」写成卖点；无约束乘子带来的有界性困难归入分析难点。

**single-loop 这一限定不可省**：在 (P) 上、度量等价于本文 $\epsilon$-KKT 时，多循环方法已达到 $O(\epsilon^{-5/2})$。
- Kong–Monteiro 2021（`kong2021accelerated`，已在 bib，目前只在 `Acceleration.tex` 引用）：AIPP-S 为 $O(\rho_x^{-2}\rho_y^{-1/2})$；对 (P) 而言，它的 dual 端 oracle 就是 $\mathrm{prox}_{h^*}$。它要求 $h^*$ 在紧集 $\mathrm{dom}\,h^*$ 上连续，多面体 $h$ 与范数满足。
- Ke–Mei–Zhang arXiv:2609.25752：$O(\epsilon^{-5/2})$，无 log 因子，多循环，另需问题有最优解。
- Moreau 光滑化加 AIPP，取 $\nu=\epsilon/L_h$：双循环 $O(\epsilon^{-5/2})$，推导很直接。
因此不能写「$\epsilon^{-5/2}$ 对 (P) 是新阶」或「改进最好已知阶」；可以写「在单循环中达到多循环方法的最好已知阶」。在 (A1)–(A4) 下，没有找到快于 $\epsilon^{-5/2}$ 的一阶方法：更快的结果都需要线性 $A$、一致 LICQ、分片线性 $h$ 加严格互补，或假设对偶迭代有界。下界方面，Codex 给出把 PZL26 的 $K=1$ 实例归约到 (P) 的论证（Claude 已核实结构部分，oracle 模拟部分未核）。若补成本文的命题，$O(\epsilon^{-5/2})$ 就是 (P) 上与维数无关的阶最优；在此之前只写 best known（老大定：不加 dimension-independent 限定）。核查细节见 `novelty-eps52-20261128.md`。

更稳备选：

> Fast LRALM is, to our knowledge, the first method within the linearized ALM framework with a constant penalty to go beyond $\mathcal{O}(\epsilon^{-3})$.

查新结果（Gemini 报告，Claude 未逐条核对）：Zhu–Li arXiv:2607.08954 处理复合不等式约束，需要局部 MFCQ、紧集 $X$、对偶投影，外层 $O(\epsilon^{-3})$；Huang–Zhang–Alacaoglu arXiv:2504.07607 处理线性约束下的随机问题，$O(\epsilon^{-4})$，STORM 版本为 $O(\epsilon^{-3})$。两篇都不反驳 first，Codex 独立核对的结论相同。Codex 反对写「first single-loop $\epsilon^{-5/2}$ method」，必须保留 ALM-based 限定，因为 MC-EGM 已有单循环 $\epsilon^{-5/2}$。

## 引言措辞（11-28 老大定）

- 引言 Q1 前写 "we introduce the regularized augmented Lagrangian"，不称 novel（11-29 磁盘定稿，见 `intro-handoff-20261129.md`）。
