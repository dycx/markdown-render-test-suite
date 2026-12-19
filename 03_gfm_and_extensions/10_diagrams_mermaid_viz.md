# 10 - Diagrams: Mermaid Suite & Visualization Fences

> **测试重点**：Mermaid 全家族图表（流程图、时序图、类图、状态图、ER 图、甘特图、饼图、思维导图、Git 图、XY 图）、中文节点与特殊符号/引号/括号/HTML 实体转义、暗黑与亮色主题对比度、多图表同页 ID 冲突、故意错误的 Mermaid 语法容错隔离，以及 PlantUML / Graphviz / GeoJSON 等扩展代码块回退表现。

---

## 1. 流程图（Flowchart）：中文、括号、引号、子图与 HTML 实体

```mermaid
flowchart TD
    A["开始：读取 .md 文件 (UTF-8)"] --> B{"是否含 Frontmatter?"}
    B -->|"是 (YAML/TOML)"| C["解析元数据 &amp; 剥离头部"]
    B -->|"否"| D["直接进入 Parser"]
    C --> D
    subgraph Core["渲染管线"]
        direction LR
        D --> E["AST 构建"]
        E --> F["HTML 消毒 (DOMPurify)"]
        F --> G["数学/图表后处理"]
    end
    G --> H(["输出最终视图"])
```

---

## 2. 时序图（Sequence Diagram）

```mermaid
sequenceDiagram
    autonumber
    actor User as 用户
    participant App as Markdown 阅读器
    participant Parser as 解析引擎
    participant Sanitizer as 安全过滤器

    User->>App: 打开文档 test.md
    App->>Parser: parse(rawMarkdown)
    Parser-->>App: AST / Raw HTML
    alt 开启安全模式
        App->>Sanitizer: sanitize(rawHtml)
        Sanitizer-->>App: Safe HTML
    else 信任本地文档
        Note over App: 仍建议拦截 script / onerror
    end
    App-->>User: 渲染页面并恢复滚动位置
```

---

## 3. 状态图（State Diagram v2）

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Parsing: 文件变更
    Parsing --> Rendering: AST 就绪
    Parsing --> Error: 语法致命错误
    Rendering --> Idle: 绘制完成
    Error --> Idle: 用户切换文档
```

---

## 4. 类图（Class Diagram）

```mermaid
classDiagram
    class Document {
        +String path
        +String rawContent
        +parse() AstNode
    }
    class AstNode {
        +String kind
        +List~AstNode~ children
    }
    class Renderer {
        <<interface>>
        +render(AstNode) String
    }
    Document --> AstNode : produces
    Renderer ..> AstNode : visits
```

---

## 5. 实体关系图（ER Diagram）

```mermaid
erDiagram
    WORKSPACE ||--o{ DOCUMENT : contains
    DOCUMENT ||--o{ HEADING : indexes
    DOCUMENT }o--o{ TAG : labeled_with
    DOCUMENT {
        string id PK
        string title
        int size_bytes
    }
```

---

## 6. 甘特图（Gantt）与饼图（Pie）

```mermaid
gantt
    title Markdown 阅读器测试计划
    dateFormat  YYYY-MM-DD
    section 核心解析
    CommonMark 652 用例   :done,    cm1, 2026-12-01, 3d
    GFM 扩展回归          :active,  cm2, after cm1, 2d
    section 扩展与性能
    Math & Mermaid       :         ex1, after cm2, 3d
    XSS 安全与大文档压测   :         ex2, after ex1, 2d
```

```mermaid
pie showData
    title 常见 Markdown 渲染缺陷分布（示意）
    "表格与管道符" : 24
    "LaTeX 公式冲突" : 22
    "列表与代码缩进" : 19
    "CJK 强调与排版" : 15
    "Mermaid/图表" : 12
    "HTML/XSS 处理" : 8
```

---

## 7. 思维导图（Mindmap）与 Git 分支图（GitGraph）

```mermaid
mindmap
  root((Markdown 测试集))
    CommonMark
      标题与分割线
      强调与转义
      列表与引用
    GFM
      表格
      任务列表
      自动链接
    现代扩展
      KaTeX / MathJax
      Mermaid
      Callouts
    安全与性能
      XSS 消毒
      ReDoS 压测
```

```mermaid
gitGraph
    commit id: "init"
    branch feat/math
    checkout feat/math
    commit id: "add katex"
    checkout main
    merge feat/math
    commit id: "release v1.0"
```

---

## 8. XY 图表（xychart-beta，验证较新 Mermaid v10/v11 支持度）

```mermaid
xychart-beta
    title "渲染耗时对比 (ms)"
    x-axis ["10KB", "50KB", "100KB", "500KB", "1MB"]
    y-axis "耗时 (ms)" 0 --> 200
    bar [4, 18, 35, 110, 185]
    line [4, 18, 35, 110, 185]
```

---

## 9. 故意错误的 Mermaid 语法（容错与隔离测试）

> **检查点**：下方的非法 Mermaid 块不应导致上面 10 个合法图表全部消失，也不应抛未捕获异常阻塞整个文档渲染；理想状态是显示友好的错误提示或回退为源码代码块。

```mermaid
flowchart TD
    A[未闭合节点 --> B((语法错误
    --> --> INVALID_TOKEN %%%
```

---

## 10. 其他常见生态图表围栏（未安装插件时应优雅回退为普通代码块）

```plantuml
@startuml
Alice -> Bob: Hello PlantUML
Bob --> Alice: Hi!
@enduml
```

```dot
digraph G {
    rankdir=LR;
    Markdown -> AST -> HTML;
}
```
