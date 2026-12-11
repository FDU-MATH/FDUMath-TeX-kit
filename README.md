# FDUMath-TeX-kit

面向复旦大学数学科学学院与上海数学中心学生的开源 LaTeX 使用入口。本站由学生自主维护，不是学校或院系的官方模板发布渠道。

## 论文模板

论文类的唯一维护源为 [FDU-MATH/fduthesis](https://github.com/FDU-MATH/fduthesis)，基于 [stone-zeng/fduthesis](https://github.com/stone-zeng/fduthesis)；本仓库不再新增重复的论文类源码。

| 使用场景 | 入口 |
|---|---|
| 本科毕业论文 | [中文](examples/bachelor/main.tex) / [英文](examples/bachelor/main-en.tex) |
| 硕士、博士学位论文 | [中文](examples/graduate/main.tex) / [英文](examples/graduate/main-en.tex)（`type=master` 或 `doctor`） |
| 国标参考文献 | [两种后端及样式](examples/bibliography/README.md) |
| 安装、编译与核验 | [2026 使用指南](docs/thesis-2026.md) |

**当前工作是开发预览，非正式发行版。** 示例与经过三平台布局及文献测试的固定开发提交配套；使用前仍应核对学校、院系的最新要求。

## 通用数学排版工具

[fdumath](fdumath/) 收录历史维护的数学文章、作业、考试、报告等类及其原始 DTX；按各自文档和许可使用。

## 历史补丁

[2023 年论文补丁](fdumath-fduthesis-patch/) 保留为历史记录，不与新版 fduthesis 同时加载。原作者和许可证不变。
