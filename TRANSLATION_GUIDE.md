# 《算法导论》翻译与合稿规范

## 范围

- 保留：第 1–25 章、附录 A–D、Exercises、Problems、Chapter notes。
- 排除：Preface、Part VII（第 26–35 章）、Bibliography。

## 文件与流程

1. `scripts/extract_clrs.py --chapter N`：从 PDF 抽取 `work/chNN/source.md`、插图与伪代码。
2. 按 8 页左右切成 `work/chNN/chunk-XX.md`。
3. 子代理逐块翻译为 `chunk-XX.zh.md`；主代理合稿为 `cN.md`。
4. `scripts/build_site.py` + `mkdocs build --strict` 构建校验。
5. `scripts/check_links.py` 检查站内链接与锚点。

## 译文风格

- 逐段对译，不删节、不概述；保留原书的论证顺序与举例。
- 中文全角标点；中英文之间加空格；数字与英文缩写保留原样。
- 术语以 `data/glossary.tsv` 为准，首次出现写「中文（English）」。
- Exercises 译为「练习」，Problems 译为「问题」；题号原样保留。

## 公式

- 行内：`$...$`；独立：`$$...$$`。
- 常见符号：`\Theta`、`O`、`\Omega`、`\le`、`\ge`、`\infty`、`\lfloor`、`\lceil`、`\langle`、`\rangle`。
- 原 PDF 的数学字体存在编码偏移（如 `D` 表示 `=`、`C` 表示 `+`、`.n/` 表示 `(n)`），抽取脚本已做基础还原；翻译时需按上下文核对。

## 伪代码

- 使用 ```` ```pseudocode ```` 围栏；自定义 lexer 位于 `pseudocode_lexer.py`。
- 保留算法名（`INSERTION-SORT`）、关键字（`for`、`while`、`return`）与变量名，只翻译 `//` 注释。
- 保留原书行号（1、2、…），缩进表示块结构。
- 算法名的小型大写空格（`I NSERTION-SORT`）需合并为 `INSERTION-SORT`。

## 插图

- 由 `extract_clrs.py` 按 `Figure N.M` 图题自动裁切，输出 `images/chNN/fig-N-M.jpg`。
- 图题翻译后放在图片下方：`*图 N.M ...*`。
- 跨页图、被裁切不完整的图需要人工补裁或换用整页裁切。

## 子代理提示词模板

```
读取 work/chNN/chunk-XX.md，翻译成中文 Markdown，写入 work/chNN/chunk-XX.zh.md。
逐段忠实翻译，不删节；保留习题编号、图片与图题、伪代码块。
伪代码只翻译 // 注释；数学用 $...$ / $$...$$。
术语：array 数组、key 关键字、loop invariant 循环不变式、running time 运行时间。
只输出译文，完成后回复 done。
```
