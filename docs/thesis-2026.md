# 本科与研究生论文模板：开发预览

## 来源与适用范围

- 数学科学学院本科：[本科毕业论文资料页](https://math.fudan.edu.cn/2b/0d/c30360a666381/page.htm)。
- 数学科学学院研究生：[研究生模板下载页面](https://math.fudan.edu.cn/30396/list.htm)（2026-07-08 测试版）。
- 研究生院：[2026 学位论文基本要求](https://gs.fudan.edu.cn/6b/9f/c2806a27551/page.htm)。
- 模板源：[上游 stone-zeng/fduthesis](https://github.com/stone-zeng/fduthesis)；院系适配在 [FDU-MATH/fduthesis](https://github.com/FDU-MATH/fduthesis)。

本仓库使用固定开发快照 `fe072528c0c553d6195ca968c258b5598ca442e0`，并不是正式发行版。该快照的新版封面、摘要与参考文献矩阵已在 Windows、macOS 和 Linux 验证；上游旧版回归检查仍待兼容性修复，不能视为全部测试通过。本科封面独立官方附件尚未核实，不将研究生布局直接套用到本科。

## 获取与构建

安装当前 TeX Live（XeLaTeX 或 LuaLaTeX）、Git 与 Python 3。保持 TeX Live 与参考文献宏包更新，不必修改系统 TeX 配置。先取得固定的模板源码：

```sh
git clone https://github.com/FDU-MATH/fduthesis.git
cd fduthesis
git checkout --detach fe072528c0c553d6195ca968c258b5598ca442e0
cd ..
git clone https://github.com/FDU-MATH/FDUMath-TeX-kit.git
cd FDUMath-TeX-kit
python3 scripts/build_examples.py --fduthesis ../fduthesis
```

Windows 若 Python 命令为 `py -3`，用它代替 `python3`。脚本使用 `l3build unpack` 从 DTX 生成类和资源，验证 Git 提交，复制至临时工作目录，再编译实例；不会在 TeX-kit 中存放另一份类源。PDF 置于 `build/examples/`。

单独编译可在模板仓库运行 `l3build unpack`，将 `build/unpacked/` 下的 cls、def、sty、三个校徽/校名 PDF，与所选示例复制到自己的论文目录。建议保留代码来源与版本记录。

## 选择学位、语言、参考文献

- 本科：`\documentclass[type=bachelor]{fduthesis}`；硕士：`type=master`；博士：`type=doctor`。英文论文用 `fduthesis-en`，同一 DTX 生成两种类。
- 导言区统一通过 `\fdusetup{style={...},info={...}}` 设置信息、字体和参考文献。例子仅为虚构信息，按个人情况填写。
- 研究生示例包括中英文摘要、目录与章节；本科示例遵循本科学位类型。
- 参考文献可选 BibTeX 或 BibLaTeX，两种后端均有显式 GB/T 7714-2025 选择；参见[示例](../examples/bibliography/README.md)。
- `font=times` 使用开源替代字体；`font=times*` 需要本机安装 Times New Roman、Arial、Courier New，不应把替代字体误称为 Times New Roman。

**提交论文前**，请核对封面、职称、分类号、保密要求、学院/中心规定及最新版官方文档。开发快照、示例和学院规章属于不同层次。
