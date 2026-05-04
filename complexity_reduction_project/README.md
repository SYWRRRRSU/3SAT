# 计算复杂性第二次编程作业

本项目实现两个 3SAT 多项式时间归约，并将归约后的图保存为 PNG 图片：

- 3SAT 归约到点覆盖 Vertex Cover
- 3SAT 归约到独立集 Independent Set

## 目录结构

```text
complexity_reduction_project/
├── src/
│   ├── sat_parser.py
│   ├── reductions.py
│   ├── graph_drawer.py
│   └── main.py
├── test/
│   ├── vertex_cover_slide.txt
│   ├── vertex_cover_custom.txt
│   ├── independent_set_slide.txt
│   └── independent_set_custom.txt
├── output/
├── docs/
│   └── report.md
├── requirements.txt
└── README.md
```

## 安装依赖

建议先进入项目目录：

```bash
cd complexity_reduction_project
```

安装依赖：

```bash
pip install -r requirements.txt
```

## 运行程序

从项目根目录运行：

```bash
python src/main.py
```

程序会自动读取 `test/` 文件夹中的四个测试用例，并在 `output/` 文件夹中生成四张图片：

- `vertex_cover_slide.png`
- `vertex_cover_custom.png`
- `independent_set_slide.png`
- `independent_set_custom.png`

如果 `output/` 文件夹不存在，程序会自动创建。

## 输入格式

每个 txt 文件表示一个 3SAT 公式：

- 每行一个子句；
- 每行恰好 3 个 literal；
- 负文字使用 `-` 前缀，例如 `-x`。

示例：

```text
x y z
-x -y -z
x -y z
```

## 输出说明

图中每个子句对应一个三角形：

- 节点为圆形；
- 节点标签形如 `C1:x`、`C2:¬x`；
- 同一子句内部边使用实线；
- 互补文字边使用虚线；
- 图片底部显示输入的 3SAT 公式和规约后的问题文本。
