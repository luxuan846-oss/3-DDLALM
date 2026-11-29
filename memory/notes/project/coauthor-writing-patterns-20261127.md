# 合作者写作习惯综合与对 Fast LRALM 稿件的可用做法

> 来源与核对：8 篇论文全文 txt 在 `memory/literature/coauthors/{deng,hu}/`；Gemini 4 Neon (XHigh) 逐篇精读，Gemini 4 Carbon (High) 两轮核对引句、行号、编号与结论（逐篇记录在 `memory/notes/project/coauthor-extract/`）。`2303.05410` 的 [d-1] 两轮未过，已剔除。`2404.05121` 与 `2510.18617` 为两人合著。
>
> 2026-11-29 引言口径已更新，第 5 节与之冲突处以 `overleaf/sections/Introduction.tex` 磁盘版本为准：罚参数一律写 constant penalty；(Q1) 现为 "With a constant penalty rho, can a linearized ALM attain O(eps^{-3}) without growing s, and can growing s alone go beyond O(eps^{-3})?"，保留 $s$；引言保留限定后的 "the first ALM-based single-loop method with a constant penalty"；「eps-dependent dual regularization」只归给 xu2026rada。详见 `side-session-notes/local_10b1cc25-c132-49d8-86d0-c77f67d58bca/handoff-intro-5edits.md`。

## 1. 精华总结

邓康康与胡江在近年的五篇优化复杂度论文中，均在 Section 1 依托学界已有的公开问题或明确结构缺口立题，并把参数阈值细节留待分析节、把方法对照集中于引言对比表；其中 `2608.19847`、`2510.18617`、`2404.05121` 与 `2610.07750` 将核心问题置于相关工作小节之前，而 `2510.22065` 的 Section 1 未设相关工作小节，先在第 3–4 段评述相关文献再于第 4 段末尾提出问句（`2510.22065.txt` lines 85–102）。 两人的主要分流在于：胡江参与的复杂度论文均用直接问句立题（其中 `2404.05121` 与 `2610.07750` 紧接肯定回答，`2510.22065` 与 `2510.18617` 则分别转入贡献引导句或动机句），惯用附带限定范围的首次性宣称，并在 `2404.05121`、`2510.18617`、`2510.22065` 中高频使用式后序数 `where` 从句（胡江与邓康康最早的合著稿 `2303.05410` 全文（lines 1–1616，含 Section 5 lines 567–794 的证明）未使用式后序数 `where` 从句）；邓康康独立主导稿件倾向于陈述式间接问句与克制的客观对照，而两人 2026 年最新稿件在公式前置依据、无 `Step 1 / Step 2` 编号标题与结果导向证明收尾上高度趋同。针对当前 Fast LRALM 稿件，引言宜将 `(Q1)` 与 `(Q2)` 合并并前移至相关工作之前以脱离内部记号依赖，同时用下界必要性与对偶强凹加速的结构不对称回应卢照松的参数质疑，并把邓康康的“主问题到对偶问题”框架升级为通往 $O(\epsilon^{-5/2})$ 加速的因果桥梁。

## 2. 邓康康 (Kangkang Deng)

本组包含四篇论文：`2608.19847`、`2510.16827`、`1911.09900` 与 `2510.18617`。其中 **`2510.18617` 由邓康康与胡江合著**（另有置于第 3 节胡江名下的 **`2404.05121` 同样由邓康康与胡江合著**，`2303.05410` 亦由胡江与邓康康分列第一、二作者）。

- **`2608.19847`**（*A Fixed-Penalty Linearized Augmented Lagrangian Method with Classical Multiplier Updates*，Liu–Deng–Wang–Wen）：针对光滑非凸非线性等式约束优化提出固定罚参数线性化 ALM（NR-LALM），在局部光滑性与一致 LICQ 下以固定且与精度无关的参数获得 $O(\epsilon^{-2})$ 确定性复杂度，并延展至随机设定与二阶校正。全文风格最克制凝练，引言借文献公开问题用陈述式间接问句立题，贡献零优先权修辞，证明以公式前置依据与结果导向收尾为主（Lemma 2.7 与 Proposition 4.1 证明在展示不等式后使用 `where the last inequality ...` 补注依据，见 txt 第 412 行 `"where the last inequality follows from (2.4)."` 与第 1139 行 `"where the last inequality uses 3(1 − ϑ2 ) ≥ 1 and 3(1 − ϑ2 ) ≥ (3/8)(2 + ϑ)."`；Proposition 2.4 证明以 `completes the proof` 收尾，见 txt 第 318–319 行）。
- **`2510.16827`**（*The Augmented Lagrangian Methods: Overview and Recent Advances*，Deng–Wang–Zhu–Zhang–Wen）：ALM 领域综述论文，借助 Moreau envelope 统一阐释增广拉格朗日函数构造，覆盖凸与非凸情形的强对偶、全局收敛、局部收敛与复杂度进展。引言末段以两问清单导览全篇，第 2.1.6 节与第 9 节明确指出非凸情形罚参数趋于无穷导致子问题数值困难，并将非凸固定罚参数收敛分析列为开放方向。
- **`1911.09900`**（*An inexact augmented Lagrangian method for nonsmooth optimization on Riemannian manifold*，Deng–Peng）：早期流形非光滑复合优化论文，提出基于可分离重构与 Moreau envelope 光滑化的流形不精确 ALM（MIALM），仅建立渐近收敛而未分析迭代复杂度。引言全程采用陈述句，Section 1 仍综述光滑流形优化方法与欧氏非光滑复合 ALM 文献（txt 第 29–39、88–90 行），仅将非光滑流形优化相关工作外移至独立 Section 2（txt 第 99–100 行 `"Some related works on nonsmooth manifold optimization problem are summarized in Section 2"`），全文无方法对比表，全篇 5 处证明中仅收敛主定理 Theorems 5.1–5.3 按罚参数有界与无界两种情形自然分段推进（Lemma 3.3 证明见 txt 第 423–456 行、Lemma 5.1 证明见 txt 第 850–885 行，均不分情形）。
- **`2510.18617`**（*Adaptive Riemannian ADMM for Nonsmooth Optimization: Optimal Complexity without Smoothing*，Deng–Jin–Hu–Wang，**邓康康与胡江合著**）：针对紧流形非光滑复合优化提出免平滑自适应 Riemannian ADMM（ARADMM），通过迭代相关步长与罚参数的动态协调取得 $O(\epsilon^{-3})$ 复杂度。该合著稿兼具胡江的直接问句立题、强断言贡献措辞与多步序数 `where` 从句习惯，以及两人共有的引言对比表与无编号步骤证明结构。

### (a) 中心问题提出与参数依赖处理

- 借文献已提出的公开问题作锚点，在 Section 1 首段末尾（Section 1.1 之前）以陈述式间接问句引出核心研究问题。
  - 论文与位置：`2608.19847`，Section 1（引言首段末尾，Section 1.1 之前），txt 第 67 行。
  - 原文引句：`"Alacaoglu and Wright [1] asked whether deterministic ALM for nonlinearly constrained nonconvex problems can attain the best-known O(ε−3 ) complexity with a fixed, accuracy-independent penalty and large dual steps. We ask whether this perturbation can be controlled without assumed multiplier or trajectory bounds while retaining complexity guarantees in the deterministic and stochastic settings."`
- 早期算法稿不设疑问句，而在 Section 1 第 2 段首句直接以陈述句声明研究问题模型，随后交代核心算法重构思路。
  - 论文与位置：`1911.09900`，Section 1（第 2 段，Eq. (1.1) 前），txt 第 40 行。
  - 原文引句：`"In this paper, we consider a nonsmooth nonconvex Riemannian manifold optimization problem as follows"`
- 与胡江合著的 `2510.18617` 在 Section 1 末尾（相关工作小节 `1.1 Related works` 之前）采用独立排版的直接问句立题并引出动机句与贡献列表；综述稿 `2510.16827` 全文无相关工作小节，在 Section 1 末段以两问清单集中立题并展开章节安排，其后紧接 `1.1 Notation`。
  - 论文与位置：`2510.18617`（邓康康与胡江合著），Section 1（第 5 段，Subsection 1.1 之前，式 (1)），txt 第 102–106 行；`2510.16827` Section 1 末段两问清单与章节导览见 txt 第 234–250 行，后接 txt 第 253 行 `"1.1    Notation"`。
  - 原文引句：`"A fundamental question arises: Can we establish convergence of Riemannian ADMM for the original nonsmooth problem (1), without relying on smoothing? This question motivates our study."`
