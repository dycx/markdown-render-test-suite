# 09 - Math & LaTeX / KaTeX / MathJax Edge Cases

> **测试重点**：行内公式 `$...$` 与块级公式 `$$...$$`、LaTeX 括号定界符 `\(...\)` 与 `\[...\]`、货币美元符号防误触发、公式内下划线与星号防 Markdown 强调劫持、多行矩阵 `\\` 防反斜杠吃掉、表格/引用/列表内嵌公式、中文 `\text{}`、化学公式与错误语法容错降级。

---

## 1. 货币符号 `$` 防误触发测试（极高发 Bug）

- 两个美元价格在同一段落：苹果售价 $5，香蕉售价 $10，合计 $15。（**绝不能**把 `5，香蕉售价 ` 渲染成斜体数学公式！）
- 带小数的金额范围：预算在 $100.00 到 $250.50 之间。
- 转义美元符号：\$a + b\$ 与 价格 \$99。
- `$` 内侧带空格（Pandoc / KaTeX 规则不应触发行内公式）：$ x + y $ 与 $ 1 + 2 = 3 $。
- 行内代码中的美元符：`echo $HOME $PATH` 与 `const price = "$100";`。
- 同一行既有价格又有合法公式：花费 $10 买了满足 $E = mc^2$ 的科普书，找零 $2。

---

## 2. 行内公式与 Markdown 语法冲突

- 基础行内公式：已知 $a^2 + b^2 = c^2$，且 $\alpha + \beta = \pi$。
- **下划线防斜体冲突（头号雷区）**：$x_1 + x_2 + x_3 = \sum_{i=1}^{n} a_{i,j} \cdot b_{j,k}$
  - 检查点：如果渲染器先跑 Markdown 再跑公式，`x_1 + x_2` 中的 `_` 会被变成 `<em>`，导致公式彻底损坏！
- **星号防斜体/加粗冲突**：$f^*(x) * g^*(x) = (f * g)^*(x)$ 与 $A^{**} = A$
- **尖括号 `<` `>` 防 HTML 标签误判**：当 $0 < x < y$ 且 $a <b$ 时，$f(x) > 0$。
  - 检查点：`$a <b$` 中的 `<b` 容易被误判为 HTML `<b>` 标签导致后续文本全部变粗！
- **反斜杠与波浪线冲突**：$\{x \in \mathbb{R} \mid x \sim \mathcal{N}(0, 1)\}$
- **中英文紧邻公式（无空格）**：根据公式$E=mc^2$可得，当$v \to c$时质量趋于无穷大。
- **LaTeX 行内括号语法（LLM 极常输出）**：欧拉公式 \(e^{i\pi} + 1 = 0\) 非常优美。

---

## 3. 块级公式（Display Math）与 `\\` 换行雷区

### 3.1 标准 `$$...$$` 多行公式

$$
\int_{-\infty}^{+\infty} e^{-x^2} \, dx = \sqrt{\pi}
$$

### 3.2 单行 `$$...$$` 块级公式

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$$

### 3.3 `aligned` / `bmatrix` / `cases` 中的双反斜杠 `\\`（高发雷区）

> **检查点**：若 Markdown 解析器把 `\\` 先转义成了单 `\`，下方多行对齐、矩阵和分段函数将会**挤成一行**！

$$
\begin{aligned}
\nabla \cdot \mathbf{E} &= \frac{\rho}{\varepsilon_0} \\
\nabla \cdot \mathbf{B} &= 0 \\
\nabla \times \mathbf{E} &= -\frac{\partial \mathbf{B}}{\partial t} \\
\nabla \times \mathbf{B} &= \mu_0 \mathbf{J} + \mu_0 \varepsilon_0 \frac{\partial \mathbf{E}}{\partial t}
\end{aligned}
$$

$$
A = \begin{bmatrix}
a_{11} & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} & \cdots & a_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
a_{m1} & a_{m2} & \cdots & a_{mn}
\end{bmatrix}, \quad
|x| = \begin{cases}
x, & \text{若 } x \ge 0 \\
-x, & \text{若 } x < 0
\end{cases}
$$

### 3.4 LaTeX `\[ ... \]` 块级定界符（LLM / Pandoc 常见）

\[
\mathcal{L}(\theta) = -\frac{1}{N} \sum_{i=1}^{N} \left[ y_i \log \hat{y}_i + (1 - y_i) \log (1 - \hat{y}_i) \right]
\]

### 3.5 GitHub 原生 ```` ```math ```` 代码块语法

```math
\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}
```

### 3.6 超宽公式（测试横向滚动，防止撑破页面）

$$
(a + b)^{10} = a^{10} + 10a^9b + 45a^8b^2 + 120a^7b^3 + 210a^6b^4 + 252a^5b^5 + 210a^4b^6 + 120a^3b^7 + 45a^2b^8 + 10ab^9 + b^{10}
$$

---

## 4. 复合上下文嵌套公式（表格、引用、列表、标题）

### 标题内公式：$\lim_{n \to \infty} (1 + \frac{1}{n})^n = e$

> 引用块内的块级公式（检查每行 `>` 是否被正确剥离后再交给 KaTeX/MathJax）：
>
> $$
> P(A \mid B) = \frac{P(B \mid A) P(A)}{P(B)}
> $$

1. 列表项内的块级公式：

   $$
   \text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
   $$

2. 表格内的公式（注意绝对值 `|` 必须用 `\lvert \rvert` 或 `\|` 避免与表格列分割符冲突）：

| 名称 | 行内公式 | 说明 |
| :--- | :--- | :--- |
| 勾股定理 | $a^2 + b^2 = c^2$ | 经典平面几何 |
| 范数（含管道符风险） | $\lVert x \rVert_2 = \sqrt{\sum_i x_i^2}$ | 使用 `\lVert` 安全写法 |
| 含转义管道的条件概率 | $P(A \| B)$ | 测试表格 `\|` 与公式交互 |

---

## 5. 扩展宏（化学公式）与非法 LaTeX 容错降级

- 化学公式（若启用 `mhchem` 插件）：$\ce{2H2 + O2 -> 2H2O}$ 与 $\ce{SO4^2- + Ba^2+ -> BaSO4 v}$
- 公式编号 `\tag{}`：

$$
E = mc^2 \tag{1.1}
$$

- **故意错误的 LaTeX 语法**（验证阅读器应局部标红或回退纯文本，**绝不能白屏崩溃或中断后续内容渲染**）：
  - 未定义宏：$\nonExistentMacro{123}$
  - 缺少右花括号：$\frac{1}{2$
  - 参数不足：$\sqrt$

> ✅ 如果你能看到这一行文字，说明上方的非法 LaTeX 已被安全隔离，没有阻断整页渲染！
