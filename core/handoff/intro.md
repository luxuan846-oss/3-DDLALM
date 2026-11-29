# 引言修订交接（2026-11-29 整合：本对话及其子对话）

**已定口径已并入 `core/PROJECT_STATUS.md` §4.5 引言条目与 `core/定位.md`，以那里为准；本文件保留第 4 节待办，待办清完后移到 `memory/archive/handoff/`。**

覆盖本对话「Intro：中心问题、标题、摘要与模型公式」及其子对话：alm-reg-survey（调研，已结束）、intro-5edits（写入与审查，已结束）、table1-redesign（表 1，进行中）。所有改动未 commit。

## 1. 引言现状（以磁盘为准）

- 小节：`Motivating examples` → `Related work`（文献与缺口，到中心问题框止）→ `Main contributions`（中心问题之后的做法与结果）→ Organization / Notation。
- 动机段逐层：多循环（Kong–Monteiro 在 (P) 的 minimax 改写上已 \(\epsilon^{-5/2}\)）→ 单循环 \(\epsilon^{-3}\) 靠参数增长 → 常数罚（首次出现处定义为与迭代次数和精度都无关）在线性约束下已实现（Zhang–Luo）→ (P) 是非线性复合问题，常数罚方法需 LICQ / 精确 prox-linear；正交约束仍 \(\epsilon^{-3}\) → 缺口 → 下界判断不了 \(\epsilon^{-3}\) 能否改进 → 中心问题框（单循环、常数罚、越过 \(\epsilon^{-3}\)、问题 (P)）。
- Main contributions 首段：\(\calL\) 改写（已删 \(\Phi\)）→ nonconvex-linear 方法与一般光滑 NC-C 方法的 \(\epsilon^{-4}\)/\(\epsilon^{-3}\) → 共同局限（总有参数随精度变化）→ 正则的成功 → 引入 \(\mathcal P_s\) 并作为一个族分析 → (Q1) 文字提问。老大已亲手改过 Q1 前文字。
- Algorithm 1（`alg:lralm`）现位于 `LRALMFamily.tex` §3，§3 开头引用它；Fast LRALM 为 Algorithm 2。
- Q2 答案段：证明新意（NAG 估计序列项、原始跟踪项、外推乘子无投影有界）；"first" 带四限定词（ALM-based、single-loop、constant penalty、Problem (P)），见第 2 节口径。
- 全稿已无 "fixed penalty"（sec34 对话已替换 §3、§4、结论）。

## 2. 已定口径（勿改回；11-29 intro-5edits 同步，以磁盘为准）

- 卖点两条：常数罚下 \(\mathcal C_\theta\) 的紧界 \(\Theta(\epsilon^{-4})\)/\(\Theta(\epsilon^{-3})\)；Fast LRALM 单循环、常数罚 \(O(\epsilon^{-5/2})\)。不写 "optimal for (P)"、不写「新阶」。
- **first 保留**："To the best of our knowledge, Fast LRALM is the first ALM-based single-loop method with a constant penalty to attain \(O(\epsilon^{-5/2})\) for Problem (P)"。ALM-based、constant penalty 不能删（MC-EGM 已有单循环 \(\epsilon^{-5/2}\)）。
- **收束句**：与多循环方法的最好阶（`kong2021accelerated`）一致，并与光滑 NC-C minimax 中 GS 的最优阶（`pan2026optimal`、`zhang2026matching`）一致；不写 "matches the best-known single-loop rate"。
- **Kong–Monteiro**：适用于 (P) 的 minimax 重构（\(h\) Lipschitz 使 \(\mathrm{dom}\,h^*\) 有界；对偶 resolvent 即 \(\mathrm{prox}_{h^*}\)；取 \(\rho_x=\rho_y=\epsilon\)）。凡列多循环 \(\epsilon^{-5/2}\) 的地方都要引它（现第 94、350、384 行）。
- **依赖 \(\epsilon\) 的对偶正则**只归给 `xu2026rada`；`pan2021efficient`、`he2024approximation` 机制未核，不用于这一说法（磁盘已删去二者在该句的引用）。
- **\(\mathcal P_s\) 不称 novel**：写作 "we introduce the regularized augmented Lagrangian"。penalty 一律 constant penalty。
- **Q1 现措辞**：With a constant penalty \(\rho\), can a linearized ALM attain \(O(\epsilon^{-3})\) without growing \(s\), and can growing \(s\) alone go beyond \(O(\epsilon^{-3})\)? 负责 `LRALMFamily.tex` 与摘要的对话需核对与 \(\mathcal C_\theta\) 定理一致。
- 不引 `hu2026fixed`（本文自身材料）、Kim 2023、Moon 2024。LSALM 的 \(h\) 为示性函数，不在 (P) 内。
- 引言不预告 \(\rho+s\)、等价性、正则出处细节；行内参数阶用文字描述；常规限定语气保留。
- PZL26 \(K=1\) 归约待定稿阶段核对（`core/PROJECT_STATUS.md` §4.5），之前只写 best known。
- intro-5edits 的交接笔记：`side-session-notes/local_10b1cc25-c132-49d8-86d0-c77f67d58bca/handoff-intro-5edits.md`。

## 3. 资料位置

- 调研：`memory/notes/project/alm-regularization-survey-20261128.md`（对比表、cannot-claim 清单、推荐引用）；`memory/notes/project/novelty-eps52-20261128.md`（\(\epsilon^{-5/2}\) 查新与 Codex 报告）；`memory/notes/project/fast-lralm-positioning-20261128.md`（卖点口径）。
- 草稿与提示词：`~/Library/Application Support/Claude/side-session-notes/local_b0885a45-dd69-4449-9e11-f125b12044b0/intro-drafts/`（均为过程稿，不再使用）。

## 4. 待办

1. **表 1 重做**：table1-redesign 子对话进行中（先给删减清单与渲染稿，老大同意后写入）。Fast LRALM 的 \(\Theta\) 只有在 `Acceleration.tex` 已有紧性 Proposition 时才写。
2. **Q1 答案段**：underbrace 中 \(c_1,c_s\) 未定义；「瓶颈来自 \(\alpha\)」一句可删（Q2 段已交代 \(\alpha\)）；Q1 文字版与 Thm 3.1/3.2 的条件是否一致未核对。
3. **版面**：表 1、图 1 与中心问题框所在页未做渲染检查。
4. **标题、摘要**：由其他对话负责；摘要 "first" 需四限定词。
5. **待核**：`pan2021efficient`、`he2024approximation` 的对偶正则机制未核原文（付费墙）；核实前不用于对偶正则的说法。