- 引言对参数仅作正面定性说明（固定且与精度无关，或自适应动态更新），而把罚参数趋于无穷引起的子问题数值困难、充分分析条件与参数常数阈值后置到分析节说明。
  - 论文与位置：`2510.16827`，Section 2.1.6（Theorem 2.10 之后），txt 第 691 行（另见 `2608.19847` Section 1.1 Contribution 2，txt 第 94 行；`2510.18617` Section 3.2 式 (22) 后，txt 第 508 行）。
  - 原文引句：`"For convex problems, strong duality holds regardless of the choice of ρ ≥ 0, while for nonconvex problems, as demonstrated in the proof of Theorem 2.10, the penalty parameter ρ must be driven to infinity to ensure this property. This directly relates why most augmented Lagrangian methods, surveyed in latter sections, require the penalty parameter ρ → +∞, leading to an infinite sequence of subproblems with increasing numerical difficulties."`
- 四篇论文的引言与正文均未出现回应“仅以另一依赖 $\epsilon$ 的参数替代原罚参数”类质疑的话术（`2608.19847`、`2510.16827`、`1911.09900`、`2510.18617` 摘录均明确记为未见）。

### (b) 已有工作比较与贡献陈述

- 邓康康独立主导的三篇稿件（`2608.19847`、`2510.16827`、`1911.09900`）全程不使用 `to the best of our knowledge` 或首次性宣称；其中仅 `2608.19847` 设有编号贡献条目并以限定框架下的客观陈述交代自身算法复杂度与理论机制，`2510.16827`（Section 1，txt 第 191–250 行）与 `1911.09900`（Section 1，txt 第 84–98 行，单段散文陈述渐近收敛、未建立复杂度）均以连续散文概述工作。
  - 论文与位置：`2608.19847`，Section 1.1（Contribution 1），txt 第 88 行。
  - 原文引句：`"We give an affirmative answer, within the linearized augmented Lagrangian framework, to the open question raised by Alacaoglu and Wright [1] concerning a fixed, accuracy-independent penalty and large dual steps. For smooth nonconvex problems with nonlinear equality constraints, deterministic NR-LALM retains the classical multiplier update and finds an ε-approximate Karush–Kuhn–Tucker (KKT) pair in O(ε−2 ) iterations and first-order oracle calls."`
- 与胡江合著的 `2510.18617` 在摘要与贡献条目中使用 `for the first time`、`novel`、`optimal` 与 `entirely avoiding` 等强断言措辞，凸显免平滑下匹配最优阶数。
  - 论文与位置：`2510.18617`（邓康康与胡江合著），Section 1（第 5 段，贡献列表第 2 条），txt 第 116 行。
  - 原文引句：`"Through careful and adaptive coordination of the stepsize and penalty parameter, we establish an optimal iteration complexity of order O(ϵ−3 ) for finding an ϵ-approximate KKT point. This matches the best-known complexity achieved by smoothing-based Euclidean and Riemannian ADMM methods, while entirely avoiding the need for smoothing."`
- 相关工作评述先正面肯定既有工作的奠基价值或归类主流路线，再用转折句或单点锁定最相近基线指明机制差异。
  - 论文与位置：`2510.16827`，Section 1（第 2 段），txt 第 175 行（同类单点对比最相近基线见 `2608.19847` Section 1.2 第 1 段，txt 第 116 行）。
  - 原文引句：`"While these contributions are foundational, most existing surveys focus on specific problem classes or classical constrained optimization settings."`
- 本组两篇近年复杂度论文（`2510.18617` 与 `2608.19847`）均在相关工作末尾附方法对比表；其中 `2510.18617` 在表旁正文交代了排除不可直接比较文献的具体原因，`2608.19847` 的 Section 1.2 与 Table 1.1 仅说明记号约定，未交代排除文献的原因。
  - 论文与位置：`2510.18617`（邓康康与胡江合著），Section 1.1（第 3 段，对应 Table 1），txt 第 168–171 行；`2608.19847` Section 1.2 与 Table 1.1 见 txt 第 128–133 行（`"Table 1.1 summarizes the differences; \tilde{O} hides logarithmic factors, D and S denote deterministic and stochastic settings, CG denotes conjugate gradient, and stochastic bounds are in expectation. Table 1.1: Comparison with representative methods."`，txt 第 115–160 行全节无排除理由）。
  - 原文引句：`"In Table 1, we summarize our complexity results and several existing Riemannian ADMM methods to produce an ϵ-stationary point. We do not list the algorithm in [53] since the subproblem is difficult and requires a strong assumption on the problem: the last block variable cannot appear in the nonsmooth objective."`

### (c) 分析章节对已有技术的复用与自身差异交代

- 复用经典定理、标准假设或算法顺序时，在命题前后或标题括号中用 `draws heavily from`、`impose standard ... conditions`、`follows from` 等中性表达声明出处，并顺带点出本文问题设定引起的局部变化。
  - 论文与位置：`2510.16827`，Section 4.1（Proposition 4.2 之后，式 (4.7)–(4.10)），txt 第 2154 行（同类复用声明见 `2608.19847` Section 3 Assumption 3.1 前，txt 第 647 行；`1911.09900` Section 3.2 Lemma 3.2，txt 第 388 行；`2510.18617` Section 3.2，txt 第 352 行）。
  - 原文引句：`"The proposition mentioned above draws heavily from [189, Theorem 4]. We can observe that the expressions (4.7)-(4.10) are slightly different from those presented in [189, Theorem 4 (4.13) & (4.14)] since we consider the convex composite problem."`
- 交代本文分析差异时，紧邻具体障碍公式直接指明既有论证为何失效（如两步乘子耦合、二次扰动、变切空间或非凸缺失对偶性），再直接引出本文新增构造。
  - 论文与位置：`2608.19847`，Section 2.4（式 (2.17) 之前），txt 第 559 行（同类差异说明见 `2608.19847` Section 2.2 式 (2.3) 后，txt 第 259 行；`2510.18617` Section 3.1，txt 第 280、294 行；`2510.16827` Section 5.2 第 1 段，txt 第 2592 行）。
  - 原文引句：`"The KL analysis must account for the two-step multiplier bound in Lemma 2.8, which couples pk and pk−1 . To accommodate this dependence, we retain the preceding primal step in a lifted state and define the following Lyapunov function:"`
- 后续推广或变体复用前文主框架时，给出常数替换规则后一句声明直接套用前节估计，不重复展开同类推导。
  - 论文与位置：`2608.19847`，Section 4（Corollary 4.2 证明），txt 第 1208 行。
  - 原文引句：`"Applying the deterministic estimates of Section 2 with these constants proves (i). For the stochastic method, replacing L2s by L2s (χcor )2 in the SPIDER estimate and using the corrected constants gives the coupling, residual, and restart bounds of Section 3, proving (ii)."`

### (d) 证明风格

- 引理或定理陈述前配 1–2 句短过渡句，点明前一步结论的条件缺口与当前命题作用，并在命题之前预先标明附录证明位置。
  - 论文与位置：`2608.19847`，Section 2.3（Theorem 2.10 之前），txt 第 467 行（证明位置前置见 `2510.16827` Section 2.2.3 Proposition 2.16 之前，txt 第 1064 行）。
  - 原文引句：`"The Lyapunov inequality above is conditional on the iterates remaining in the regularity region. The following result uses Assumption 2.5 to verify this condition for every iteration."`
- 证明首句省略铺垫，直接以设元、前提调用或先给出平凡方向不等式切入推导（如 `2510.16827` Appendix A.1 Proof A.2 首句先由 min-max 不等式给出平凡方向 `(A.4)`，第二句才规约为反向不等式）。
  - 论文与位置：`2608.19847`，Section 4（Proposition 4.1 证明），txt 第 1127 行；`2510.16827` Appendix A.1 Proof A.2 见 txt 第 5013–5018 行（`"Proof A.2 (Proof of Theorem 2.10) First, due to min-max inequality, it is straightforward to see that max_{ρ>0,λ,µ} min_x Lρ (x, λ, µ) ≤ min_x max_{ρ>0,λ,µ} Lρ (x, λ, µ). (A.4) Now it remains to show the reverse inequality."`）。
  - 原文引句：`"Set ϑ = κq ∆, τρ = ρ/β, and µ = M κlin ∆ = M σϑ. The fourth inequality in (2.4) gives τρ ≥ (32/σ 2 )(1 + τρ µ)2 ."`
