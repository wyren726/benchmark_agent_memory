# Benchmark Agent Memory

学习、复现、对比多个开源 Agent Memory 项目的工作站。

## 目录结构

```
benchmark_agent_memory/
├── projects/        # 开源项目（git submodule），只读研究
├── my_projects/     # 自己实现的 memory 项目
├── notebooks/       # Jupyter Notebook 交互式学习和分析
├── notes/           # Markdown 学习笔记和论文阅读
└── src/             # 通用 Python 工具库
```

## 项目列表

| 项目 | 仓库 | 说明 | 状态 |
|------|------|------|------|
| LightMem | [zjunlp/LightMem](https://github.com/zjunlp/LightMem) | ICLR 2026，轻量高效 Memory 框架 | ✅ 已加入 |
| EasyEdit | [zjunlp/EasyEdit](https://github.com/zjunlp/EasyEdit) | ACL 2024，知识编辑框架 | 📋 待加入 |

## 学习路线

1. **第一步：跑通 LightMem tutorial notebook** → `projects/LightMem/tutorial-notebooks/`
2. **第二步：理解核心架构** → 阅读 `projects/LightMem/src/lightmem/`
3. **第三步：复现 LoCoMo 实验** → `projects/LightMem/experiments/locomo/`
4. **第四步：使用 baseline 框架对比** → `projects/LightMem/src/lightmem/memory_toolkits/`

## 比较框架设计规律

基于对 [LightMem](https://github.com/zjunlp/LightMem) 和 [EasyEdit](https://github.com/zjunlp/EasyEdit) 的分析，总结的五条规律详见 `notes/five_principles.md`。

## 环境要求

- Python >= 3.10
- Conda（推荐用于环境隔离）
