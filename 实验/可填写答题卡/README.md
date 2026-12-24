# 可填写答题卡模板

Typst 排版 → PyMuPDF 注入 AcroForm 文本域 → 得到能直接打字作答的 PDF。

## 生成流程

```sh
typst compile main.typ
python make_fillable.py main.pdf 答题卡-可填写.pdf
```

每次修改题目后重新跑这两步即可（`make_fillable.py` 会自动找到所有虚线答题框）。

## 怎么作答

用 **Adobe Acrobat Reader / Foxit / PDFgear / Chrome / Edge** 打开
`答题卡-可填写.pdf`，点击虚线框内即可打字。

- 浏览器里：填完用 Ctrl+S（或打印 → 另存为 PDF）保存答案版。
- 答案版请**另存新文件名**，不要覆盖可填写模板，否则下次会被重新生成的模板盖掉答案。

## 文件说明

| 文件 | 作用 |
|---|---|
| `main.typ` | 题目 + 排版模板。`#question[题号][分值][题干]` 出题，`#answerbox(h: …)` 放答题框 |
| `make_fillable.py` | 后处理脚本：扫描「虚线 + #999999」矩形，叠加多行文本域（`answer_1`, `answer_2`, …） |
| `main.pdf` | 纯排版中间产物 |
| `答题卡-可填写.pdf` | 最终可填写版 |

## 定制注意

- 答题框识别靠描边样式：**虚线、颜色 `#999999`**。改 `answerbox` 的
  线色时，必须同步改 `make_fillable.py` 里的 `MATCH_COLOR`。
- 题干框用实线，不会被误识别。
- 后续想「自动批改」时，可以用 PyMuPDF 读取已填写 PDF 的
  `widget.field_value`，把答案批量提取出来对答案。