- 邓康康独立主导稿件以公式前置依据（逐项界与假设作主语，配合 `gives / imply / yield`）为主，极少在链式不等式后写逐条序数 `where` 从句；与胡江合著的 `2510.18617` 则在多行不等式后高频附加序数 `where` 从句。
  - 论文与位置：`2608.19847`，Section 2.3（Lemma 2.8 证明），txt 第 434 行（合著多步 `where` 从句对照见 `2510.18617` Section 3.2 Lemma 3.1 证明式 (21) 后，txt 第 405 行）。
  - 原文引句：`"The objective-gradient difference is bounded by Lf ∥pk−1 ∥, the Jacobian-difference term by Lc Λ ∥pk−1 ∥, and each remainder term by ρM κlin ∆ ∥pj ∥ for j = k − 1, k. Uniform LICQ therefore gives σ ∥λk+1 − λk ∥ ≤ Ap ∥pk ∥ + Bp ∥pk−1 ∥."`
- 四篇论文均不采用 `Step 1 / Step 2` 编号步骤小标题，长证明按无编号逻辑自然段（辅以 `Otherwise, ...`、`Now we bound a, b, c, respectively.` 等路标句）或按罚参数有界与无界分情形推进。
  - 论文与位置：`2608.19847`，Section 2.4（Theorem 2.13 证明），txt 第 624 行（分情形推进见 `1911.09900` Section 5 Theorem 5.2 证明首段，txt 第 901 行；子项分段见 `2510.18617` Appendix B Theorem B.1 证明式 (46) 前，txt 第 1097 行）。
  - 原文引句：`"Otherwise, set ζk = Ek − E⋆ > 0. Uniformization of the KL property on Ω gives k0 and φ such that, for k ≥ k0 , concavity, (2.22), and (2.23) imply φ(ζk ) − φ(ζk+1 ) ≥ aKL ℓ2k+1 /(bKL ℓk )."`
- 证明收尾在最新稿 `2608.19847` 中以单句结果导向短句直指末步操作与所证编号（`... proves ...`），其余三篇较常以 `completes the proof` 类短套语结束。
  - 论文与位置：`2608.19847`，Section 2.4（Theorem 2.12 证明），txt 第 554 行（短套语收尾见 `2510.18617` Appendix B Lemma B.1 证明式 (39) 后，txt 第 960 行）。
  - 原文引句：`"Dividing by K − 1 proves the randomized bound. The minimum is no larger than the average, which proves the first inequality in (2.16) and the asserted pointwise ε-KKT guarantee."`

## 3. 胡江 (Jiang Hu)

本组包含四篇论文：`2404.05121`、`2510.22065`、`2303.05410` 与 `2610.07750`。其中 **`2404.05121` 由邓康康与胡江合著**（第 2 节中的 **`2510.18617` 亦由邓康康与胡江合著**），`2303.05410` 亦由胡江与邓康康分列第一、二作者；按核查要求，本节已排除 `2303.05410.md` 未通过事实核查的条目 `[d-1]`。

- **`2404.05121`**（*Oracle Complexities of Augmented Lagrangian Methods for Nonsmooth Manifold Optimization*，Deng–Hu–Wu–Wen，**邓康康与胡江合著**）：针对嵌入流形非光滑复合优化提出确定性 ManIAL 与随机 StoManIAL，在控制罚参数增长与子问题终止准则下分别达到 $O(\epsilon^{-3})$ 与 $\tilde{O}(\epsilon^{-3.5})$ oracle complexity。引言以独立直接问句起题并紧接正面作答，明确使用 `To the best of our knowledge` 主张首次性，并在正文第 4.2 节以光滑常数随 $\sigma_k$ 增长为动机引出低阶依赖的随机子程序。
- **`2510.22065`**（*A Retraction-Free Method for Nonsmooth Minimax Optimization over a Compact Manifold*，Aybat–Hu–Deng）：针对紧子流形非凸-PL 与非凸-凹非光滑极小极大问题，结合精确罚与范数球约束提出单循环无 retraction 算法 sm-MGDA。引言采用直接问句立题与对比表 Table 1，在正文与表注中正面阐明对偶 Tikhonov 正则化（ $\mu = O(\epsilon)$ ）提升复杂度至 $O(\epsilon^{-3})$ 与保持原问题渐近平稳性之间的权衡；后置证明体系高度模块化。
- **`2303.05410`**（*A Projected Semismooth Newton Method for a Class of Nonconvex Composite Programs with Strong Prox-Regularity*，Hu–Deng–Wu–Li，胡江与邓康康合著）：提出 strong prox-regularity 函数类并设计投影半光滑牛顿法，建立渐近全局收敛与 BD-regularity 下的局部超线性收敛。引言全程陈述式立题且不设对比表，将与近邻二阶路线的机制对比直接写入 Section 1.3 贡献条目，证明统一采用公式前置依据。
- **`2610.07750`**（*PLADOS: A Parameter-Free Landing Algorithm for Decentralized Optimization on the Stiefel Manifold*，Li–Hu）：研究 Stiefel 流形去中心化随机优化，提出着陆系数普遍固定为 $\gamma = 1/3$ 的免调参无回缩算法 PLADOS。引言以直接问句立题，并借 Byrd & Nocedal (1998) 在 ICM 1998 的经典发问支撑罚参数免调参的学术动机，在 Table 1 表注中严格界定 `Parameter-free` 口径，贡献措辞与附录证明均极为精炼。

### (a) 中心问题提出与参数依赖处理

- 三篇复杂度论文（`2404.05121`、`2510.22065`、`2610.07750`）均在 Section 1 铺垫既有方法的具体结构性缺口后抛出直接问句（唯有较早期渐近收敛稿 `2303.05410` 全程以陈述句立题）；其中 `2404.05121` 与 `2610.07750` 在相关工作或贡献小节前发问并紧接给出肯定作答，而 `2510.22065` 的 Section 1 无编号小节，先在第 3–4 段评述相关文献（txt 第 85–100 行）再于第 4 段末尾发问，且问句后直接转入贡献引导句而无肯定作答句。
  - 论文与位置：`2510.22065`，Section 1（第 4 段末尾及紧接贡献导语），txt 第 100–104 行（直接问句并紧接肯定作答见 `2404.05121` Section 1 第 1–2 段，txt 第 46–50 行；`2610.07750` Section 1 第 4 段，txt 第 64–66 行；陈述立题见 `2303.05410` Section 1 第 1 段式 (1.1) 后，txt 第 43 行）。
  - 原文引句：`"Therefore, in this paper we will investigate the following natural question: Can one design a retraction-free single-loop first-order method with cheap per-iteration complexity to efficiently compute stationary points of nonconvex-PL and nonconvex-concave minimax problems on compact submanifolds? Our main contributions are listed below. Retraction-free smoothed manifold GDA algorithm. We reformulate..."`
- 在最新稿 `2610.07750` 中，作者援引权威学者的经典公开提问确立罚参数选择的领域地位，同时在 Table 1 表注中精确窄化 `Parameter-free` 的语义口径，避免过度宣称。
  - 论文与位置：`2610.07750`，Section 1.1（第 4 段），txt 第 104 行（表注口径界定见 Table 1 Note，txt 第 129 行：`"Note. “Parameter-free” means that constraint-related stepsizes or parameters have explicit values and require no tuning; P LADOS uses γ = 1/3."`）。
  - 原文引句：`"Penalty selection is another central issue in constrained optimization: Byrd & Nocedal (1998) asked at the International Congress of Mathematicians 1998 whether sensitivity to penalty parameters could limit large-scale exact penalty methods. Our P LADOS answers this question for the considered constrained problem by a landing correction that requires no problem-dependent penalty tuning."`
