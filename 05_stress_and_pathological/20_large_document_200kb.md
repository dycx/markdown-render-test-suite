# 20 - Large Document Rendering & Scrolling Benchmark (~200KB)

> **测试重点**：包含 105 个真实结构章节，混合中英文段落、目录锚点、代码块、表格、公式、引用、任务列表与链接。
> 用于评估：**首次打开解析耗时、DOM 内存占用、快速滚动帧率（60/120fps）、大纲树生成速度以及页内 Ctrl+F 搜索流畅度**。
> 如需测试 1MB/5MB 超大文档，可运行：`python3 scripts/generate_stress_tests.py --large-chapters 400`。

## Quick Navigation

- [Chapter 01: 渲染子系统性能分析与模块测试](#chapter-01-渲染子系统性能分析与模块测试)
- [Chapter 02: 渲染子系统性能分析与模块测试](#chapter-02-渲染子系统性能分析与模块测试)
- [Chapter 03: 渲染子系统性能分析与模块测试](#chapter-03-渲染子系统性能分析与模块测试)
- [Chapter 04: 渲染子系统性能分析与模块测试](#chapter-04-渲染子系统性能分析与模块测试)
- [Chapter 05: 渲染子系统性能分析与模块测试](#chapter-05-渲染子系统性能分析与模块测试)
- [Chapter 06: 渲染子系统性能分析与模块测试](#chapter-06-渲染子系统性能分析与模块测试)
- [Chapter 07: 渲染子系统性能分析与模块测试](#chapter-07-渲染子系统性能分析与模块测试)
- [Chapter 08: 渲染子系统性能分析与模块测试](#chapter-08-渲染子系统性能分析与模块测试)
- [Chapter 09: 渲染子系统性能分析与模块测试](#chapter-09-渲染子系统性能分析与模块测试)
- [Chapter 10: 渲染子系统性能分析与模块测试](#chapter-10-渲染子系统性能分析与模块测试)
- [Chapter 11: 渲染子系统性能分析与模块测试](#chapter-11-渲染子系统性能分析与模块测试)
- [Chapter 12: 渲染子系统性能分析与模块测试](#chapter-12-渲染子系统性能分析与模块测试)
- [Chapter 13: 渲染子系统性能分析与模块测试](#chapter-13-渲染子系统性能分析与模块测试)
- [Chapter 14: 渲染子系统性能分析与模块测试](#chapter-14-渲染子系统性能分析与模块测试)
- [Chapter 15: 渲染子系统性能分析与模块测试](#chapter-15-渲染子系统性能分析与模块测试)
- [Chapter 16: 渲染子系统性能分析与模块测试](#chapter-16-渲染子系统性能分析与模块测试)
- [Chapter 17: 渲染子系统性能分析与模块测试](#chapter-17-渲染子系统性能分析与模块测试)
- [Chapter 18: 渲染子系统性能分析与模块测试](#chapter-18-渲染子系统性能分析与模块测试)
- [Chapter 19: 渲染子系统性能分析与模块测试](#chapter-19-渲染子系统性能分析与模块测试)
- [Chapter 20: 渲染子系统性能分析与模块测试](#chapter-20-渲染子系统性能分析与模块测试)
- [Chapter 21: 渲染子系统性能分析与模块测试](#chapter-21-渲染子系统性能分析与模块测试)
- [Chapter 22: 渲染子系统性能分析与模块测试](#chapter-22-渲染子系统性能分析与模块测试)
- [Chapter 23: 渲染子系统性能分析与模块测试](#chapter-23-渲染子系统性能分析与模块测试)
- [Chapter 24: 渲染子系统性能分析与模块测试](#chapter-24-渲染子系统性能分析与模块测试)
- [Chapter 25: 渲染子系统性能分析与模块测试](#chapter-25-渲染子系统性能分析与模块测试)
- [Chapter 26: 渲染子系统性能分析与模块测试](#chapter-26-渲染子系统性能分析与模块测试)
- [Chapter 27: 渲染子系统性能分析与模块测试](#chapter-27-渲染子系统性能分析与模块测试)
- [Chapter 28: 渲染子系统性能分析与模块测试](#chapter-28-渲染子系统性能分析与模块测试)
- [Chapter 29: 渲染子系统性能分析与模块测试](#chapter-29-渲染子系统性能分析与模块测试)
- [Chapter 30: 渲染子系统性能分析与模块测试](#chapter-30-渲染子系统性能分析与模块测试)
- [Chapter 31: 渲染子系统性能分析与模块测试](#chapter-31-渲染子系统性能分析与模块测试)
- [Chapter 32: 渲染子系统性能分析与模块测试](#chapter-32-渲染子系统性能分析与模块测试)
- [Chapter 33: 渲染子系统性能分析与模块测试](#chapter-33-渲染子系统性能分析与模块测试)
- [Chapter 34: 渲染子系统性能分析与模块测试](#chapter-34-渲染子系统性能分析与模块测试)
- [Chapter 35: 渲染子系统性能分析与模块测试](#chapter-35-渲染子系统性能分析与模块测试)
- [Chapter 36: 渲染子系统性能分析与模块测试](#chapter-36-渲染子系统性能分析与模块测试)
- [Chapter 37: 渲染子系统性能分析与模块测试](#chapter-37-渲染子系统性能分析与模块测试)
- [Chapter 38: 渲染子系统性能分析与模块测试](#chapter-38-渲染子系统性能分析与模块测试)
- [Chapter 39: 渲染子系统性能分析与模块测试](#chapter-39-渲染子系统性能分析与模块测试)
- [Chapter 40: 渲染子系统性能分析与模块测试](#chapter-40-渲染子系统性能分析与模块测试)
- [Chapter 41: 渲染子系统性能分析与模块测试](#chapter-41-渲染子系统性能分析与模块测试)
- [Chapter 42: 渲染子系统性能分析与模块测试](#chapter-42-渲染子系统性能分析与模块测试)
- [Chapter 43: 渲染子系统性能分析与模块测试](#chapter-43-渲染子系统性能分析与模块测试)
- [Chapter 44: 渲染子系统性能分析与模块测试](#chapter-44-渲染子系统性能分析与模块测试)
- [Chapter 45: 渲染子系统性能分析与模块测试](#chapter-45-渲染子系统性能分析与模块测试)
- [Chapter 46: 渲染子系统性能分析与模块测试](#chapter-46-渲染子系统性能分析与模块测试)
- [Chapter 47: 渲染子系统性能分析与模块测试](#chapter-47-渲染子系统性能分析与模块测试)
- [Chapter 48: 渲染子系统性能分析与模块测试](#chapter-48-渲染子系统性能分析与模块测试)
- [Chapter 49: 渲染子系统性能分析与模块测试](#chapter-49-渲染子系统性能分析与模块测试)
- [Chapter 50: 渲染子系统性能分析与模块测试](#chapter-50-渲染子系统性能分析与模块测试)
- [Chapter 51: 渲染子系统性能分析与模块测试](#chapter-51-渲染子系统性能分析与模块测试)
- [Chapter 52: 渲染子系统性能分析与模块测试](#chapter-52-渲染子系统性能分析与模块测试)
- [Chapter 53: 渲染子系统性能分析与模块测试](#chapter-53-渲染子系统性能分析与模块测试)
- [Chapter 54: 渲染子系统性能分析与模块测试](#chapter-54-渲染子系统性能分析与模块测试)
- [Chapter 55: 渲染子系统性能分析与模块测试](#chapter-55-渲染子系统性能分析与模块测试)
- [Chapter 56: 渲染子系统性能分析与模块测试](#chapter-56-渲染子系统性能分析与模块测试)
- [Chapter 57: 渲染子系统性能分析与模块测试](#chapter-57-渲染子系统性能分析与模块测试)
- [Chapter 58: 渲染子系统性能分析与模块测试](#chapter-58-渲染子系统性能分析与模块测试)
- [Chapter 59: 渲染子系统性能分析与模块测试](#chapter-59-渲染子系统性能分析与模块测试)
- [Chapter 60: 渲染子系统性能分析与模块测试](#chapter-60-渲染子系统性能分析与模块测试)
- [Chapter 61: 渲染子系统性能分析与模块测试](#chapter-61-渲染子系统性能分析与模块测试)
- [Chapter 62: 渲染子系统性能分析与模块测试](#chapter-62-渲染子系统性能分析与模块测试)
- [Chapter 63: 渲染子系统性能分析与模块测试](#chapter-63-渲染子系统性能分析与模块测试)
- [Chapter 64: 渲染子系统性能分析与模块测试](#chapter-64-渲染子系统性能分析与模块测试)
- [Chapter 65: 渲染子系统性能分析与模块测试](#chapter-65-渲染子系统性能分析与模块测试)
- [Chapter 66: 渲染子系统性能分析与模块测试](#chapter-66-渲染子系统性能分析与模块测试)
- [Chapter 67: 渲染子系统性能分析与模块测试](#chapter-67-渲染子系统性能分析与模块测试)
- [Chapter 68: 渲染子系统性能分析与模块测试](#chapter-68-渲染子系统性能分析与模块测试)
- [Chapter 69: 渲染子系统性能分析与模块测试](#chapter-69-渲染子系统性能分析与模块测试)
- [Chapter 70: 渲染子系统性能分析与模块测试](#chapter-70-渲染子系统性能分析与模块测试)
- [Chapter 71: 渲染子系统性能分析与模块测试](#chapter-71-渲染子系统性能分析与模块测试)
- [Chapter 72: 渲染子系统性能分析与模块测试](#chapter-72-渲染子系统性能分析与模块测试)
- [Chapter 73: 渲染子系统性能分析与模块测试](#chapter-73-渲染子系统性能分析与模块测试)
- [Chapter 74: 渲染子系统性能分析与模块测试](#chapter-74-渲染子系统性能分析与模块测试)
- [Chapter 75: 渲染子系统性能分析与模块测试](#chapter-75-渲染子系统性能分析与模块测试)
- [Chapter 76: 渲染子系统性能分析与模块测试](#chapter-76-渲染子系统性能分析与模块测试)
- [Chapter 77: 渲染子系统性能分析与模块测试](#chapter-77-渲染子系统性能分析与模块测试)
- [Chapter 78: 渲染子系统性能分析与模块测试](#chapter-78-渲染子系统性能分析与模块测试)
- [Chapter 79: 渲染子系统性能分析与模块测试](#chapter-79-渲染子系统性能分析与模块测试)
- [Chapter 80: 渲染子系统性能分析与模块测试](#chapter-80-渲染子系统性能分析与模块测试)
- [Chapter 81: 渲染子系统性能分析与模块测试](#chapter-81-渲染子系统性能分析与模块测试)
- [Chapter 82: 渲染子系统性能分析与模块测试](#chapter-82-渲染子系统性能分析与模块测试)
- [Chapter 83: 渲染子系统性能分析与模块测试](#chapter-83-渲染子系统性能分析与模块测试)
- [Chapter 84: 渲染子系统性能分析与模块测试](#chapter-84-渲染子系统性能分析与模块测试)
- [Chapter 85: 渲染子系统性能分析与模块测试](#chapter-85-渲染子系统性能分析与模块测试)
- [Chapter 86: 渲染子系统性能分析与模块测试](#chapter-86-渲染子系统性能分析与模块测试)
- [Chapter 87: 渲染子系统性能分析与模块测试](#chapter-87-渲染子系统性能分析与模块测试)
- [Chapter 88: 渲染子系统性能分析与模块测试](#chapter-88-渲染子系统性能分析与模块测试)
- [Chapter 89: 渲染子系统性能分析与模块测试](#chapter-89-渲染子系统性能分析与模块测试)
- [Chapter 90: 渲染子系统性能分析与模块测试](#chapter-90-渲染子系统性能分析与模块测试)
- [Chapter 91: 渲染子系统性能分析与模块测试](#chapter-91-渲染子系统性能分析与模块测试)
- [Chapter 92: 渲染子系统性能分析与模块测试](#chapter-92-渲染子系统性能分析与模块测试)
- [Chapter 93: 渲染子系统性能分析与模块测试](#chapter-93-渲染子系统性能分析与模块测试)
- [Chapter 94: 渲染子系统性能分析与模块测试](#chapter-94-渲染子系统性能分析与模块测试)
- [Chapter 95: 渲染子系统性能分析与模块测试](#chapter-95-渲染子系统性能分析与模块测试)
- [Chapter 96: 渲染子系统性能分析与模块测试](#chapter-96-渲染子系统性能分析与模块测试)
- [Chapter 97: 渲染子系统性能分析与模块测试](#chapter-97-渲染子系统性能分析与模块测试)
- [Chapter 98: 渲染子系统性能分析与模块测试](#chapter-98-渲染子系统性能分析与模块测试)
- [Chapter 99: 渲染子系统性能分析与模块测试](#chapter-99-渲染子系统性能分析与模块测试)
- [Chapter 100: 渲染子系统性能分析与模块测试](#chapter-100-渲染子系统性能分析与模块测试)
- [Chapter 101: 渲染子系统性能分析与模块测试](#chapter-101-渲染子系统性能分析与模块测试)
- [Chapter 102: 渲染子系统性能分析与模块测试](#chapter-102-渲染子系统性能分析与模块测试)
- [Chapter 103: 渲染子系统性能分析与模块测试](#chapter-103-渲染子系统性能分析与模块测试)
- [Chapter 104: 渲染子系统性能分析与模块测试](#chapter-104-渲染子系统性能分析与模块测试)
- [Chapter 105: 渲染子系统性能分析与模块测试](#chapter-105-渲染子系统性能分析与模块测试)

---

## Chapter 01: 渲染子系统性能分析与模块测试

在第 **1** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_1`、~~旧版本废弃特性~~ 以及 [参考文档 1](https://example.com/docs/chapter-1)。
当单页价格从 $1.00 增长到 $11.50 时，数学吞吐量仍需满足 $T_{1} = \frac{N_{1}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 1 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 1.1 模块任务与配置清单

- [x] 完成第 1 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #1）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 1.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 1.b：测试长路径 `/workspace/modules/renderer/chunk_001/pipeline.ts`

### 1.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.1) | 13.4 ms | 4.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.1) | 19.0 ms | 6.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.1) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 1.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter01(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 1;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{1}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 02: 渲染子系统性能分析与模块测试

在第 **2** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_2`、~~旧版本废弃特性~~ 以及 [参考文档 2](https://example.com/docs/chapter-2)。
当单页价格从 $2.00 增长到 $12.50 时，数学吞吐量仍需满足 $T_{2} = \frac{N_{2}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 2 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 2.1 模块任务与配置清单

- [x] 完成第 2 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #2）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 2.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 2.b：测试长路径 `/workspace/modules/renderer/chunk_002/pipeline.ts`

### 2.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.2) | 14.4 ms | 5.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.2) | 20.0 ms | 7.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.2) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 2.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter02(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 2;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{2}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 03: 渲染子系统性能分析与模块测试

在第 **3** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_3`、~~旧版本废弃特性~~ 以及 [参考文档 3](https://example.com/docs/chapter-3)。
当单页价格从 $3.00 增长到 $13.50 时，数学吞吐量仍需满足 $T_{3} = \frac{N_{3}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 3 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 3.1 模块任务与配置清单

- [x] 完成第 3 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #3）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 3.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 3.b：测试长路径 `/workspace/modules/renderer/chunk_003/pipeline.ts`

### 3.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.3) | 15.4 ms | 6.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.3) | 21.0 ms | 8.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.3) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 3.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter03(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 3;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{3}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 04: 渲染子系统性能分析与模块测试

在第 **4** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_4`、~~旧版本废弃特性~~ 以及 [参考文档 4](https://example.com/docs/chapter-4)。
当单页价格从 $4.00 增长到 $14.50 时，数学吞吐量仍需满足 $T_{4} = \frac{N_{4}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 4 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 4.1 模块任务与配置清单

- [x] 完成第 4 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #4）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 4.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 4.b：测试长路径 `/workspace/modules/renderer/chunk_004/pipeline.ts`

### 4.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.4) | 16.4 ms | 3.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.4) | 22.0 ms | 9.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.4) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 4.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter04(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 4;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{4}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 05: 渲染子系统性能分析与模块测试

在第 **5** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_5`、~~旧版本废弃特性~~ 以及 [参考文档 5](https://example.com/docs/chapter-5)。
当单页价格从 $5.00 增长到 $15.50 时，数学吞吐量仍需满足 $T_{5} = \frac{N_{5}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 5 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 5.1 模块任务与配置清单

- [x] 完成第 5 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #5）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 5.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 5.b：测试长路径 `/workspace/modules/renderer/chunk_005/pipeline.ts`

### 5.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.5) | 17.4 ms | 4.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.5) | 23.0 ms | 5.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.5) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 5.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter05(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 5;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{5}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 06: 渲染子系统性能分析与模块测试

在第 **6** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_6`、~~旧版本废弃特性~~ 以及 [参考文档 6](https://example.com/docs/chapter-6)。
当单页价格从 $6.00 增长到 $16.50 时，数学吞吐量仍需满足 $T_{6} = \frac{N_{6}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 6 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 6.1 模块任务与配置清单

- [x] 完成第 6 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #6）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 6.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 6.b：测试长路径 `/workspace/modules/renderer/chunk_006/pipeline.ts`

### 6.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.6) | 18.4 ms | 5.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.6) | 24.0 ms | 6.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.6) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 6.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter06(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 6;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{6}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 07: 渲染子系统性能分析与模块测试

在第 **7** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_7`、~~旧版本废弃特性~~ 以及 [参考文档 7](https://example.com/docs/chapter-7)。
当单页价格从 $7.00 增长到 $17.50 时，数学吞吐量仍需满足 $T_{7} = \frac{N_{7}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 7 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 7.1 模块任务与配置清单

- [x] 完成第 7 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #7）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 7.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 7.b：测试长路径 `/workspace/modules/renderer/chunk_007/pipeline.ts`

### 7.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.7) | 19.4 ms | 6.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.7) | 25.0 ms | 7.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.7) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 7.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter07(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 7;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{7}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 08: 渲染子系统性能分析与模块测试

在第 **8** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_8`、~~旧版本废弃特性~~ 以及 [参考文档 8](https://example.com/docs/chapter-8)。
当单页价格从 $8.00 增长到 $18.50 时，数学吞吐量仍需满足 $T_{8} = \frac{N_{8}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 8 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 8.1 模块任务与配置清单

- [x] 完成第 8 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #8）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 8.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 8.b：测试长路径 `/workspace/modules/renderer/chunk_008/pipeline.ts`

### 8.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.8) | 20.4 ms | 3.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.8) | 26.0 ms | 8.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.8) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 8.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter08(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 8;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{8}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 09: 渲染子系统性能分析与模块测试

在第 **9** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_9`、~~旧版本废弃特性~~ 以及 [参考文档 9](https://example.com/docs/chapter-9)。
当单页价格从 $9.00 增长到 $19.50 时，数学吞吐量仍需满足 $T_{9} = \frac{N_{9}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 9 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 9.1 模块任务与配置清单

- [x] 完成第 9 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #9）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 9.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 9.b：测试长路径 `/workspace/modules/renderer/chunk_009/pipeline.ts`

### 9.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.9) | 12.4 ms | 4.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.9) | 27.0 ms | 9.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.9) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 9.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter09(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 9;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{9}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 10: 渲染子系统性能分析与模块测试

在第 **10** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_10`、~~旧版本废弃特性~~ 以及 [参考文档 10](https://example.com/docs/chapter-10)。
当单页价格从 $10.00 增长到 $20.50 时，数学吞吐量仍需满足 $T_{10} = \frac{N_{10}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 10 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 10.1 模块任务与配置清单

- [x] 完成第 10 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #10）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 10.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 10.b：测试长路径 `/workspace/modules/renderer/chunk_010/pipeline.ts`

### 10.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.10) | 13.4 ms | 5.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.10) | 28.0 ms | 5.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.10) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 10.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter10(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 10;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{10}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 11: 渲染子系统性能分析与模块测试

在第 **11** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_11`、~~旧版本废弃特性~~ 以及 [参考文档 11](https://example.com/docs/chapter-11)。
当单页价格从 $11.00 增长到 $21.50 时，数学吞吐量仍需满足 $T_{11} = \frac{N_{11}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 11 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 11.1 模块任务与配置清单

- [x] 完成第 11 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #11）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 11.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 11.b：测试长路径 `/workspace/modules/renderer/chunk_011/pipeline.ts`

### 11.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.11) | 14.4 ms | 6.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.11) | 18.0 ms | 6.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.11) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 11.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter11(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 11;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{11}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 12: 渲染子系统性能分析与模块测试

在第 **12** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_12`、~~旧版本废弃特性~~ 以及 [参考文档 12](https://example.com/docs/chapter-12)。
当单页价格从 $12.00 增长到 $22.50 时，数学吞吐量仍需满足 $T_{12} = \frac{N_{12}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 12 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 12.1 模块任务与配置清单

- [x] 完成第 12 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #12）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 12.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 12.b：测试长路径 `/workspace/modules/renderer/chunk_012/pipeline.ts`

### 12.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.12) | 15.4 ms | 3.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.12) | 19.0 ms | 7.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.12) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 12.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter12(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 12;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{12}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 13: 渲染子系统性能分析与模块测试

在第 **13** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_13`、~~旧版本废弃特性~~ 以及 [参考文档 13](https://example.com/docs/chapter-13)。
当单页价格从 $13.00 增长到 $23.50 时，数学吞吐量仍需满足 $T_{13} = \frac{N_{13}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 13 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 13.1 模块任务与配置清单

- [x] 完成第 13 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #13）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 13.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 13.b：测试长路径 `/workspace/modules/renderer/chunk_013/pipeline.ts`

### 13.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.13) | 16.4 ms | 4.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.13) | 20.0 ms | 8.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.13) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 13.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter13(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 13;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{13}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 14: 渲染子系统性能分析与模块测试

在第 **14** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_14`、~~旧版本废弃特性~~ 以及 [参考文档 14](https://example.com/docs/chapter-14)。
当单页价格从 $14.00 增长到 $24.50 时，数学吞吐量仍需满足 $T_{14} = \frac{N_{14}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 14 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 14.1 模块任务与配置清单

- [x] 完成第 14 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #14）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 14.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 14.b：测试长路径 `/workspace/modules/renderer/chunk_014/pipeline.ts`

### 14.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.14) | 17.4 ms | 5.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.14) | 21.0 ms | 9.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.14) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 14.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter14(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 14;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{14}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 15: 渲染子系统性能分析与模块测试

在第 **15** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_15`、~~旧版本废弃特性~~ 以及 [参考文档 15](https://example.com/docs/chapter-15)。
当单页价格从 $15.00 增长到 $25.50 时，数学吞吐量仍需满足 $T_{15} = \frac{N_{15}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 15 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 15.1 模块任务与配置清单

- [x] 完成第 15 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #15）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 15.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 15.b：测试长路径 `/workspace/modules/renderer/chunk_015/pipeline.ts`

### 15.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.15) | 18.4 ms | 6.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.15) | 22.0 ms | 5.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.15) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 15.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter15(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 15;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{15}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 16: 渲染子系统性能分析与模块测试

在第 **16** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_16`、~~旧版本废弃特性~~ 以及 [参考文档 16](https://example.com/docs/chapter-16)。
当单页价格从 $16.00 增长到 $26.50 时，数学吞吐量仍需满足 $T_{16} = \frac{N_{16}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 16 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 16.1 模块任务与配置清单

- [x] 完成第 16 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #16）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 16.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 16.b：测试长路径 `/workspace/modules/renderer/chunk_016/pipeline.ts`

### 16.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.16) | 19.4 ms | 3.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.16) | 23.0 ms | 6.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.16) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 16.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter16(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 16;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{16}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 17: 渲染子系统性能分析与模块测试

在第 **17** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_17`、~~旧版本废弃特性~~ 以及 [参考文档 17](https://example.com/docs/chapter-17)。
当单页价格从 $17.00 增长到 $27.50 时，数学吞吐量仍需满足 $T_{17} = \frac{N_{17}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 17 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 17.1 模块任务与配置清单

- [x] 完成第 17 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #17）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 17.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 17.b：测试长路径 `/workspace/modules/renderer/chunk_017/pipeline.ts`

### 17.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.17) | 20.4 ms | 4.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.17) | 24.0 ms | 7.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.17) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 17.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter17(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 17;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{17}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 18: 渲染子系统性能分析与模块测试

在第 **18** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_18`、~~旧版本废弃特性~~ 以及 [参考文档 18](https://example.com/docs/chapter-18)。
当单页价格从 $18.00 增长到 $28.50 时，数学吞吐量仍需满足 $T_{18} = \frac{N_{18}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 18 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 18.1 模块任务与配置清单

- [x] 完成第 18 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #18）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 18.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 18.b：测试长路径 `/workspace/modules/renderer/chunk_018/pipeline.ts`

### 18.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.18) | 12.4 ms | 5.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.18) | 25.0 ms | 8.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.18) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 18.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter18(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 18;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{18}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 19: 渲染子系统性能分析与模块测试

在第 **19** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_19`、~~旧版本废弃特性~~ 以及 [参考文档 19](https://example.com/docs/chapter-19)。
当单页价格从 $19.00 增长到 $29.50 时，数学吞吐量仍需满足 $T_{19} = \frac{N_{19}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 19 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 19.1 模块任务与配置清单

- [x] 完成第 19 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #19）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 19.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 19.b：测试长路径 `/workspace/modules/renderer/chunk_019/pipeline.ts`

### 19.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.19) | 13.4 ms | 6.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.19) | 26.0 ms | 9.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.19) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 19.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter19(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 19;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{19}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 20: 渲染子系统性能分析与模块测试

在第 **20** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_20`、~~旧版本废弃特性~~ 以及 [参考文档 20](https://example.com/docs/chapter-20)。
当单页价格从 $20.00 增长到 $30.50 时，数学吞吐量仍需满足 $T_{20} = \frac{N_{20}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 20 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 20.1 模块任务与配置清单

- [x] 完成第 20 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #20）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 20.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 20.b：测试长路径 `/workspace/modules/renderer/chunk_020/pipeline.ts`

### 20.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.20) | 14.4 ms | 3.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.20) | 27.0 ms | 5.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.20) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 20.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter20(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 20;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{20}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 21: 渲染子系统性能分析与模块测试

在第 **21** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_21`、~~旧版本废弃特性~~ 以及 [参考文档 21](https://example.com/docs/chapter-21)。
当单页价格从 $21.00 增长到 $31.50 时，数学吞吐量仍需满足 $T_{21} = \frac{N_{21}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 21 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 21.1 模块任务与配置清单

- [x] 完成第 21 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #21）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 21.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 21.b：测试长路径 `/workspace/modules/renderer/chunk_021/pipeline.ts`

### 21.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.21) | 15.4 ms | 4.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.21) | 28.0 ms | 6.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.21) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 21.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter21(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 21;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{21}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 22: 渲染子系统性能分析与模块测试

在第 **22** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_22`、~~旧版本废弃特性~~ 以及 [参考文档 22](https://example.com/docs/chapter-22)。
当单页价格从 $22.00 增长到 $32.50 时，数学吞吐量仍需满足 $T_{22} = \frac{N_{22}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 22 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 22.1 模块任务与配置清单

- [x] 完成第 22 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #22）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 22.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 22.b：测试长路径 `/workspace/modules/renderer/chunk_022/pipeline.ts`

### 22.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.22) | 16.4 ms | 5.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.22) | 18.0 ms | 7.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.22) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 22.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter22(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 22;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{22}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 23: 渲染子系统性能分析与模块测试

在第 **23** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_23`、~~旧版本废弃特性~~ 以及 [参考文档 23](https://example.com/docs/chapter-23)。
当单页价格从 $23.00 增长到 $33.50 时，数学吞吐量仍需满足 $T_{23} = \frac{N_{23}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 23 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 23.1 模块任务与配置清单

- [x] 完成第 23 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #23）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 23.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 23.b：测试长路径 `/workspace/modules/renderer/chunk_023/pipeline.ts`

### 23.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.23) | 17.4 ms | 6.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.23) | 19.0 ms | 8.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.23) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 23.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter23(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 23;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{23}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 24: 渲染子系统性能分析与模块测试

在第 **24** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_24`、~~旧版本废弃特性~~ 以及 [参考文档 24](https://example.com/docs/chapter-24)。
当单页价格从 $24.00 增长到 $34.50 时，数学吞吐量仍需满足 $T_{24} = \frac{N_{24}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 24 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 24.1 模块任务与配置清单

- [x] 完成第 24 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #24）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 24.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 24.b：测试长路径 `/workspace/modules/renderer/chunk_024/pipeline.ts`

### 24.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.24) | 18.4 ms | 3.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.24) | 20.0 ms | 9.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.24) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 24.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter24(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 24;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{24}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 25: 渲染子系统性能分析与模块测试

在第 **25** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_25`、~~旧版本废弃特性~~ 以及 [参考文档 25](https://example.com/docs/chapter-25)。
当单页价格从 $25.00 增长到 $35.50 时，数学吞吐量仍需满足 $T_{25} = \frac{N_{25}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 25 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 25.1 模块任务与配置清单

- [x] 完成第 25 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #25）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 25.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 25.b：测试长路径 `/workspace/modules/renderer/chunk_025/pipeline.ts`

### 25.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.25) | 19.4 ms | 4.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.25) | 21.0 ms | 5.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.25) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 25.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter25(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 25;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{25}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 26: 渲染子系统性能分析与模块测试

在第 **26** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_26`、~~旧版本废弃特性~~ 以及 [参考文档 26](https://example.com/docs/chapter-26)。
当单页价格从 $26.00 增长到 $36.50 时，数学吞吐量仍需满足 $T_{26} = \frac{N_{26}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 26 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 26.1 模块任务与配置清单

- [x] 完成第 26 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #26）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 26.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 26.b：测试长路径 `/workspace/modules/renderer/chunk_026/pipeline.ts`

### 26.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.26) | 20.4 ms | 5.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.26) | 22.0 ms | 6.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.26) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 26.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter26(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 26;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{26}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 27: 渲染子系统性能分析与模块测试

在第 **27** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_27`、~~旧版本废弃特性~~ 以及 [参考文档 27](https://example.com/docs/chapter-27)。
当单页价格从 $27.00 增长到 $37.50 时，数学吞吐量仍需满足 $T_{27} = \frac{N_{27}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 27 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 27.1 模块任务与配置清单

- [x] 完成第 27 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #27）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 27.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 27.b：测试长路径 `/workspace/modules/renderer/chunk_027/pipeline.ts`

### 27.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.27) | 12.4 ms | 6.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.27) | 23.0 ms | 7.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.27) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 27.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter27(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 27;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{27}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 28: 渲染子系统性能分析与模块测试

在第 **28** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_28`、~~旧版本废弃特性~~ 以及 [参考文档 28](https://example.com/docs/chapter-28)。
当单页价格从 $28.00 增长到 $38.50 时，数学吞吐量仍需满足 $T_{28} = \frac{N_{28}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 28 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 28.1 模块任务与配置清单

- [x] 完成第 28 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #28）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 28.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 28.b：测试长路径 `/workspace/modules/renderer/chunk_028/pipeline.ts`

### 28.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.28) | 13.4 ms | 3.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.28) | 24.0 ms | 8.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.28) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 28.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter28(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 28;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{28}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 29: 渲染子系统性能分析与模块测试

在第 **29** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_29`、~~旧版本废弃特性~~ 以及 [参考文档 29](https://example.com/docs/chapter-29)。
当单页价格从 $29.00 增长到 $39.50 时，数学吞吐量仍需满足 $T_{29} = \frac{N_{29}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 29 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 29.1 模块任务与配置清单

- [x] 完成第 29 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #29）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 29.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 29.b：测试长路径 `/workspace/modules/renderer/chunk_029/pipeline.ts`

### 29.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.29) | 14.4 ms | 4.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.29) | 25.0 ms | 9.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.29) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 29.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter29(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 29;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{29}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 30: 渲染子系统性能分析与模块测试

在第 **30** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_30`、~~旧版本废弃特性~~ 以及 [参考文档 30](https://example.com/docs/chapter-30)。
当单页价格从 $30.00 增长到 $40.50 时，数学吞吐量仍需满足 $T_{30} = \frac{N_{30}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 30 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 30.1 模块任务与配置清单

- [x] 完成第 30 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #30）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 30.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 30.b：测试长路径 `/workspace/modules/renderer/chunk_030/pipeline.ts`

### 30.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.30) | 15.4 ms | 5.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.30) | 26.0 ms | 5.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.30) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 30.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter30(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 30;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{30}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 31: 渲染子系统性能分析与模块测试

在第 **31** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_31`、~~旧版本废弃特性~~ 以及 [参考文档 31](https://example.com/docs/chapter-31)。
当单页价格从 $31.00 增长到 $41.50 时，数学吞吐量仍需满足 $T_{31} = \frac{N_{31}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 31 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 31.1 模块任务与配置清单

- [x] 完成第 31 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #31）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 31.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 31.b：测试长路径 `/workspace/modules/renderer/chunk_031/pipeline.ts`

### 31.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.31) | 16.4 ms | 6.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.31) | 27.0 ms | 6.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.31) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 31.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter31(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 31;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{31}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 32: 渲染子系统性能分析与模块测试

在第 **32** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_32`、~~旧版本废弃特性~~ 以及 [参考文档 32](https://example.com/docs/chapter-32)。
当单页价格从 $32.00 增长到 $42.50 时，数学吞吐量仍需满足 $T_{32} = \frac{N_{32}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 32 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 32.1 模块任务与配置清单

- [x] 完成第 32 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #32）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 32.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 32.b：测试长路径 `/workspace/modules/renderer/chunk_032/pipeline.ts`

### 32.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.32) | 17.4 ms | 3.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.32) | 28.0 ms | 7.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.32) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 32.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter32(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 32;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{32}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 33: 渲染子系统性能分析与模块测试

在第 **33** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_33`、~~旧版本废弃特性~~ 以及 [参考文档 33](https://example.com/docs/chapter-33)。
当单页价格从 $33.00 增长到 $43.50 时，数学吞吐量仍需满足 $T_{33} = \frac{N_{33}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 33 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 33.1 模块任务与配置清单

- [x] 完成第 33 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #33）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 33.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 33.b：测试长路径 `/workspace/modules/renderer/chunk_033/pipeline.ts`

### 33.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.33) | 18.4 ms | 4.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.33) | 18.0 ms | 8.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.33) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 33.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter33(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 33;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{33}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 34: 渲染子系统性能分析与模块测试

在第 **34** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_34`、~~旧版本废弃特性~~ 以及 [参考文档 34](https://example.com/docs/chapter-34)。
当单页价格从 $34.00 增长到 $44.50 时，数学吞吐量仍需满足 $T_{34} = \frac{N_{34}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 34 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 34.1 模块任务与配置清单

- [x] 完成第 34 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #34）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 34.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 34.b：测试长路径 `/workspace/modules/renderer/chunk_034/pipeline.ts`

### 34.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.34) | 19.4 ms | 5.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.34) | 19.0 ms | 9.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.34) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 34.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter34(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 34;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{34}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 35: 渲染子系统性能分析与模块测试

在第 **35** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_35`、~~旧版本废弃特性~~ 以及 [参考文档 35](https://example.com/docs/chapter-35)。
当单页价格从 $35.00 增长到 $45.50 时，数学吞吐量仍需满足 $T_{35} = \frac{N_{35}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 35 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 35.1 模块任务与配置清单

- [x] 完成第 35 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #35）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 35.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 35.b：测试长路径 `/workspace/modules/renderer/chunk_035/pipeline.ts`

### 35.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.35) | 20.4 ms | 6.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.35) | 20.0 ms | 5.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.35) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 35.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter35(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 35;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{35}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 36: 渲染子系统性能分析与模块测试

在第 **36** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_36`、~~旧版本废弃特性~~ 以及 [参考文档 36](https://example.com/docs/chapter-36)。
当单页价格从 $36.00 增长到 $46.50 时，数学吞吐量仍需满足 $T_{36} = \frac{N_{36}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 36 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 36.1 模块任务与配置清单

- [x] 完成第 36 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #36）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 36.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 36.b：测试长路径 `/workspace/modules/renderer/chunk_036/pipeline.ts`

### 36.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.36) | 12.4 ms | 3.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.36) | 21.0 ms | 6.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.36) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 36.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter36(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 36;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{36}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 37: 渲染子系统性能分析与模块测试

在第 **37** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_37`、~~旧版本废弃特性~~ 以及 [参考文档 37](https://example.com/docs/chapter-37)。
当单页价格从 $37.00 增长到 $47.50 时，数学吞吐量仍需满足 $T_{37} = \frac{N_{37}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 37 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 37.1 模块任务与配置清单

- [x] 完成第 37 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #37）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 37.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 37.b：测试长路径 `/workspace/modules/renderer/chunk_037/pipeline.ts`

### 37.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.37) | 13.4 ms | 4.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.37) | 22.0 ms | 7.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.37) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 37.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter37(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 37;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{37}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 38: 渲染子系统性能分析与模块测试

在第 **38** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_38`、~~旧版本废弃特性~~ 以及 [参考文档 38](https://example.com/docs/chapter-38)。
当单页价格从 $38.00 增长到 $48.50 时，数学吞吐量仍需满足 $T_{38} = \frac{N_{38}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 38 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 38.1 模块任务与配置清单

- [x] 完成第 38 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #38）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 38.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 38.b：测试长路径 `/workspace/modules/renderer/chunk_038/pipeline.ts`

### 38.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.38) | 14.4 ms | 5.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.38) | 23.0 ms | 8.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.38) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 38.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter38(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 38;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{38}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 39: 渲染子系统性能分析与模块测试

在第 **39** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_39`、~~旧版本废弃特性~~ 以及 [参考文档 39](https://example.com/docs/chapter-39)。
当单页价格从 $39.00 增长到 $49.50 时，数学吞吐量仍需满足 $T_{39} = \frac{N_{39}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 39 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 39.1 模块任务与配置清单

- [x] 完成第 39 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #39）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 39.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 39.b：测试长路径 `/workspace/modules/renderer/chunk_039/pipeline.ts`

### 39.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.39) | 15.4 ms | 6.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.39) | 24.0 ms | 9.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.39) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 39.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter39(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 39;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{39}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 40: 渲染子系统性能分析与模块测试

在第 **40** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_40`、~~旧版本废弃特性~~ 以及 [参考文档 40](https://example.com/docs/chapter-40)。
当单页价格从 $40.00 增长到 $50.50 时，数学吞吐量仍需满足 $T_{40} = \frac{N_{40}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 40 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 40.1 模块任务与配置清单

- [x] 完成第 40 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #40）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 40.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 40.b：测试长路径 `/workspace/modules/renderer/chunk_040/pipeline.ts`

### 40.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.40) | 16.4 ms | 3.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.40) | 25.0 ms | 5.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.40) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 40.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter40(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 40;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{40}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 41: 渲染子系统性能分析与模块测试

在第 **41** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_41`、~~旧版本废弃特性~~ 以及 [参考文档 41](https://example.com/docs/chapter-41)。
当单页价格从 $41.00 增长到 $51.50 时，数学吞吐量仍需满足 $T_{41} = \frac{N_{41}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 41 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 41.1 模块任务与配置清单

- [x] 完成第 41 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #41）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 41.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 41.b：测试长路径 `/workspace/modules/renderer/chunk_041/pipeline.ts`

### 41.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.41) | 17.4 ms | 4.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.41) | 26.0 ms | 6.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.41) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 41.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter41(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 41;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{41}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 42: 渲染子系统性能分析与模块测试

在第 **42** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_42`、~~旧版本废弃特性~~ 以及 [参考文档 42](https://example.com/docs/chapter-42)。
当单页价格从 $42.00 增长到 $52.50 时，数学吞吐量仍需满足 $T_{42} = \frac{N_{42}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 42 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 42.1 模块任务与配置清单

- [x] 完成第 42 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #42）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 42.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 42.b：测试长路径 `/workspace/modules/renderer/chunk_042/pipeline.ts`

### 42.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.42) | 18.4 ms | 5.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.42) | 27.0 ms | 7.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.42) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 42.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter42(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 42;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{42}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 43: 渲染子系统性能分析与模块测试

在第 **43** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_43`、~~旧版本废弃特性~~ 以及 [参考文档 43](https://example.com/docs/chapter-43)。
当单页价格从 $43.00 增长到 $53.50 时，数学吞吐量仍需满足 $T_{43} = \frac{N_{43}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 43 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 43.1 模块任务与配置清单

- [x] 完成第 43 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #43）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 43.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 43.b：测试长路径 `/workspace/modules/renderer/chunk_043/pipeline.ts`

### 43.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.43) | 19.4 ms | 6.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.43) | 28.0 ms | 8.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.43) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 43.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter43(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 43;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{43}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 44: 渲染子系统性能分析与模块测试

在第 **44** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_44`、~~旧版本废弃特性~~ 以及 [参考文档 44](https://example.com/docs/chapter-44)。
当单页价格从 $44.00 增长到 $54.50 时，数学吞吐量仍需满足 $T_{44} = \frac{N_{44}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 44 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 44.1 模块任务与配置清单

- [x] 完成第 44 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #44）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 44.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 44.b：测试长路径 `/workspace/modules/renderer/chunk_044/pipeline.ts`

### 44.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.44) | 20.4 ms | 3.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.44) | 18.0 ms | 9.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.44) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 44.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter44(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 44;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{44}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 45: 渲染子系统性能分析与模块测试

在第 **45** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_45`、~~旧版本废弃特性~~ 以及 [参考文档 45](https://example.com/docs/chapter-45)。
当单页价格从 $45.00 增长到 $55.50 时，数学吞吐量仍需满足 $T_{45} = \frac{N_{45}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 45 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 45.1 模块任务与配置清单

- [x] 完成第 45 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #45）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 45.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 45.b：测试长路径 `/workspace/modules/renderer/chunk_045/pipeline.ts`

### 45.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.45) | 12.4 ms | 4.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.45) | 19.0 ms | 5.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.45) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 45.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter45(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 45;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{45}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 46: 渲染子系统性能分析与模块测试

在第 **46** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_46`、~~旧版本废弃特性~~ 以及 [参考文档 46](https://example.com/docs/chapter-46)。
当单页价格从 $46.00 增长到 $56.50 时，数学吞吐量仍需满足 $T_{46} = \frac{N_{46}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 46 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 46.1 模块任务与配置清单

- [x] 完成第 46 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #46）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 46.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 46.b：测试长路径 `/workspace/modules/renderer/chunk_046/pipeline.ts`

### 46.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.46) | 13.4 ms | 5.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.46) | 20.0 ms | 6.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.46) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 46.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter46(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 46;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{46}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 47: 渲染子系统性能分析与模块测试

在第 **47** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_47`、~~旧版本废弃特性~~ 以及 [参考文档 47](https://example.com/docs/chapter-47)。
当单页价格从 $47.00 增长到 $57.50 时，数学吞吐量仍需满足 $T_{47} = \frac{N_{47}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 47 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 47.1 模块任务与配置清单

- [x] 完成第 47 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #47）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 47.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 47.b：测试长路径 `/workspace/modules/renderer/chunk_047/pipeline.ts`

### 47.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.47) | 14.4 ms | 6.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.47) | 21.0 ms | 7.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.47) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 47.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter47(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 47;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{47}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 48: 渲染子系统性能分析与模块测试

在第 **48** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_48`、~~旧版本废弃特性~~ 以及 [参考文档 48](https://example.com/docs/chapter-48)。
当单页价格从 $48.00 增长到 $58.50 时，数学吞吐量仍需满足 $T_{48} = \frac{N_{48}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 48 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 48.1 模块任务与配置清单

- [x] 完成第 48 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #48）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 48.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 48.b：测试长路径 `/workspace/modules/renderer/chunk_048/pipeline.ts`

### 48.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.48) | 15.4 ms | 3.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.48) | 22.0 ms | 8.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.48) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 48.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter48(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 48;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{48}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 49: 渲染子系统性能分析与模块测试

在第 **49** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_49`、~~旧版本废弃特性~~ 以及 [参考文档 49](https://example.com/docs/chapter-49)。
当单页价格从 $49.00 增长到 $59.50 时，数学吞吐量仍需满足 $T_{49} = \frac{N_{49}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 49 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 49.1 模块任务与配置清单

- [x] 完成第 49 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #49）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 49.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 49.b：测试长路径 `/workspace/modules/renderer/chunk_049/pipeline.ts`

### 49.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.49) | 16.4 ms | 4.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.49) | 23.0 ms | 9.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.49) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 49.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter49(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 49;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{49}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 50: 渲染子系统性能分析与模块测试

在第 **50** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_50`、~~旧版本废弃特性~~ 以及 [参考文档 50](https://example.com/docs/chapter-50)。
当单页价格从 $50.00 增长到 $60.50 时，数学吞吐量仍需满足 $T_{50} = \frac{N_{50}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 50 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 50.1 模块任务与配置清单

- [x] 完成第 50 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #50）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 50.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 50.b：测试长路径 `/workspace/modules/renderer/chunk_050/pipeline.ts`

### 50.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.50) | 17.4 ms | 5.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.50) | 24.0 ms | 5.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.50) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 50.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter50(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 50;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{50}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 51: 渲染子系统性能分析与模块测试

在第 **51** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_51`、~~旧版本废弃特性~~ 以及 [参考文档 51](https://example.com/docs/chapter-51)。
当单页价格从 $51.00 增长到 $61.50 时，数学吞吐量仍需满足 $T_{51} = \frac{N_{51}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 51 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 51.1 模块任务与配置清单

- [x] 完成第 51 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #51）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 51.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 51.b：测试长路径 `/workspace/modules/renderer/chunk_051/pipeline.ts`

### 51.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.51) | 18.4 ms | 6.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.51) | 25.0 ms | 6.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.51) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 51.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter51(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 51;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{51}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 52: 渲染子系统性能分析与模块测试

在第 **52** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_52`、~~旧版本废弃特性~~ 以及 [参考文档 52](https://example.com/docs/chapter-52)。
当单页价格从 $52.00 增长到 $62.50 时，数学吞吐量仍需满足 $T_{52} = \frac{N_{52}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 52 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 52.1 模块任务与配置清单

- [x] 完成第 52 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #52）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 52.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 52.b：测试长路径 `/workspace/modules/renderer/chunk_052/pipeline.ts`

### 52.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.52) | 19.4 ms | 3.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.52) | 26.0 ms | 7.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.52) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 52.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter52(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 52;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{52}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 53: 渲染子系统性能分析与模块测试

在第 **53** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_53`、~~旧版本废弃特性~~ 以及 [参考文档 53](https://example.com/docs/chapter-53)。
当单页价格从 $53.00 增长到 $63.50 时，数学吞吐量仍需满足 $T_{53} = \frac{N_{53}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 53 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 53.1 模块任务与配置清单

- [x] 完成第 53 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #53）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 53.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 53.b：测试长路径 `/workspace/modules/renderer/chunk_053/pipeline.ts`

### 53.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.53) | 20.4 ms | 4.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.53) | 27.0 ms | 8.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.53) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 53.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter53(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 53;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{53}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 54: 渲染子系统性能分析与模块测试

在第 **54** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_54`、~~旧版本废弃特性~~ 以及 [参考文档 54](https://example.com/docs/chapter-54)。
当单页价格从 $54.00 增长到 $64.50 时，数学吞吐量仍需满足 $T_{54} = \frac{N_{54}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 54 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 54.1 模块任务与配置清单

- [x] 完成第 54 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #54）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 54.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 54.b：测试长路径 `/workspace/modules/renderer/chunk_054/pipeline.ts`

### 54.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.54) | 12.4 ms | 5.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.54) | 28.0 ms | 9.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.54) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 54.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter54(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 54;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{54}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 55: 渲染子系统性能分析与模块测试

在第 **55** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_55`、~~旧版本废弃特性~~ 以及 [参考文档 55](https://example.com/docs/chapter-55)。
当单页价格从 $55.00 增长到 $65.50 时，数学吞吐量仍需满足 $T_{55} = \frac{N_{55}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 55 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 55.1 模块任务与配置清单

- [x] 完成第 55 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #55）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 55.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 55.b：测试长路径 `/workspace/modules/renderer/chunk_055/pipeline.ts`

### 55.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.55) | 13.4 ms | 6.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.55) | 18.0 ms | 5.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.55) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 55.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter55(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 55;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{55}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 56: 渲染子系统性能分析与模块测试

在第 **56** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_56`、~~旧版本废弃特性~~ 以及 [参考文档 56](https://example.com/docs/chapter-56)。
当单页价格从 $56.00 增长到 $66.50 时，数学吞吐量仍需满足 $T_{56} = \frac{N_{56}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 56 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 56.1 模块任务与配置清单

- [x] 完成第 56 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #56）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 56.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 56.b：测试长路径 `/workspace/modules/renderer/chunk_056/pipeline.ts`

### 56.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.56) | 14.4 ms | 3.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.56) | 19.0 ms | 6.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.56) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 56.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter56(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 56;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{56}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 57: 渲染子系统性能分析与模块测试

在第 **57** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_57`、~~旧版本废弃特性~~ 以及 [参考文档 57](https://example.com/docs/chapter-57)。
当单页价格从 $57.00 增长到 $67.50 时，数学吞吐量仍需满足 $T_{57} = \frac{N_{57}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 57 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 57.1 模块任务与配置清单

- [x] 完成第 57 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #57）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 57.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 57.b：测试长路径 `/workspace/modules/renderer/chunk_057/pipeline.ts`

### 57.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.57) | 15.4 ms | 4.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.57) | 20.0 ms | 7.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.57) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 57.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter57(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 57;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{57}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 58: 渲染子系统性能分析与模块测试

在第 **58** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_58`、~~旧版本废弃特性~~ 以及 [参考文档 58](https://example.com/docs/chapter-58)。
当单页价格从 $58.00 增长到 $68.50 时，数学吞吐量仍需满足 $T_{58} = \frac{N_{58}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 58 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 58.1 模块任务与配置清单

- [x] 完成第 58 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #58）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 58.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 58.b：测试长路径 `/workspace/modules/renderer/chunk_058/pipeline.ts`

### 58.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.58) | 16.4 ms | 5.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.58) | 21.0 ms | 8.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.58) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 58.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter58(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 58;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{58}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 59: 渲染子系统性能分析与模块测试

在第 **59** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_59`、~~旧版本废弃特性~~ 以及 [参考文档 59](https://example.com/docs/chapter-59)。
当单页价格从 $59.00 增长到 $69.50 时，数学吞吐量仍需满足 $T_{59} = \frac{N_{59}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 59 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 59.1 模块任务与配置清单

- [x] 完成第 59 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #59）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 59.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 59.b：测试长路径 `/workspace/modules/renderer/chunk_059/pipeline.ts`

### 59.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.59) | 17.4 ms | 6.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.59) | 22.0 ms | 9.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.59) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 59.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter59(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 59;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{59}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 60: 渲染子系统性能分析与模块测试

在第 **60** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_60`、~~旧版本废弃特性~~ 以及 [参考文档 60](https://example.com/docs/chapter-60)。
当单页价格从 $60.00 增长到 $70.50 时，数学吞吐量仍需满足 $T_{60} = \frac{N_{60}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 60 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 60.1 模块任务与配置清单

- [x] 完成第 60 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #60）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 60.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 60.b：测试长路径 `/workspace/modules/renderer/chunk_060/pipeline.ts`

### 60.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.60) | 18.4 ms | 3.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.60) | 23.0 ms | 5.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.60) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 60.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter60(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 60;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{60}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 61: 渲染子系统性能分析与模块测试

在第 **61** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_61`、~~旧版本废弃特性~~ 以及 [参考文档 61](https://example.com/docs/chapter-61)。
当单页价格从 $61.00 增长到 $71.50 时，数学吞吐量仍需满足 $T_{61} = \frac{N_{61}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 61 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 61.1 模块任务与配置清单

- [x] 完成第 61 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #61）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 61.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 61.b：测试长路径 `/workspace/modules/renderer/chunk_061/pipeline.ts`

### 61.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.61) | 19.4 ms | 4.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.61) | 24.0 ms | 6.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.61) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 61.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter61(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 61;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{61}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 62: 渲染子系统性能分析与模块测试

在第 **62** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_62`、~~旧版本废弃特性~~ 以及 [参考文档 62](https://example.com/docs/chapter-62)。
当单页价格从 $62.00 增长到 $72.50 时，数学吞吐量仍需满足 $T_{62} = \frac{N_{62}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 62 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 62.1 模块任务与配置清单

- [x] 完成第 62 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #62）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 62.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 62.b：测试长路径 `/workspace/modules/renderer/chunk_062/pipeline.ts`

### 62.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.62) | 20.4 ms | 5.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.62) | 25.0 ms | 7.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.62) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 62.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter62(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 62;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{62}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 63: 渲染子系统性能分析与模块测试

在第 **63** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_63`、~~旧版本废弃特性~~ 以及 [参考文档 63](https://example.com/docs/chapter-63)。
当单页价格从 $63.00 增长到 $73.50 时，数学吞吐量仍需满足 $T_{63} = \frac{N_{63}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 63 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 63.1 模块任务与配置清单

- [x] 完成第 63 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #63）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 63.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 63.b：测试长路径 `/workspace/modules/renderer/chunk_063/pipeline.ts`

### 63.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.63) | 12.4 ms | 6.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.63) | 26.0 ms | 8.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.63) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 63.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter63(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 63;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{63}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 64: 渲染子系统性能分析与模块测试

在第 **64** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_64`、~~旧版本废弃特性~~ 以及 [参考文档 64](https://example.com/docs/chapter-64)。
当单页价格从 $64.00 增长到 $74.50 时，数学吞吐量仍需满足 $T_{64} = \frac{N_{64}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 64 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 64.1 模块任务与配置清单

- [x] 完成第 64 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #64）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 64.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 64.b：测试长路径 `/workspace/modules/renderer/chunk_064/pipeline.ts`

### 64.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.64) | 13.4 ms | 3.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.64) | 27.0 ms | 9.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.64) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 64.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter64(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 64;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{64}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 65: 渲染子系统性能分析与模块测试

在第 **65** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_65`、~~旧版本废弃特性~~ 以及 [参考文档 65](https://example.com/docs/chapter-65)。
当单页价格从 $65.00 增长到 $75.50 时，数学吞吐量仍需满足 $T_{65} = \frac{N_{65}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 65 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 65.1 模块任务与配置清单

- [x] 完成第 65 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #65）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 65.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 65.b：测试长路径 `/workspace/modules/renderer/chunk_065/pipeline.ts`

### 65.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.65) | 14.4 ms | 4.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.65) | 28.0 ms | 5.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.65) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 65.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter65(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 65;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{65}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 66: 渲染子系统性能分析与模块测试

在第 **66** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_66`、~~旧版本废弃特性~~ 以及 [参考文档 66](https://example.com/docs/chapter-66)。
当单页价格从 $66.00 增长到 $76.50 时，数学吞吐量仍需满足 $T_{66} = \frac{N_{66}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 66 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 66.1 模块任务与配置清单

- [x] 完成第 66 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #66）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 66.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 66.b：测试长路径 `/workspace/modules/renderer/chunk_066/pipeline.ts`

### 66.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.66) | 15.4 ms | 5.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.66) | 18.0 ms | 6.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.66) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 66.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter66(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 66;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{66}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 67: 渲染子系统性能分析与模块测试

在第 **67** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_67`、~~旧版本废弃特性~~ 以及 [参考文档 67](https://example.com/docs/chapter-67)。
当单页价格从 $67.00 增长到 $77.50 时，数学吞吐量仍需满足 $T_{67} = \frac{N_{67}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 67 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 67.1 模块任务与配置清单

- [x] 完成第 67 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #67）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 67.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 67.b：测试长路径 `/workspace/modules/renderer/chunk_067/pipeline.ts`

### 67.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.67) | 16.4 ms | 6.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.67) | 19.0 ms | 7.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.67) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 67.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter67(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 67;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{67}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 68: 渲染子系统性能分析与模块测试

在第 **68** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_68`、~~旧版本废弃特性~~ 以及 [参考文档 68](https://example.com/docs/chapter-68)。
当单页价格从 $68.00 增长到 $78.50 时，数学吞吐量仍需满足 $T_{68} = \frac{N_{68}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 68 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 68.1 模块任务与配置清单

- [x] 完成第 68 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #68）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 68.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 68.b：测试长路径 `/workspace/modules/renderer/chunk_068/pipeline.ts`

### 68.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.68) | 17.4 ms | 3.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.68) | 20.0 ms | 8.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.68) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 68.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter68(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 68;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{68}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 69: 渲染子系统性能分析与模块测试

在第 **69** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_69`、~~旧版本废弃特性~~ 以及 [参考文档 69](https://example.com/docs/chapter-69)。
当单页价格从 $69.00 增长到 $79.50 时，数学吞吐量仍需满足 $T_{69} = \frac{N_{69}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 69 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 69.1 模块任务与配置清单

- [x] 完成第 69 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #69）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 69.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 69.b：测试长路径 `/workspace/modules/renderer/chunk_069/pipeline.ts`

### 69.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.69) | 18.4 ms | 4.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.69) | 21.0 ms | 9.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.69) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 69.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter69(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 69;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{69}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 70: 渲染子系统性能分析与模块测试

在第 **70** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_70`、~~旧版本废弃特性~~ 以及 [参考文档 70](https://example.com/docs/chapter-70)。
当单页价格从 $70.00 增长到 $80.50 时，数学吞吐量仍需满足 $T_{70} = \frac{N_{70}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 70 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 70.1 模块任务与配置清单

- [x] 完成第 70 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #70）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 70.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 70.b：测试长路径 `/workspace/modules/renderer/chunk_070/pipeline.ts`

### 70.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.70) | 19.4 ms | 5.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.70) | 22.0 ms | 5.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.70) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 70.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter70(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 70;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{70}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 71: 渲染子系统性能分析与模块测试

在第 **71** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_71`、~~旧版本废弃特性~~ 以及 [参考文档 71](https://example.com/docs/chapter-71)。
当单页价格从 $71.00 增长到 $81.50 时，数学吞吐量仍需满足 $T_{71} = \frac{N_{71}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 71 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 71.1 模块任务与配置清单

- [x] 完成第 71 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #71）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 71.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 71.b：测试长路径 `/workspace/modules/renderer/chunk_071/pipeline.ts`

### 71.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.71) | 20.4 ms | 6.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.71) | 23.0 ms | 6.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.71) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 71.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter71(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 71;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{71}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 72: 渲染子系统性能分析与模块测试

在第 **72** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_72`、~~旧版本废弃特性~~ 以及 [参考文档 72](https://example.com/docs/chapter-72)。
当单页价格从 $72.00 增长到 $82.50 时，数学吞吐量仍需满足 $T_{72} = \frac{N_{72}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 72 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 72.1 模块任务与配置清单

- [x] 完成第 72 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #72）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 72.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 72.b：测试长路径 `/workspace/modules/renderer/chunk_072/pipeline.ts`

### 72.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.72) | 12.4 ms | 3.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.72) | 24.0 ms | 7.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.72) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 72.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter72(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 72;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{72}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 73: 渲染子系统性能分析与模块测试

在第 **73** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_73`、~~旧版本废弃特性~~ 以及 [参考文档 73](https://example.com/docs/chapter-73)。
当单页价格从 $73.00 增长到 $83.50 时，数学吞吐量仍需满足 $T_{73} = \frac{N_{73}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 73 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 73.1 模块任务与配置清单

- [x] 完成第 73 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #73）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 73.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 73.b：测试长路径 `/workspace/modules/renderer/chunk_073/pipeline.ts`

### 73.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.73) | 13.4 ms | 4.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.73) | 25.0 ms | 8.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.73) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 73.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter73(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 73;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{73}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 74: 渲染子系统性能分析与模块测试

在第 **74** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_74`、~~旧版本废弃特性~~ 以及 [参考文档 74](https://example.com/docs/chapter-74)。
当单页价格从 $74.00 增长到 $84.50 时，数学吞吐量仍需满足 $T_{74} = \frac{N_{74}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 74 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 74.1 模块任务与配置清单

- [x] 完成第 74 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #74）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 74.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 74.b：测试长路径 `/workspace/modules/renderer/chunk_074/pipeline.ts`

### 74.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.74) | 14.4 ms | 5.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.74) | 26.0 ms | 9.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.74) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 74.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter74(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 74;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{74}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 75: 渲染子系统性能分析与模块测试

在第 **75** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_75`、~~旧版本废弃特性~~ 以及 [参考文档 75](https://example.com/docs/chapter-75)。
当单页价格从 $75.00 增长到 $85.50 时，数学吞吐量仍需满足 $T_{75} = \frac{N_{75}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 75 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 75.1 模块任务与配置清单

- [x] 完成第 75 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #75）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 75.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 75.b：测试长路径 `/workspace/modules/renderer/chunk_075/pipeline.ts`

### 75.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.75) | 15.4 ms | 6.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.75) | 27.0 ms | 5.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.75) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 75.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter75(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 75;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{75}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 76: 渲染子系统性能分析与模块测试

在第 **76** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_76`、~~旧版本废弃特性~~ 以及 [参考文档 76](https://example.com/docs/chapter-76)。
当单页价格从 $76.00 增长到 $86.50 时，数学吞吐量仍需满足 $T_{76} = \frac{N_{76}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 76 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 76.1 模块任务与配置清单

- [x] 完成第 76 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #76）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 76.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 76.b：测试长路径 `/workspace/modules/renderer/chunk_076/pipeline.ts`

### 76.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.76) | 16.4 ms | 3.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.76) | 28.0 ms | 6.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.76) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 76.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter76(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 76;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{76}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 77: 渲染子系统性能分析与模块测试

在第 **77** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_77`、~~旧版本废弃特性~~ 以及 [参考文档 77](https://example.com/docs/chapter-77)。
当单页价格从 $77.00 增长到 $87.50 时，数学吞吐量仍需满足 $T_{77} = \frac{N_{77}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 77 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 77.1 模块任务与配置清单

- [x] 完成第 77 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #77）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 77.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 77.b：测试长路径 `/workspace/modules/renderer/chunk_077/pipeline.ts`

### 77.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.77) | 17.4 ms | 4.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.77) | 18.0 ms | 7.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.77) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 77.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter77(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 77;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{77}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 78: 渲染子系统性能分析与模块测试

在第 **78** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_78`、~~旧版本废弃特性~~ 以及 [参考文档 78](https://example.com/docs/chapter-78)。
当单页价格从 $78.00 增长到 $88.50 时，数学吞吐量仍需满足 $T_{78} = \frac{N_{78}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 78 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 78.1 模块任务与配置清单

- [x] 完成第 78 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #78）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 78.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 78.b：测试长路径 `/workspace/modules/renderer/chunk_078/pipeline.ts`

### 78.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.78) | 18.4 ms | 5.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.78) | 19.0 ms | 8.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.78) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 78.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter78(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 78;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{78}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 79: 渲染子系统性能分析与模块测试

在第 **79** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_79`、~~旧版本废弃特性~~ 以及 [参考文档 79](https://example.com/docs/chapter-79)。
当单页价格从 $79.00 增长到 $89.50 时，数学吞吐量仍需满足 $T_{79} = \frac{N_{79}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 79 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 79.1 模块任务与配置清单

- [x] 完成第 79 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #79）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 79.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 79.b：测试长路径 `/workspace/modules/renderer/chunk_079/pipeline.ts`

### 79.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.79) | 19.4 ms | 6.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.79) | 20.0 ms | 9.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.79) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 79.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter79(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 79;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{79}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 80: 渲染子系统性能分析与模块测试

在第 **80** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_80`、~~旧版本废弃特性~~ 以及 [参考文档 80](https://example.com/docs/chapter-80)。
当单页价格从 $80.00 增长到 $90.50 时，数学吞吐量仍需满足 $T_{80} = \frac{N_{80}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 80 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 80.1 模块任务与配置清单

- [x] 完成第 80 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #80）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 80.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 80.b：测试长路径 `/workspace/modules/renderer/chunk_080/pipeline.ts`

### 80.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.80) | 20.4 ms | 3.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.80) | 21.0 ms | 5.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.80) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 80.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter80(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 80;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{80}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 81: 渲染子系统性能分析与模块测试

在第 **81** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_81`、~~旧版本废弃特性~~ 以及 [参考文档 81](https://example.com/docs/chapter-81)。
当单页价格从 $81.00 增长到 $91.50 时，数学吞吐量仍需满足 $T_{81} = \frac{N_{81}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 81 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 81.1 模块任务与配置清单

- [x] 完成第 81 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #81）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 81.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 81.b：测试长路径 `/workspace/modules/renderer/chunk_081/pipeline.ts`

### 81.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.81) | 12.4 ms | 4.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.81) | 22.0 ms | 6.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.81) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 81.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter81(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 81;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{81}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 82: 渲染子系统性能分析与模块测试

在第 **82** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_82`、~~旧版本废弃特性~~ 以及 [参考文档 82](https://example.com/docs/chapter-82)。
当单页价格从 $82.00 增长到 $92.50 时，数学吞吐量仍需满足 $T_{82} = \frac{N_{82}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 82 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 82.1 模块任务与配置清单

- [x] 完成第 82 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #82）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 82.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 82.b：测试长路径 `/workspace/modules/renderer/chunk_082/pipeline.ts`

### 82.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.82) | 13.4 ms | 5.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.82) | 23.0 ms | 7.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.82) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 82.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter82(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 82;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{82}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 83: 渲染子系统性能分析与模块测试

在第 **83** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_83`、~~旧版本废弃特性~~ 以及 [参考文档 83](https://example.com/docs/chapter-83)。
当单页价格从 $83.00 增长到 $93.50 时，数学吞吐量仍需满足 $T_{83} = \frac{N_{83}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 83 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 83.1 模块任务与配置清单

- [x] 完成第 83 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #83）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 83.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 83.b：测试长路径 `/workspace/modules/renderer/chunk_083/pipeline.ts`

### 83.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.83) | 14.4 ms | 6.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.83) | 24.0 ms | 8.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.83) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 83.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter83(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 83;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{83}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 84: 渲染子系统性能分析与模块测试

在第 **84** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_84`、~~旧版本废弃特性~~ 以及 [参考文档 84](https://example.com/docs/chapter-84)。
当单页价格从 $84.00 增长到 $94.50 时，数学吞吐量仍需满足 $T_{84} = \frac{N_{84}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 84 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 84.1 模块任务与配置清单

- [x] 完成第 84 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #84）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 84.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 84.b：测试长路径 `/workspace/modules/renderer/chunk_084/pipeline.ts`

### 84.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.84) | 15.4 ms | 3.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.84) | 25.0 ms | 9.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.84) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 84.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter84(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 84;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{84}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 85: 渲染子系统性能分析与模块测试

在第 **85** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_85`、~~旧版本废弃特性~~ 以及 [参考文档 85](https://example.com/docs/chapter-85)。
当单页价格从 $85.00 增长到 $95.50 时，数学吞吐量仍需满足 $T_{85} = \frac{N_{85}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 85 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 85.1 模块任务与配置清单

- [x] 完成第 85 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #85）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 85.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 85.b：测试长路径 `/workspace/modules/renderer/chunk_085/pipeline.ts`

### 85.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.85) | 16.4 ms | 4.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.85) | 26.0 ms | 5.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.85) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 85.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter85(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 85;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{85}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 86: 渲染子系统性能分析与模块测试

在第 **86** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_86`、~~旧版本废弃特性~~ 以及 [参考文档 86](https://example.com/docs/chapter-86)。
当单页价格从 $86.00 增长到 $96.50 时，数学吞吐量仍需满足 $T_{86} = \frac{N_{86}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 86 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 86.1 模块任务与配置清单

- [x] 完成第 86 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #86）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 86.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 86.b：测试长路径 `/workspace/modules/renderer/chunk_086/pipeline.ts`

### 86.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.86) | 17.4 ms | 5.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.86) | 27.0 ms | 6.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.86) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 86.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter86(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 86;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{86}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 87: 渲染子系统性能分析与模块测试

在第 **87** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_87`、~~旧版本废弃特性~~ 以及 [参考文档 87](https://example.com/docs/chapter-87)。
当单页价格从 $87.00 增长到 $97.50 时，数学吞吐量仍需满足 $T_{87} = \frac{N_{87}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 87 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 87.1 模块任务与配置清单

- [x] 完成第 87 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #87）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 87.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 87.b：测试长路径 `/workspace/modules/renderer/chunk_087/pipeline.ts`

### 87.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.87) | 18.4 ms | 6.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.87) | 28.0 ms | 7.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.87) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 87.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter87(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 87;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{87}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 88: 渲染子系统性能分析与模块测试

在第 **88** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_88`、~~旧版本废弃特性~~ 以及 [参考文档 88](https://example.com/docs/chapter-88)。
当单页价格从 $88.00 增长到 $98.50 时，数学吞吐量仍需满足 $T_{88} = \frac{N_{88}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 88 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 88.1 模块任务与配置清单

- [x] 完成第 88 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #88）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 88.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 88.b：测试长路径 `/workspace/modules/renderer/chunk_088/pipeline.ts`

### 88.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.88) | 19.4 ms | 3.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.88) | 18.0 ms | 8.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.88) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 88.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter88(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 88;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{88}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 89: 渲染子系统性能分析与模块测试

在第 **89** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_89`、~~旧版本废弃特性~~ 以及 [参考文档 89](https://example.com/docs/chapter-89)。
当单页价格从 $89.00 增长到 $99.50 时，数学吞吐量仍需满足 $T_{89} = \frac{N_{89}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 89 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 89.1 模块任务与配置清单

- [x] 完成第 89 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #89）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 89.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 89.b：测试长路径 `/workspace/modules/renderer/chunk_089/pipeline.ts`

### 89.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.89) | 20.4 ms | 4.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.89) | 19.0 ms | 9.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.89) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 89.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter89(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 89;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{89}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 90: 渲染子系统性能分析与模块测试

在第 **90** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_90`、~~旧版本废弃特性~~ 以及 [参考文档 90](https://example.com/docs/chapter-90)。
当单页价格从 $90.00 增长到 $100.50 时，数学吞吐量仍需满足 $T_{90} = \frac{N_{90}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 90 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 90.1 模块任务与配置清单

- [x] 完成第 90 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #90）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 90.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 90.b：测试长路径 `/workspace/modules/renderer/chunk_090/pipeline.ts`

### 90.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.90) | 12.4 ms | 5.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.90) | 20.0 ms | 5.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.90) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 90.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter90(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 90;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{90}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 91: 渲染子系统性能分析与模块测试

在第 **91** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_91`、~~旧版本废弃特性~~ 以及 [参考文档 91](https://example.com/docs/chapter-91)。
当单页价格从 $91.00 增长到 $101.50 时，数学吞吐量仍需满足 $T_{91} = \frac{N_{91}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 91 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 91.1 模块任务与配置清单

- [x] 完成第 91 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #91）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 91.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 91.b：测试长路径 `/workspace/modules/renderer/chunk_091/pipeline.ts`

### 91.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.91) | 13.4 ms | 6.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.91) | 21.0 ms | 6.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.91) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 91.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter91(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 91;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{91}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 92: 渲染子系统性能分析与模块测试

在第 **92** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_92`、~~旧版本废弃特性~~ 以及 [参考文档 92](https://example.com/docs/chapter-92)。
当单页价格从 $92.00 增长到 $102.50 时，数学吞吐量仍需满足 $T_{92} = \frac{N_{92}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 92 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 92.1 模块任务与配置清单

- [x] 完成第 92 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #92）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 92.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 92.b：测试长路径 `/workspace/modules/renderer/chunk_092/pipeline.ts`

### 92.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.92) | 14.4 ms | 3.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.92) | 22.0 ms | 7.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.92) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 92.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter92(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 92;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{92}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 93: 渲染子系统性能分析与模块测试

在第 **93** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_93`、~~旧版本废弃特性~~ 以及 [参考文档 93](https://example.com/docs/chapter-93)。
当单页价格从 $93.00 增长到 $103.50 时，数学吞吐量仍需满足 $T_{93} = \frac{N_{93}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 93 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 93.1 模块任务与配置清单

- [x] 完成第 93 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #93）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 93.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 93.b：测试长路径 `/workspace/modules/renderer/chunk_093/pipeline.ts`

### 93.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.93) | 15.4 ms | 4.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.93) | 23.0 ms | 8.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.93) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 93.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter93(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 93;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{93}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 94: 渲染子系统性能分析与模块测试

在第 **94** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_94`、~~旧版本废弃特性~~ 以及 [参考文档 94](https://example.com/docs/chapter-94)。
当单页价格从 $94.00 增长到 $104.50 时，数学吞吐量仍需满足 $T_{94} = \frac{N_{94}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 94 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 94.1 模块任务与配置清单

- [x] 完成第 94 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #94）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 94.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 94.b：测试长路径 `/workspace/modules/renderer/chunk_094/pipeline.ts`

### 94.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.94) | 16.4 ms | 5.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.94) | 24.0 ms | 9.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.94) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 94.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter94(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 94;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{94}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 95: 渲染子系统性能分析与模块测试

在第 **95** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_95`、~~旧版本废弃特性~~ 以及 [参考文档 95](https://example.com/docs/chapter-95)。
当单页价格从 $95.00 增长到 $105.50 时，数学吞吐量仍需满足 $T_{95} = \frac{N_{95}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 95 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 95.1 模块任务与配置清单

- [x] 完成第 95 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #95）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 95.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 95.b：测试长路径 `/workspace/modules/renderer/chunk_095/pipeline.ts`

### 95.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.95) | 17.4 ms | 6.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.95) | 25.0 ms | 5.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.95) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 95.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter95(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 95;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{95}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 96: 渲染子系统性能分析与模块测试

在第 **96** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_96`、~~旧版本废弃特性~~ 以及 [参考文档 96](https://example.com/docs/chapter-96)。
当单页价格从 $96.00 增长到 $106.50 时，数学吞吐量仍需满足 $T_{96} = \frac{N_{96}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 96 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 96.1 模块任务与配置清单

- [x] 完成第 96 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #96）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 96.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 96.b：测试长路径 `/workspace/modules/renderer/chunk_096/pipeline.ts`

### 96.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.96) | 18.4 ms | 3.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.96) | 26.0 ms | 6.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.96) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 96.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter96(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 96;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{96}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 97: 渲染子系统性能分析与模块测试

在第 **97** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_97`、~~旧版本废弃特性~~ 以及 [参考文档 97](https://example.com/docs/chapter-97)。
当单页价格从 $97.00 增长到 $107.50 时，数学吞吐量仍需满足 $T_{97} = \frac{N_{97}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 97 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 97.1 模块任务与配置清单

- [x] 完成第 97 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #97）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 97.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 97.b：测试长路径 `/workspace/modules/renderer/chunk_097/pipeline.ts`

### 97.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.97) | 19.4 ms | 4.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.97) | 27.0 ms | 7.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.97) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 97.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter97(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 97;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{97}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---

## Chapter 98: 渲染子系统性能分析与模块测试

在第 **98** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_98`、~~旧版本废弃特性~~ 以及 [参考文档 98](https://example.com/docs/chapter-98)。
当单页价格从 $98.00 增长到 $108.50 时，数学吞吐量仍需满足 $T_{98} = \frac{N_{98}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 98 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 98.1 模块任务与配置清单

- [x] 完成第 98 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #98）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 98.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 98.b：测试长路径 `/workspace/modules/renderer/chunk_098/pipeline.ts`

### 98.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.98) | 20.4 ms | 5.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.98) | 28.0 ms | 8.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.98) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 98.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter98(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 98;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{98}(x) = \sum_{k=1}^{4} \frac{x^k}{k!} + \mathcal{O}(x^{5})
$$

---

## Chapter 99: 渲染子系统性能分析与模块测试

在第 **99** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_99`、~~旧版本废弃特性~~ 以及 [参考文档 99](https://example.com/docs/chapter-99)。
当单页价格从 $99.00 增长到 $109.50 时，数学吞吐量仍需满足 $T_{99} = \frac{N_{99}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 99 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 99.1 模块任务与配置清单

- [x] 完成第 99 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #99）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 99.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 99.b：测试长路径 `/workspace/modules/renderer/chunk_099/pipeline.ts`

### 99.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.99) | 12.4 ms | 6.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.99) | 18.0 ms | 9.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.99) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 99.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter99(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 99;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{99}(x) = \sum_{k=1}^{5} \frac{x^k}{k!} + \mathcal{O}(x^{6})
$$

---

## Chapter 100: 渲染子系统性能分析与模块测试

在第 **100** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_100`、~~旧版本废弃特性~~ 以及 [参考文档 100](https://example.com/docs/chapter-100)。
当单页价格从 $100.00 增长到 $110.50 时，数学吞吐量仍需满足 $T_{100} = \frac{N_{100}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 100 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 100.1 模块任务与配置清单

- [x] 完成第 100 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #100）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 100.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 100.b：测试长路径 `/workspace/modules/renderer/chunk_100/pipeline.ts`

### 100.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.100) | 13.4 ms | 3.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.100) | 19.0 ms | 5.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.100) | 8.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 100.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter100(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 100;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{100}(x) = \sum_{k=1}^{6} \frac{x^k}{k!} + \mathcal{O}(x^{7})
$$

---

## Chapter 101: 渲染子系统性能分析与模块测试

在第 **101** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_101`、~~旧版本废弃特性~~ 以及 [参考文档 101](https://example.com/docs/chapter-101)。
当单页价格从 $101.00 增长到 $111.50 时，数学吞吐量仍需满足 $T_{101} = \frac{N_{101}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 101 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 101.1 模块任务与配置清单

- [x] 完成第 101 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #101）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 101.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 101.b：测试长路径 `/workspace/modules/renderer/chunk_101/pipeline.ts`

### 101.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.101) | 14.4 ms | 4.1 ms | +45% | 线性扫描 |
| Layout Paint (ch.101) | 20.0 ms | 6.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.101) | 9.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 101.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter101(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 101;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{101}(x) = \sum_{k=1}^{7} \frac{x^k}{k!} + \mathcal{O}(x^{8})
$$

---

## Chapter 102: 渲染子系统性能分析与模块测试

在第 **102** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_102`、~~旧版本废弃特性~~ 以及 [参考文档 102](https://example.com/docs/chapter-102)。
当单页价格从 $102.00 增长到 $112.50 时，数学吞吐量仍需满足 $T_{102} = \frac{N_{102}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 102 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 102.1 模块任务与配置清单

- [x] 完成第 102 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #102）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 102.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 102.b：测试长路径 `/workspace/modules/renderer/chunk_102/pipeline.ts`

### 102.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.102) | 15.4 ms | 5.1 ms | +60% | 线性扫描 |
| Layout Paint (ch.102) | 21.0 ms | 7.2 ms | +60% | 虚拟化/分块 |
| Memory Delta (ch.102) | 4.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 102.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter102(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 102;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{102}(x) = \sum_{k=1}^{8} \frac{x^k}{k!} + \mathcal{O}(x^{9})
$$

---

## Chapter 103: 渲染子系统性能分析与模块测试

在第 **103** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_103`、~~旧版本废弃特性~~ 以及 [参考文档 103](https://example.com/docs/chapter-103)。
当单页价格从 $103.00 增长到 $113.50 时，数学吞吐量仍需满足 $T_{103} = \frac{N_{103}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 103 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 103.1 模块任务与配置清单

- [x] 完成第 103 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #103）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 103.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 103.b：测试长路径 `/workspace/modules/renderer/chunk_103/pipeline.ts`

### 103.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.103) | 16.4 ms | 6.1 ms | +75% | 线性扫描 |
| Layout Paint (ch.103) | 22.0 ms | 8.2 ms | +72% | 虚拟化/分块 |
| Memory Delta (ch.103) | 5.5 MB | 2.2 MB | -62% | 节点复用 `a \| b` |

### 103.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter103(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 103;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{103}(x) = \sum_{k=1}^{9} \frac{x^k}{k!} + \mathcal{O}(x^{10})
$$

---

## Chapter 104: 渲染子系统性能分析与模块测试

在第 **104** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_104`、~~旧版本废弃特性~~ 以及 [参考文档 104](https://example.com/docs/chapter-104)。
当单页价格从 $104.00 增长到 $114.50 时，数学吞吐量仍需满足 $T_{104} = \frac{N_{104}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 104 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 104.1 模块任务与配置清单

- [x] 完成第 104 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #104）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 104.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 104.b：测试长路径 `/workspace/modules/renderer/chunk_104/pipeline.ts`

### 104.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.104) | 17.4 ms | 3.1 ms | +90% | 线性扫描 |
| Layout Paint (ch.104) | 23.0 ms | 9.2 ms | +36% | 虚拟化/分块 |
| Memory Delta (ch.104) | 6.5 MB | 3.2 MB | -62% | 节点复用 `a \| b` |

### 104.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter104(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 104;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{104}(x) = \sum_{k=1}^{2} \frac{x^k}{k!} + \mathcal{O}(x^{3})
$$

---

## Chapter 105: 渲染子系统性能分析与模块测试

在第 **105** 章中，我们模拟真实长篇工程手册的排版密度。包含**中文加粗（含括号）。**、*斜体*、`inline_code_symbol_105`、~~旧版本废弃特性~~ 以及 [参考文档 105](https://example.com/docs/chapter-105)。
当单页价格从 $105.00 增长到 $115.50 时，数学吞吐量仍需满足 $T_{105} = \frac{N_{105}}{\Delta t} \ge 1000$ 节点/秒。

> [!NOTE]
> Chapter 105 提示：检查大文档滚动过程中 sticky header、大纲高亮联动与代码块语法高亮的增量渲染性能。

### 105.1 模块任务与配置清单

- [x] 完成第 105 批 CommonMark 语法树缓存校验
- [x] 验证代码块词法高亮异步 Worker 调度（批次 #105）
- [ ] 检查移动端视口宽度 `< 480px` 下的表格横向滚动体验
  - 嵌套子项 105.a：测试段落与列表之间的垂直外边距一致性
  - 嵌套子项 105.b：测试长路径 `/workspace/modules/renderer/chunk_105/pipeline.ts`

### 105.2 指标对照表

| 指标项 | 基线值 | 优化后 | 提升幅度 | 备注 |
| :--- | ---: | ---: | ---: | :--- |
| Parse Time (ch.105) | 18.4 ms | 4.1 ms | +30% | 线性扫描 |
| Layout Paint (ch.105) | 24.0 ms | 5.2 ms | +48% | 虚拟化/分块 |
| Memory Delta (ch.105) | 7.5 MB | 1.2 MB | -62% | 节点复用 `a \| b` |

### 105.3 代码样例（TypeScript）

```typescript
export function benchmarkChapter105(nodes: number): { elapsedMs: number; throughput: number } {
  const start = performance.now();
  let checksum = 105;
  for (let i = 0; i < nodes; i++) {
    checksum = (checksum * 31 + i) >>> 0;
  }
  const elapsedMs = Math.max(0.01, performance.now() - start);
  return { elapsedMs, throughput: Math.round(nodes / elapsedMs) };
}
```

$$
E_{105}(x) = \sum_{k=1}^{3} \frac{x^k}{k!} + \mathcal{O}(x^{4})
$$

---
