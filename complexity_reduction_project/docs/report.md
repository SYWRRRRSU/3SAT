# 计算复杂性第二次编程作业实验报告草稿

## 任务 1：3SAT 归约到点覆盖

### 归约思路

输入的 3SAT 公式共有 `m` 个子句，每个子句包含 3 个文字。对每个子句建立 3 个文字节点，并在同一个子句的 3 个节点之间两两连边，形成一个三角形。由于三角形的 3 条边至少需要选 2 个端点覆盖，因此每个子句对应的三角形会消耗 2 个点覆盖节点。

如果两个不同子句中的文字互为补文字，例如 `x` 和 `-x`，就在对应节点之间添加一条互补文字边。最终设置 `k = 2m`，并询问图中是否存在大小不超过 `k` 的点覆盖。

### 关键代码说明

- `sat_parser.py` 中的 `parse_3sat_file` 逐行读取测试文件，并检查每行是否恰好包含 3 个 literal。
- `reductions.py` 中的 `build_reduction_graph` 统一构造归约图：
  - 节点命名为 `C1_1`、`C1_2` 等；
  - 标签显示为 `C1:x`、`C2:¬x` 等；
  - `clause_edges` 保存同一子句内部的三角形边；
  - `complement_edges` 保存不同子句之间的互补文字边。
- `graph_drawer.py` 中根据 `problem_type="vertex_cover"` 显示点覆盖标题和问题文本。

### 测试用例说明

- `test/vertex_cover_slide.txt` 使用 4 个子句，参数 `k = 8`。
- `test/vertex_cover_custom.txt` 使用 5 个自定义子句，参数 `k = 10`。

运行后分别生成：

- `output/vertex_cover_slide.png`
- `output/vertex_cover_custom.png`

## 任务 2：3SAT 归约到独立集

### 归约思路

独立集归约使用与点覆盖任务相同的图构造方式。每个子句仍然对应一个三角形，因此在每个三角形中独立集最多只能选择 1 个节点。不同子句之间的互补文字边禁止同时选择互为矛盾的文字。

设子句数量为 `m`，设置 `n = m`，并询问图中是否存在大小至少为 `n` 的独立集。如果存在这样的独立集，就表示可以从每个子句中选择一个互不矛盾的为真文字。

### 关键代码说明

- `reductions.py` 中的 `is_complement` 判断两个 literal 是否互补。
- `build_reduction_graph` 同时服务点覆盖和独立集两个归约任务，因为两者使用相同的图结构。
- `main.py` 对 `independent_set_slide.txt` 和 `independent_set_custom.txt` 设置参数名 `n`，参数值为子句数量 `m`。
- `graph_drawer.py` 中根据 `problem_type="independent_set"` 显示独立集标题和问题文本。

### 测试用例说明

- `test/independent_set_slide.txt` 使用 3 个子句，参数 `n = 3`。
- `test/independent_set_custom.txt` 使用 5 个自定义子句，参数 `n = 5`。

运行后分别生成：

- `output/independent_set_slide.png`
- `output/independent_set_custom.png`