- 面对引入 $\epsilon$ 依赖对偶正则化（ $\mu = O(\epsilon)$ ）或新增算法参数的情形，胡江在引言正文与 Table 1 脚注中正面并列两条路线的机制与权衡，明确写出复杂度提升与渐近平稳性之间的得失，而不作防御性辩解。
  - 论文与位置：`2510.22065`，Section 1（Table 1 脚注 `⋄`，引用 Eq. (1)），txt 第 176 行（同类正文表述见 Section 1 贡献第 2 段末尾，txt 第 132 行）。
  - 原文引句：`"The O(ϵ−3 ) bound for computing an ϵ-stationary point is achieved by introducing a Tikhonov regularization in the y-variable, i.e., given an arbitrary ȳ ∈ Y , solving the nonconvex–strongly concave approximate problem minx∈M maxy∈Y fr (x, y) − µ∥y − ȳ∥2 for µ = O(ϵ). In contrast, the O(ϵ−4 ) bound corresponds to directly solving the original problem, with additional algorithmic parameters introduced to guarantee asymptotic convergence in terms of any limit point of the iterate sequence being a stationary point of the manifold minimax problem."`
- 对于罚参数随目标容差增长而推高子问题光滑常数的定量影响，引言不展开阈值细节，而在正文分析节正面点出并借此引出对光滑常数具低阶依赖的子程序要求。
  - 论文与位置：`2404.05121`（邓康康与胡江合著），Section 4.2（第 1 段，引出 Lemma 4.3），txt 第 1017 行。
  - 原文引句：`"As will be shown in Lemma 4.3, the function Lσk (x, z k ) is retr-smooth with respect to x, and its retr-smoothness parameter depends on σk , which, in turn, is ultimately determined by a prescribed tolerance ϵk . To achieve a favorable overall complexity outcome with a lower order, it is essential to employ a subroutine whose complexity result exhibits a low-order dependence on the smoothness parameter σk ."`
- 四篇论文均未直接回应“只是把原有依赖 $\epsilon$ 的参数换成另一个依赖 $\epsilon$ 的参数”类质疑（`2404.05121`、`2510.22065`、`2303.05410`、`2610.07750` 摘录均明确记为未见）。

### (b) 已有工作比较与贡献陈述

- 胡江习惯在给出清晰限定边界的条件下使用 `To the best of our knowledge` 或 `To our knowledge`（或直接断言首个某类方法）作首次性声明。
  - 论文与位置：`2610.07750`，Section 1（第 4 段），txt 第 67 行（同类表达见 `2404.05121` Section 1 贡献第 1 条，txt 第 73 行；`2510.22065` Section 1 贡献第 2 段，txt 第 126 行；`2303.05410` Section 1.3 第 2 条，txt 第 237 行）。
  - 原文引句：`"To the best of our knowledge, P LADOS is the first decentralized stochastic landing method with proven convergence on the Stiefel manifold."`
- 文献对比直指既有方法的结构性缺陷（缺少复杂度、依赖强假设、子程序复杂度不明或需昂贵 retraction），并在三篇复杂度论文中均配引言对比表 Table 1，借表旁正文或表注透明说明排除不可比文献的原因与列名口径。
  - 论文与位置：`2404.05121`（邓康康与胡江合著），Section 1.1（第 5 段，对应 Table 1），txt 第 164 行（表注澄清列名口径见 `2610.07750` Table 1 Note，txt 第 130 行；限定比较范围见 `2510.22065` Section 1 第 3 段，txt 第 85 行）。
  - 原文引句：`"We do not add the proximal type algorithms in [10, 40, 22, 23] since those algorithms involve using the semismooth Newton method to solve the subproblem, where the overall oracle complexity is not clear. It can easily be shown that our algorithms achieve better oracle complexity results both in determined and stochastic settings."`
- 贡献组织倾向于 2–4 条带加粗短标题的项目列表或分段散文，早期稿件多用 `better than`、`highly flexible`、`outperforms` 等肯定比较词，最新由 Shu Li 与 Jiang Hu 双作者合著的 `2610.07750`（txt 第 4 行 `"Shu Li    Jiang Hu∗"`）则转向中性动词并紧随收敛率写明适用条件。
  - 论文与位置：`2610.07750`，Section 1.2（第 3 条贡献），txt 第 145 行（强比较措辞对照见 `2404.05121` Section 1 贡献第 2 条，txt 第 80–85 行；`2303.05410` Section 1.3 第 2 条，txt 第 241 行 `"which outperforms state-of-the-art first-order methods [12, 25]."`，而第 3 条 txt 第 250–251 行 `"Compared with the Moreau-envelope based approaches [28, 29], we decouple the composite structures..."` 仅含中性对比）。
  - 原文引句：`"This holds for a fixed network or a uniformly gapped network family with uniformly bounded problem and oracle constants."`

### (c) 分析章节对已有技术的复用与自身差异交代

- 复用已有势函数框架或经典引理时，在证明或引理前直接点名原文献及引理编号（`adopts the same potential function framework in`、`We use ... from ...`），并顺带声明微小调整或约束延展。
  - 论文与位置：`2510.22065`，Section 7（Proof of Theorem 1 前导段），txt 第 1567 行（精准声明复用并省略冗余项见 `2610.07750` Appendix C.1 Lemma C.1 前，txt 第 1620 行；标明引理延展至约束情形见 `2510.22065` Section 7 Lemma 8 证明，txt 第 1514 行）。
  - 原文引句：`"Now, we proceed with the proof of Theorem 1, which adopts the same potential function framework in [51, 52]. Following the analysis in [51], we separate our proof into several parts: we first present three descent results, then we show the descent property for the potential function, later we discuss the relation between our stationarity measure and the potential function, and lastly we put all things together."`
- 说明自身分析差异时，采用“先给原框架无需处理或失效的环节，再以 `however, to establish ... we need` / `The key distinction ... lies in` / `The difficulties in our case lie in` 钉出本文新增难点”的句式。
  - 论文与位置：`2510.22065`，Section 10（Proof of Theorem 4，Eq. (66)–(68) 前），txt 第 2320 行（同类见 `2404.05121` Section 3.3 Algorithm 1 前，txt 第 480 行；`2303.05410` Section 5.2 第 1 段，txt 第 695 行；`2610.07750` Appendix A.1 Lemma A.2 前，txt 第 870 行）。
  - 原文引句：`"Next, we upper bound V1 − V0 ; the analysis in [49] does not require this bound; however, to establish asymptotic stationarity we need this bound as V0 = fr (x0 , y0 ) does not depend on ρ whenever x0 ∈ M and this observation is essential for our analysis."`
- 当本文分析捕捉到与既有文献不同的误差阶数或参数依赖时，正文直接分解各项背后的数学机制。
  - 论文与位置：`2610.07750`，Section 3.2（Lemma 3.4 式 (13) 之后），txt 第 336 行（另见 `2404.05121` Section 4.2 Lemma 4.3 之后，txt 第 1109 行）。
  - 原文引句：`"The αk2 term in equation (13) is the usual effect of heterogeneity and independent local noise. A gradient shared by all nodes is instead a common tangent direction; its distance to C starts at order αk2 , producing the αk4 term after squaring."`

### (d) 证明风格

- 正文引理与定理前常以 1–2 句短导语说明命题在论证链中的功能，并对平凡推论或移入附录的证明当场声明省略或去向。
  - 论文与位置：`2404.05121`（邓康康与胡江合著），Section 4.2（Lemma 4.4 之前），txt 第 1121 行（另见 `2610.07750` Section 3.2 Lemma 3.4 之前，txt 第 324 行；`2510.22065` Section 3.1 Theorem 2 之前，txt 第 481 行）。
  - 原文引句：`"The lemma below gives the oracle complexity for the k-th outer iteration of Algorithm 3. This is a direct application of Lemmas 4.2 and 4.3, and we omit the proof."`
- 证明起手极简，直接以引入局部记号、调用前置引理或声明首段子目标切入，跳过开场复述。
  - 论文与位置：`2610.07750`，Appendix B.2（Proof of Lemma 3.4），txt 第 1265 行（另见 `2303.05410` Section 5.2 Theorem 5.7 证明，txt 第 789 行；`2404.05121` Section 4.2 Lemma 4.3 证明，txt 第 1097 行）。
  - 原文引句：`"Proof of Lemma 3.4. Put Yk = F (Xk ) and use the current nearest representative X̄k = 1 ⊗ X̄k ."`
