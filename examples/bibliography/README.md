# GB/T 7714-2025 参考文献

`main.tex` 使用一个人工生成的参考条目，仅为示例，不是正式参考文献。导言区通过原有接口切换：

```tex
\fdusetup{
  style={bib-backend=bibtex,bib-style=numerical,bib-resource={references.bib}}
}
```

- `bib-backend=bibtex`：引擎 → BibTeX → 引擎两次；
- `bib-backend=biblatex`：引擎 → Biber → 引擎两次；
- `bib-style=numerical` 或 `author-year`。

XeLaTeX 和 LuaLaTeX 均可用。开发快照将两个后端显式映射到 2025 版国标样式，不能依靠不同版本 TeX Live 中可能改变的默认别名。若本机 Biber 2.22 报告中文拼音排序文件 `zh_pin.pl` 缺失，参阅 [Biber #514](https://github.com/plk/biber/issues/514)；不要以静默更改排序语言掩盖错误。
