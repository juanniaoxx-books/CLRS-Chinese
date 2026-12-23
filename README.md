# 算法导论

**Introduction to Algorithms, Fourth Edition**

中文译注 · Thomas H. Cormen、Charles E. Leiserson、Ronald L. Rivest、Clifford Stein · MIT Press, 2022 · 第四版

[书库首页](https://juanniaoxx.github.io/CS-Books-Chinese/) · [开始阅读](https://juanniaoxx-books.github.io/CLRS-Chinese/) · [完整目录](https://juanniaoxx-books.github.io/CLRS-Chinese/contents/) · [术语表](https://juanniaoxx-books.github.io/CLRS-Chinese/glossary/) · [GitHub 源码](https://github.com/juanniaoxx-books/CLRS-Chinese)

> 从插入排序到最大流，用循环不变式、递归式与摊还分析串起算法设计与分析。

## 导读

《算法导论》第四版是算法领域的标准教材。它不只给出算法，还解释怎样证明算法正确、怎样分析运行时间，以及怎样把同一套设计技术迁移到新问题上。全书以伪代码描述算法，强调可读性与可分析性，而不是绑定某一种编程语言。

本译本保留第 I–VI 部分（第 1–25 章）与附录 A–D，收录全部练习（Exercises）与问题（Problems）。伪代码用自定义 Pygments lexer 高亮，插图按原书编号裁切，公式由 MathJax 渲染。

**适合读者**：计算机专业本科生与研究生；准备算法课程、考研或算法面试的读者；想系统补齐算法设计与分析框架的工程师。

**阅读建议**

- 第 1–5 章打基础：插入排序、归并排序、运行时间、递归式与概率分析。
- 第 6–9 章排序与顺序统计量，第 10–13 章基本数据结构与平衡树。
- 第 14–16 章动态规划、贪心与摊还分析，第 17–19 章高级数据结构。
- 第 20–25 章图算法：遍历、最小生成树、最短路径、最大流与匹配；附录 A–D 可随用随查。

## 内容概览

正文第 1–25 章与附录 A–D 全译；Preface、第 VII 部分（第 26–35 章）与 Bibliography 未收录。

| 卷 | 主题 | 范围 | 篇数 |
| --- | --- | --- | --- |
| 第 1 卷 | 基础 | 第 1–5 章 | 5 |
| 第 2 卷 | 排序与顺序统计量 | 第 6–9 章 | 4 |
| 第 3 卷 | 数据结构 | 第 10–13 章 | 4 |
| 第 4 卷 | 高级设计与分析技术 | 第 14–16 章 | 3 |
| 第 5 卷 | 高级数据结构 | 第 17–19 章 | 3 |
| 第 6 卷 | 图算法 | 第 20–25 章 | 6 |
| 附录 | 数学基础 | 附录 A–D | 4 |

<details>
<summary>展开完整章目（29 篇）</summary>

**第1卷　基础**

- 第 1 章　算法在计算中的作用
- 第 2 章　入门
- 第 3 章　运行时间的刻画
- 第 4 章　分治
- 第 5 章　概率分析与随机化算法

**第2卷　排序与顺序统计量**

- 第 6 章　堆排序
- 第 7 章　快速排序
- 第 8 章　线性时间排序
- 第 9 章　中位数与顺序统计量

**第3卷　数据结构**

- 第 10 章　基本数据结构
- 第 11 章　散列表
- 第 12 章　二叉搜索树
- 第 13 章　红黑树

**第4卷　高级设计与分析技术**

- 第 14 章　动态规划
- 第 15 章　贪心算法
- 第 16 章　摊还分析

**第5卷　高级数据结构**

- 第 17 章　数据结构的扩张
- 第 18 章　B 树
- 第 19 章　不相交集合的数据结构

**第6卷　图算法**

- 第 20 章　基本图算法
- 第 21 章　最小生成树
- 第 22 章　单源最短路径
- 第 23 章　全源最短路径
- 第 24 章　最大流
- 第 25 章　二分图中的匹配

**附录　数学基础**

- 附录 A　求和
- 附录 B　集合等
- 附录 C　计数与概率
- 附录 D　矩阵

</details>

## 译本特色

- 25 章正文 + 4 个数学附录，全部练习与 Problems 保留，题号沿用原书。
- 148 幅插图按原书图号裁切；伪代码使用专用 Pygments lexer 与配色。
- 术语表从原书 Index 抽取 1423 条，支持中英文反查。
- 术语首次出现写作「中文（English）」，书末[术语表](https://juanniaoxx-books.github.io/CLRS-Chinese/glossary/)收录 1423 条。
- 全文可检索，支持浅色/深色模式、字号调节与阅读进度；插图可点击放大；代码块可一键复制。

## 书库导航

同一书架上的全部书目：

| 分类 | 书目 |
| --- | --- |
| 系统与底层 | [操作系统：三个简单部分](https://juanniaoxx-books.github.io/OSTEP_Chinese/) · [UNIX 环境高级编程](https://juanniaoxx-books.github.io/APUN-Chinese/) · [Linux/UNIX 系统编程接口](https://juanniaoxx-books.github.io/Linux-UNIX-/) · [深入理解计算机系统](https://juanniaoxx-books.github.io/CSAPP-Chinese/) · [计算机程序的构造和解释](https://juanniaoxx-books.github.io/SICP-Chinese/) |
| C++ 语言与工程 | [C++ Primer 第 5 版](https://juanniaoxx-books.github.io/C-Primer_Chinese/) · [Effective C++ 双卷中文译注](https://juanniaoxx-books.github.io/Effective-morden-C-Chinese-Version/) · [C++ 模板：完整指南](https://juanniaoxx-books.github.io/Cpp_Templates-Chinese-Version/) · [C++ 并发编程实战](https://juanniaoxx-books.github.io/C-Concurrency-in-Action-Chinese-Version/) · [STL源码剖析](https://juanniaoxx-books.github.io/STL-/) |
| 数据、网络与算法 | [数据库系统概念](https://juanniaoxx-books.github.io/CMU15445_Book/) · [数据密集型应用系统设计](https://juanniaoxx-books.github.io/DDIA-Chinese/) · **算法导论** · [深入浅出 SQL](https://juanniaoxx-books.github.io/Head-First-SQL-Chinese/) · [计算机网络：自顶向下方法](https://juanniaoxx-books.github.io/ComputerNetwork_Top_to_Down_Chinese/) · [破解编程面试：189 道编程题与解答](https://juanniaoxx-books.github.io/CTCI-Chinese-Version/) |
| 数学基础 | [具体数学](https://juanniaoxx-books.github.io/Concrete-Mathematics-Chinese/) |

## 版权说明

本书译文仅供学习交流。原书版权归 Thomas H. Cormen、Charles E. Leiserson、Ronald L. Rivest、Clifford Stein 与 MIT Press, 2022 所有，请勿用于商业用途。