- 不等式依据的交代呈时期分流：`2404.05121` 与 `2510.22065` 高频在多行不等式链后附加序数 `where` 从句，而 `2303.05410` 与最新稿 `2610.07750` 主要在展示式之前集中交代依据。
  - 论文与位置：`2404.05121`（邓康康与胡江合著），Appendix A（Lemma A.3 证明末尾，引用 (4.14)），txt 第 1704 行（最新稿前置依据对照见 `2610.07750` Appendix B.4 Proof of Lemma 3.6 式 (86)–(87) 之间，txt 第 1469 行；`2303.05410` Section 5.1 Theorem 5.3 证明，txt 第 639 行）。
  - 原文引句：`"where the first inequality uses Lemma A.1 and ∥x + y∥2 ≤ 2∥x∥2 + 2∥y∥2 , the second inequality follows from E∥x − E[x]∥2 ≤ E∥x∥2 , the third inequality uses the update rule of xt and (4.14)."`
- 四篇论文均未采用 `Step 1 / Step 2` 编号标题，长证明依赖路线图、语义路标句或无编号功能小标题（如 `Primal descent:`）组织分段。
  - 论文与位置：`2610.07750`，Appendix B.4（Proof of Lemma 3.6，式 (83) 之后），txt 第 1419 行（同类路标句见 `2404.05121` Section 3.5.1 Theorem 3.5 证明中段，txt 第 706 行；路线图见 `2510.22065` Section 7 Proof of Theorem 1 首句，txt 第 1572 行）。
  - 原文引句：`"We bound these terms in their displayed order, keeping every absorption coefficient explicit."`
- 主定理证明多直接落于最终数学结论或以 `... proves Corollary/Theorem ...` 点明所证编号，简短引理则兼采 `This completes the proof.` 类收尾。
  - 论文与位置：`2610.07750`，Appendix C.4（Corollary 3.8 证明末尾），txt 第 1875 行（落于最终结论见 `2510.22065` Section 9 Proof of Theorem 3 末尾，txt 第 2232 行；`2404.05121` Section 3.5.1 Theorem 3.5 证明末尾，txt 第 749 行；套语收尾见 `2303.05410` Section 5.2 Lemma 5.6 证明末尾，txt 第 780 行）。
  - 原文引句：`"Substitution into equation (18) proves Corollary 3.8; the minimum of nonnegative values is no larger than their positive weighted average."`

## 4. 两人共同的写法与差异

**共同写法**：

1. **立题与对照布局相近**：五篇近年复杂度论文（`2608.19847`、`2510.18617`、`2404.05121`、`2510.22065`、`2610.07750`）均在 Section 1 提出核心问题并配备引言对比表；具体位置与表旁说明存在分工：`2608.19847`、`2510.18617`、`2404.05121` 与 `2610.07750` 将核心问题置于相关工作小节之前，`2510.22065` 无相关工作小节且先评述相关文献再发问（txt 第 85–102 行）；对比表方面，`2404.05121` 同时交代口径界定与排除理由，`2510.22065` 在表题与脚注说明列名与平稳性度量口径（并在第 85–90 行说明测地凸方法不直接适用），`2608.19847`（txt 第 128–160 行）与 `2610.07750`（txt 第 104、120–130 行）仅交代记号或列名口径而未交代排除理由，`2510.18617`（txt 第 127–133、168–171 行）交代排除 `[53]` 的理由但未界定列名或度量口径。
2. **参数细节后置且不做参数替换辩护**：两人都在引言只谈参数的机制角色与权衡，把具体阈值、充分分析条件与光滑常数对罚参数的依赖留给正文分析节；八篇论文均未针对“用新参数替代原参数”作防御性辩护。
3. **技术复用归属明确、差异直指数学障碍**：分析节复用既有框架时先用中性动词标明出处与原编号，随即紧贴具体公式说明既有论证失效的几何或代数障碍。
4. **无编号步骤标题且最新稿证明风格趋同**：八篇论文全无 `Step 1 / Step 2` 编号标题，均以短前导句、极简起手与自然段路标句推进；两人 2026 年最新稿件（`2608.19847` 与 `2610.07750`）高度趋同于公式前置依据与结果导向收尾（`... proves ...`）。

**主要差异**：

1. **中心问题的提问方式**：胡江参与的四篇复杂度论文（`2404.05121`、`2510.22065`、`2610.07750` 及合著 `2510.18617`）均用直接问句立题，其中仅 `2404.05121` 与 `2610.07750` 在问句后紧接肯定回答，而 `2510.22065`（txt 第 100–103 行 `"Can one design ... on compact submanifolds? Our main contributions are listed below."`）与 `2510.18617`（txt 第 104–106 行 `"Can we establish convergence of Riemannian ADMM for the original nonsmooth problem (1), without relying on smoothing? This question motivates our study. Our contributions can be summarized as follows:"`）在直接问句后分别接贡献列表引导句与研究动机过渡句；邓康康独立主导算法稿更倾向于陈述式间接问句或陈述立题（`2608.19847` 用 `We ask whether ...`，`1911.09900` 全程陈述，仅综述 `2510.16827` 用两问清单导览）。
2. **首次性修辞力度**：胡江高频使用带精准限定的 `To the best of our knowledge` / `To our knowledge` 与首次性断言（`2404.05121`、`2510.22065`、`2303.05410`、`2610.07750`）；邓康康独立主导的三篇稿件（`2608.19847`、`2510.16827`、`1911.09900`）全部规避此类优先权宣称，仅在与胡江合著的 `2510.18617` 中采用 `for the first time` 与 `optimal`。
3. **多步不等式的式后说明习惯**：胡江与邓康康早期合著稿（`2404.05121`、`2510.18617`）及胡江与 Aybat 合著稿（`2510.22065`）广泛使用多步序数 `where` 从句，而邓康康独立主导稿件（`2608.19847`、`2510.16827`、`1911.09900`）与胡江最新稿 `2610.07750` 以公式前置依据为主。

## 5. 对本文 intro 与 §3–§4 的可用做法

### 5.1 引言中心问题的提法与位置（兼顾胡江接受度与审稿人视角）

1. **调整问题位置与引言层次，将中心问题移出 Related work 并单设贡献小节**
   - 本文当前位置：`overleaf/sections/Introduction.tex` L54–L168 与 L340–L370。当前 `\subsection{Related work}`（L54）包揽了全部文献综述、引入本文 $\mathcal{P}_s$ （L129）、抛出 `(Q1)`（L139–L145）、陈述 $\mathcal{C}_\theta$ 紧界（L147–L168）、插入 Figure 1 与 Table 1（L170–L338）、再抛出 `(Q2)`（L349–L354）与 Fast LRALM 结论（L356–L370），核心问题被埋在两段长文献综述与图表中段。
   - 借鉴模式：`2404.05121`（Section 1 第 1 段末，txt L46–L50）、`2510.18617`（Section 1 第 5 段，txt L102–L106）、`2610.07750`（Section 1 第 4 段，txt L64–L66）以及 `2608.19847`（Section 1 首段末尾，txt L67–L75 与 L88）。这四篇论文均在 Section 1 主体（Related work 之前）完成动机铺垫并抛出中心问题，再展开贡献与相关工作；其中 `2404.05121` 与 `2610.07750` 在问句后紧接给出肯定回答，`2510.18617` 在问句后接动机句与贡献导语（txt L104–L106），`2608.19847` 在 Section 1 末发问后先于 Section 1.1 引入算法迭代与扰动恒等式（txt L69–L86），至第 1 条贡献（txt L88 `"1. We give an affirmative answer, within the linearized augmented Lagrangian framework, to the open question raised by Alacaoglu and Wright [1]..."`）才给出肯定回答。
   - 具体做法：参照 `2404.05121`、`2510.18617`、`2610.07750` 与 `2608.19847` 将中心问题置于 Related work 之前的布局，并按 `2404.05121` 与 `2610.07750` 的紧接作答写法（或按 `2608.19847` 在第 1 条贡献中作答），将 Section 1 重排为「问题 (P) 与紧致动机段 + 文献核心矛盾（固定罚参数缺失与 $\epsilon^{-1}$ 罚增长限制主步长）+ 统一中心问题 + 正面回答与 2–3 条编号贡献（独立 `\subsection{Our contributions}`）+ `\subsection{Related work}` 与 Table 1」。 把 `Introduction.tex` L18–L52 的三个 `Motivating examples` 压缩为一段简短举例或后置至 Section 2，避免占去引言首屏节奏。

2. **合并 `(Q1)` 与 `(Q2)` 并剥离内部记号 $s$ 与 $\mathcal{C}_\theta$ ，将问题锚定到公开领域问题**
   - 本文当前位置：`overleaf/sections/Introduction.tex` L129–L145（先写 `"we introduce a regularized augmented Lagrangian \(\mathcal P_s\) for Problem~\eqref{prob:main}"`，随即在 L141–L144 提问 `"Can a fixed-penalty linearized ALM (\(\rho=\Theta(1)\)) still attain \(\mathcal O(\epsilon^{-3})\) complexity for Problem~\eqref{prob:main}, and if so, can its dual regularization parameter \(s\) also remain \(\Theta(1)\)?"`）与 L351–L353（`"Can a single-loop linearized ALM with a fixed penalty parameter improve on the \(\Theta(\epsilon^{-3})\) complexity of \(\calC_\theta\) and match the \(\mathcal O(\epsilon^{-5/2})\) rate for Problem~\eqref{prob:main}?"`）。胡江担心审稿人不认可，根源在于 `(Q1)` 在提问前先引入了本文自设的参数 $s$ ，`(Q2)` 直接依赖本文定义的算法族记号 $\mathcal{C}_\theta$ ，读来像围绕自造算法发问。
   - 借鉴模式：`2404.05121`（txt L46–L50 `"We answer this question affirmatively,"`）与 `2610.07750`（txt L64–L66）的直接问句加肯定回答结构（另见 `2510.22065` txt L100–L103 的直接问句立题，其 L103 直接写 `"Our main contributions are listed below."` 而无肯定回答句），叠加公开学术锚点写法（`2608.19847` txt L67 借 Alacaoglu–Wright 公开问题立题；`2610.07750` txt L104 借 Byrd–Nocedal ICM 1998 的罚参数发问背书）。
   - 具体做法：在提问前只使用 `Introduction.tex` L73–L89 已有的公开文献张力——大罚参数 $\rho = \Theta(\epsilon^{-1})$ 压缩主步长至 $\Theta(\epsilon)$ ，以及无正则性假设下固定罚参数非凸 ALM 收敛理论的缺失（可同时引 `deng2026augmented` 即 `2510.16827` txt L691 与 Alacaoglu–Wright 公开问题）。随后采用胡江习惯的一句直接问句发问（只含 Problem `(P)`、无 CQ、单循环线性化 ALM 与固定罚参数 $\rho = \Theta(1)$ ，不出现 $s$ 与 $\mathcal{C}_\theta$ ）：发问在无约束规范下，固定罚参数单循环线性化 ALM 能否达到 $O(\epsilon^{-3})$ 乃至突破它以匹配光滑 NC-C 极小极大最优的 $O(\epsilon^{-5/2})$ 阶数。若胡江希望语气更克制，可按 `2608.19847` txt L67 转为以 `We ask whether` 领起的陈述式间接问句；紧接下一段采用 `2404.05121` txt L50 句式作正面回答，把 $\mathcal{C}_\theta$ 的 $\Theta(\epsilon^{-4})$ 与 $\Theta(\epsilon^{-3})$ 紧界及 Fast LRALM 的 $O(\epsilon^{-5/2})$ 作为**回答本身**自然引出，同时把 $s = \Theta(\epsilon^{-1})$ 作为由下界揭示的必然机制呈现。

### 5.2 回应卢照松“仅是另一个 $\epsilon$ 依赖参数”的质疑

**证据边界明示**：八篇合作者论文均**未提供**直接回应“将依赖 $\epsilon$ 的罚参数 $\rho$ 替换为另一依赖 $\epsilon$ 的参数 $s$”这一质疑的范例（`2608.19847` 与 `2610.07750` 实现的是真正精度无关的固定参数，且分别依托局部 LICQ 与 Stiefel 流形交集 RSI；`2510.18617` 与 `2404.05121` 采用递增或自适应罚参数）。以下三条做法系借用合作者处理固定参数口径、正则化权衡与低阶光滑常数依赖的间接写法，结合本文自身下界与加速定理构建回应。

1. **在引言与 Table 1 Notes 显式窄化“固定罚参数”的承诺口径，消除“免调参”错觉**
   - 本文当前位置：`overleaf/sections/Introduction.tex` L77–L79（`"Keeping the penalty fixed avoids this growth and is a classical appeal of ALMs over penalty methods"`）、L305–L315 与 L320–L335（Table 1 及 Notes）。当前行文把固定 $\rho = \Theta(1)$ 摆在中心卖点，而在 Table 1 Notes 中未解释为何仍需 $s = \Theta(\epsilon^{-1})$ 与 $\alpha = \Theta(\epsilon^{1/2})$ ，容易令编辑误判本文宣称消除了 $\epsilon$ 依赖参数。
   - 借鉴模式：`2610.07750` Table 1 Note（txt L129：`"Note. “Parameter-free” means that constraint-related stepsizes or parameters have explicit values and require no tuning; P LADOS uses γ = 1/3."`）与 `2608.19847` Section 4（txt L1174：`"Proposition 4.1 compares only the sufficient conditions derived above, not the actual convergence domains of the two methods."`）。
   - 具体做法：在 `Introduction.tex` 贡献段与 Table 1 Notes（L320–L335）明确写清本文“fixed penalty $\rho = \Theta(1)$”的操作定义——它保证**非凸主子问题的光滑模量 $L_{\mathcal{D},\mathbf{x}}$ 与主步长 $\eta = \Theta(1)$ 与 $\epsilon$ 无关**，并坦承 $s = c_s / \epsilon$ 仍是 $\epsilon$ 依赖的对偶正则化参数。

2. **借用 `2510.22065` 的权衡呈现法，将 $s = \Theta(\epsilon^{-1})$ 表述为由下界证明的必然权衡**
   - 本文当前位置：`overleaf/sections/Introduction.tex` L161–L163（`"for a fixed-penalty linearized ALM, the dual regularization parameter must grow as \(\epsilon^{-1}\) to improve on \(\epsilon^{-4}\)"`）与 `LRALMFamily.tex` L295–L296（`"improving on \(\Theta(\epsilon^{-4})\) over \(\mathcal I(\mathbf C,\Delta)\) requires \(\rho+s>c_1/\epsilon\)"`）。
   - 借鉴模式：`2510.22065` Section 1（txt L132）与 Table 1 脚注 `⋄`（txt L176）。胡江在 `2510.22065` 中同样引入了对偶二次正则项并取 $\mu = O(\epsilon)$ （数学上对应本文 $1/s = \Theta(\epsilon)$ ），写法是直接把 $\mu = 0$ （ $O(\epsilon^{-4})$ ）与 $\mu = O(\epsilon)$ （ $O(\epsilon^{-3})$ ）并列作为清晰权衡呈现。
   - 具体做法：在 `Introduction.tex` L153–L165 主动强化 Theorem `thm:lower-bound` 的结构性含义——在无 CQ 下，单循环线性化 ALM 家族 $\mathcal{C}_\theta$ 要突破 $\Theta(\epsilon^{-4})$ 就**必然**要求有效罚参数 $\rho + s = \Omega(\epsilon^{-1})$ ；本文用下界证明 $\epsilon^{-1}$ 依赖不可自动消失，从而把讨论焦点转向“这个必然存在的 $\epsilon^{-1}$ 因子应该放在主问题还是对偶问题”。

3. **借用 `2404.05121` 的低阶条件数依赖叙事，阐明 $s$ 与 $\rho$ 在加速能力上的结构不对称**
   - 本文当前位置：`overleaf/sections/Introduction.tex` L358–L360（`"exploits the smooth strongly concave dual structure of \(\mathcal P_s\) via a projection-free inexact Nesterov accelerated ascent step"`）与 `Acceleration.tex` L112–L114（`"its condition number \(\kappa=s/\tau\) grows with \(s\). We therefore take one step of Nesterov's accelerated gradient ascent"`）。
   - 借鉴模式：`2404.05121` Section 4.2（txt L1017：`"To achieve a favorable overall complexity outcome with a lower order, it is essential to employ a subroutine whose complexity result exhibits a low-order dependence on the smoothness parameter σk ."`）。
   - 具体做法：在 `Introduction.tex` 回答中心问题处与 `Acceleration.tex` L108–L115 明确点明卢照松质疑的答案：将 $\epsilon^{-1}$ 留在大罚参数 $\rho$ 上时，病态条件数落在**非凸主子问题**，一阶步长被锁死在 $\Theta(\epsilon)$ 且无法施加 Nesterov 加速；将 $\epsilon^{-1}$ 转移至 $s$ 上后，病态条件数 $\kappa = s / \tau = \Theta(\epsilon^{-1})$ 仅落在**无约束光滑强凹对偶函数** $d_s(\cdot; \mathbf{z})$ 上，因此 Nesterov 动量把对条件数的依赖由 $\kappa$ 降至 $\sqrt{\kappa} = \Theta(\epsilon^{-1/2})$ ，把中心步长从 $\Theta(\epsilon)$ 放大至 $\Theta(\epsilon^{1/2})$ ，把总复杂度从 $\Theta(\epsilon^{-3})$ 降至 $O(\epsilon^{-5/2})$ 。这一复杂度阶数跃升直接证明固定 $\rho$ 与引入 $s = c_s / \epsilon$ 具备不可替代的算法收益。此外须明示，合作者论文虽在 `2510.18617`（txt L110、L508：`"For example, since τk = cτ k −1/3 , the condition on cτ is essentially imposed to ensure that τk satisfies the required bound."`）展示了迭代步自适应策略，但均未覆盖 Nesterov 加速单循环 ALM 的无视界自适应调度，本文正文只主张给定目标精度 $\epsilon$ 下的常系数规则。

### 5.3 邓康康“主子问题到对偶子问题”框架的文献证据与落地方式

**证据边界明示**：邓康康的四篇论文（`2608.19847`、`2510.16827`、`1911.09900`、`2510.18617`）均**未出现**“大罚参数依赖从主子问题转移至对偶子问题”的表述或机制（`2608.19847` 靠局部 LICQ 与 Gauss–Newton 步保持 $\rho$ 固定而无 $s$ ；`2510.18617` 靠迭代步自适应增大罚参数）。合作者论文仅为其**前半段**提供直接文献支撑：

- `2510.16827`（邓康康综述）Section 2.1.6（txt L691）明确指出非凸强对偶迫使多数 ALM 让 $\rho \to +\infty$ ，导致一系列数值难度递增的子问题；
- `2404.05121`（邓康康与胡江合著）Section 4.2（txt L1017）进一步点出 $\sigma_k$ 增长放大主子问题光滑常数，须依赖低阶条件数依赖算法才能提升总复杂度。

**在本文中的具体落地方式**：

1. **在 `Introduction.tex` L129–L138 与 `LRALMFamily.tex` L44–L59、L98–L109、L386–L389 落地为“转移 + 加速兑现”两段因果链**
   - 本文当前位置：`LRALMFamily.tex` L105–L106（`"the primal smoothness modulus \(L_x=\gamma^{-1}+L_{\calD,\bx}\) of \(\mathcal P_s\) is independent of \(s\)"`）与 L387–L389（`"the required \(\epsilon^{-1}\) scaling can be carried by \(s\) while \(\rho\) stays fixed, so the primal smoothness modulus and stepsize remain constant"`）。
   - 借鉴模式：`2510.16827` Section 2.1.6（txt L691，支撑大 $\rho$ 破坏主子问题性态）+ `2404.05121` Section 4.2（txt L1017，支撑低阶条件数依赖带来复杂度提升）。
   - 具体做法：不要把“将大罚参数依赖从主子问题转移到对偶子问题”作为终极结论单独陈述（否则止步在 $\mathcal{C}_\theta$ 的 $\Theta(\epsilon^{-3})$ 阶，恰恰落入卢照松的质疑）；而应在 `LRALMFamily.tex` L107–L109 与 Remark (ii)（L386–L389）补足后半句因果——在 `Lemma \ref{lem:effective-penalty}` 下，有效罚参数从 $\rho$ 提升至 $\rho + s$ 时，非凸主子问题的条件数保持 $\Theta(1)$ ，而 $\Theta(\epsilon^{-1})$ 的条件数完全转移至光滑强凹的对偶子问题 $d_s(\cdot; \mathbf{z})$ ；这一转移在 $\mathcal{C}_\theta$ 内部只维持 $\Theta(\epsilon^{-3})$ ，但为 Section 4 在对偶端施加 Nesterov 加速实现 $O(\epsilon^{-5/2})$ 创造了必要结构。

### 5.4 §3–§4 对已有技术复用与自身差异的交代

1. **`LRALMFamily.tex` L267–L273 与 L327–L335（Propositions 3.1 与 3.2 上界复用声明）**
   - 本文当前位置：`LRALMFamily.tex` L271–L273（`"and the bound follows from~\cite[Theorem~B.1]{li2026smoothing} with \(\alpha=c\,\epsilon^2\)"`）与 L332–L334（`"and~\cite[Condition~3.2(ii)]{li2026smoothing} admits \(\alpha=c_\alpha\epsilon\) for a sufficiently small \(c_\alpha>0\), so that~\cite[Theorem~3.3(i)]{li2026smoothing} yields the bound"`）。
   - 借鉴模式：`2510.16827` Section 4.1（txt L2154：`"The proposition mentioned above draws heavily from [189, Theorem 4]. We can observe that the expressions (4.7)-(4.10) are slightly different from those presented in [189, Theorem 4 (4.13) & (4.14)] since we consider the convex composite problem."`）与 `2610.07750` Appendix C.1（txt L1620：`"We use the following scalar energy estimate from Xu et al. (2015, Lemma 2) to accumulate the stable disagreement recursion, omitting the unused forcing term at the final index."`）。
   - 具体做法：在两处引导句中各补半句，点明相对 `[li2026smoothing]` 的额外转换步骤——即把光滑极小极大博弈平稳性界换算为复合问题 `(P)` 的 $\mathcal{R}_{\mathrm{KKT}}$ 残差界，并核验常数对 $s$ 的独立性（`Prop \ref{prop:upper-beta1}`）以及 $O(1/s)$ 可行性偏差控制（`Prop \ref{prop:upper-beta0}`）。

2. **`LRALMFamily.tex` L456–L462（Instance II 旋转下界实例）**
   - 本文当前位置：`LRALMFamily.tex` L457–L459（`"we build on the quadratic coupling of~\cite[Example~5.1]{li2026smoothing} with a radial extension that keeps \(f\) globally \(1\)-smooth and \(1\)-Lipschitz"`）。
   - 借鉴模式：`2510.22065` Section 3.1（txt L425：`"To achieve this goal, we first extend the analysis of [51] to handle"`）与 `2610.07750` Appendix A.1（txt L870：`"The polar derivative is standard (Gawlik & Leok, 2017). We use its normal-fiber structure to obtain the product remainder below."`）。
   - 具体做法：在 L458 之前用一句明示 `[li2026smoothing, Example 5.1]` 仅处理无界二次目标与单一算法，而本文需要同时满足全局 $1$-Lipschitz 与类 $\mathcal{I}(\mathbf{C}, \Delta)$ 隶属条件并覆盖全部 $\beta \in (0, 1]$ ，由此自然引出本文的径向延拓构造。

3. **`Acceleration.tex` L98–L102、L127–L128 与 L244（算法构造与乘子有界性复用声明）**
   - 本文当前位置：`Acceleration.tex` L98–L99（`"Following the single-loop proximal-center framework~\cite{zhang2020smoothed,li2026smoothing,zhang2026matching}"`）在同句把 MC-EGM `[zhang2026matching]` 并列作来源，却把与 MC-EGM 的关键机制差异拖至节末 Remark (i)（L1006–L1014）；L244（`"adapting the quadratic Lyapunov function of~\cite[Section~2.3]{khlebnikov2011optimization}"`）交代了来源但未点出适配差异。
   - 借鉴模式：`2404.05121` Section 3.3（txt L482：`"The key distinction from (3.10) lies in the update strategy for the Lagrangian multiplier z k and the careful selection of σk ."`）与 `2608.19847` Section 1.1（txt L94：`"We derive, rather than assume, multiplier boundedness and trajectory localization."`）。
   - 具体做法：在 L127–L128 紧接补一句与 `[zhang2026matching]` 的核心区别（无对偶投影、无额外梯度步，仅凭对偶强凹性做一次 Nesterov 外推）；在 L244 补一句说明此处针对带一致有界次梯度输入 $\|\mathbf{q}^k\| \le L_h$ 的外推二步递推，导出不依赖 $s$ 的乘子一致界。

4. **`Acceleration.tex` L347–L436（分析框架与单循环耦合差异）**
   - 本文当前位置：`Acceleration.tex` L349–L425 使用三个 `\begin{stepbox}` 盒子（`Step 1 / Step 2 / Step 3`），且 L412–L414（`"which is the main difficulty specific to the single-loop analysis. Double-loop accelerated minimax methods avoid this difficulty"`）仅将难点与双循环方法对比，未正面说明相对同为单循环的 `[zhang2020smoothed, li2026smoothing]` 的新难点。
   - 借鉴模式：`2510.22065` Section 7（txt L1567 路线图段）与 Section 10（txt L2320：`"the analysis in [49] does not require this bound; however, to establish asymptotic stationarity we need this bound"`）；`2303.05410` Section 5.2（txt L695：`"The local superlinear convergence of the semismooth Newton update has been studied in [45, 44, 53]. The difficulties in our case lie in"`）；`2608.19847` Section 2.4（txt L563：`"To accommodate this dependence, we retain the preceding primal step in a lifted state and define the following Lyapunov function:"`）。
   - 具体做法：去掉 L349–L425 的三个 `\begin{stepbox}` 盒子，整合为一段精炼路线图（对照 `2510.22065` txt L1567），同时把 L411–L418 的难点表述钉死在具体代数机制上——即 Nesterov 估计序列对偶距离项在中心移动步长放大至 $\alpha = \Theta(\kappa^{-1/2})$ 后，其漂移须借 `Lemma \ref{lem:b2-prime-center-dependence}` 的 $\sqrt{s}$ 界与权重 $1 / (2s)$ 精确抵消，才得到 `Lemma \ref{lem:b2-prime-center-error}` 中与 $s$ 无关的中心漂移上界。

### 5.5 证明句式与局部组织的可借鉴做法

1. **移除证明与证明草图内的 `Step 1 / Step 2` 编号标题，以自然段语义路标句衔接**
   - 本文当前位置：`LRALMFamily.tex` L402（`"\textit{Step~1.}"`）与 L408（`"\textit{Step~2.}"`）；`Acceleration.tex` L518（`"\emph{Step 1 (Dual accelerated inequality).}"`）与 L582（`"\emph{Step 2 (Primal-subproblem error and absorption).}"`）。
   - 借鉴模式：全部八篇合作者论文均不使用 `Step 1 / Step 2` 编号标题（`2608.19847` txt L624、`2510.16827` txt L5018：`"Now it remains to show the reverse inequality."`、`2510.18617` txt L1097、`2404.05121` txt L706、`2610.07750` txt L1318：`"It remains to justify that every estimate above is applied inside the tube."` 与 txt L1419）。
   - 具体做法：删去上述四处编号标签。`Acceleration.tex` L582–L583 原句已自带 `"It remains to control the three brackets on the right-hand side of~\eqref{eq:b2-prime-dual-nesterov}"`，删去 `\emph{Step 2 (...)}` 后直接成段即可；`LRALMFamily.tex` L402–L414 可调整为两段无编号过渡，首段直入按 $\alpha$ 阈值划分，次段以阈值以上情形的自然过渡句切换。

2. **将重复的 `completes the proof` / `completing the proof` 套语替换为结果导向收尾句**
   - 本文当前位置：`Acceleration.tex` 全部 7 处证明均附带 `completes the proof` / `completing the proof` 套语，其中 L241（`"from which the second bound follows by the triangle inequality, completing the proof."`）、L705（`"and the last step follows from Young's inequality, which completes the proof."`）与 L1000–L1001（`"the iteration complexity is \(\mathcal O(\epsilon^{-5/2})\), which completes the proof."`）挂在长从句末尾，显得拖沓。
   - 借鉴模式：`2608.19847` Section 2.4（txt L554：`"The minimum is no larger than the average, which proves the first inequality in (2.16) and the asserted pointwise ε-KKT guarantee."`）、`2610.07750` Appendix C.4（txt L1875：`"Substitution into equation (18) proves Corollary 3.8; the minimum of nonnegative values is no larger than their positive weighted average."`）以及 `2404.05121` Section 3.5.1（txt L749）、`2510.22065` Section 9（txt L2232）。
   - 具体做法：按 `Acceleration.tex` 7 处证明的实际用词与行号分别改写收尾套语——在 L336、L705 与 L1000–L1001 删去 `which completes the proof`，在 L241 删去 `"completing the proof."`，在 L670 删去 `"and completes the proof."`，在 L930–L931 删去跨行的 `"and / completes the proof."`（`completes the proof.` 位于 L931），并将 L770 的主句谓语 `"completes the proof."` 改写为直接点明所证结论的谓语，统一替换为直接落于所证结论或公式编号的收尾句（如 `Theorem \ref{thm:b2-prime-complexity}` 末句直接落于 $O(\epsilon^{-5/2})$ 迭代复杂度结论本身，其余引理收尾直指代入后即得所证不等式）。

3. **保留精简的公式前置依据，压缩拖沓的式后 `where` 复合从句**
   - 本文当前位置：`Acceleration.tex` L702–L705（`"where the equality splits \(\bz^k-\bx_s^\star(\bz^k) =(\bx^{k+1}-\bx_s^\star(\bz^k))-(\bx^{k+1}-\bz^k)\), and the last step follows from Young's inequality, which completes the proof."`）将两步解释与收尾合并为一整条长从句；L665–L669 与 L740–L743 为多步序数 `where` 说明。
   - 借鉴模式：`2608.19847` Section 2.3（txt L412：`"where the last inequality follows from (2.4)."`，txt L434 全前置依据）与 `2610.07750` Appendix B.4（txt L1469 逐项前置交代）及 Appendix C.4（txt L1903 独立短句分述各步依据）；同时 `2404.05121` txt L1704 与 `2510.18617` txt L405 表明胡江完全接受清晰的序数 `where` 从句。
   - 具体做法：保留 L665–L669 与 L740–L743 的清晰序数依据（符合胡江与两人合著稿习惯），仅精简 L702–L705——去掉尾部收束套语，并将等式恒等分解移到公式前一句，使式后仅保留针对末步 Young 不等式的一句简短 `where` 从句（直接对齐 `2608.19847` txt L412）。

4. **统一引理前导语与附录位置前置，去掉定理后的重复位置提示**
   - 本文当前位置：`LRALMFamily.tex` L514–L515（`"yields Theorem~\ref{thm:lower-bound}, whose complete proof appears in \supploc{subsec:lb-combine}."`）与 L544–L545（`"yield Theorem~\ref{thm:lower-bound-fixed-rho}, whose complete proof appears in \supploc{subsec:lb-fixed-rho-proof}."`）与节首 L240–L242 重复；`Acceleration.tex` L501–L502（`"We begin with Step~2 and bound the primal-dual contraction term in~\eqref{eq:b2-prime-decomposition}."`）与 L708–L709（`"We next carry out Step~3. The following lemma bounds the change of \(\mathcal E_{k+1}\) caused by shifting the proximal center."`）依赖步骤编号。
   - 借鉴模式：`2608.19847` Section 2.3（txt L418 以吸收目标引入 `Lemma 2.8`，txt L467–L469 以 `"The Lyapunov inequality above is conditional on the iterates remaining in the regularity region. The following result uses Assumption 2.5 to verify this condition for every iteration. Theorem 2.10."` 凭前步缺口引入主定理 `Theorem 2.10`）、`2510.16827` Section 2.2.3（txt L1064 命题前一句注明证明去向）与 `2610.07750` Section 3.2（txt L324 组合前文结论引出下一引理）。
   - 具体做法：在 `Acceleration.tex` L501 与 L708 删去 `Step 2 / Step 3` 编号提示，转为直接衔接数学对象（固定 $\mathbf{z}^k$ 时的主对偶收缩项，以及控制剩余中心偏移项）；在 `LRALMFamily.tex` L514–L515 与 L544–L545 精简为只交代合并引理即得定理的收束句，不再重复已在节首 L240–L242 与 L396–L397 交代过的附录位置。
