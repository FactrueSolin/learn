// ============================================================
// 可填写答题卡模板（Typst → PDF → 注入表单域）
//
// 使用：
//   1. typst compile main.typ
//   2. python make_fillable.py main.pdf 答题卡-可填写.pdf
//   3. 用 Adobe Acrobat / Foxit / PDFgear / Chrome 打开可填写版，
//      点击虚线答题框即可直接打字，另存即保留答案。
// ============================================================

#set document(title: "主观论述题答题卡（模板）")
#set page(paper: "a4", margin: (top: 2cm, bottom: 2cm, x: 2.2cm), numbering: "1")
#set text(font: "Microsoft YaHei", size: 11pt, lang: "zh")
#set par(justify: true)

// ------------------------------------------------------------
// 答题区。make_fillable.py 按「虚线 + 颜色 #999999」识别答题框，
// 在其上叠加可输入的多行文本域。改样式时请同步改脚本里的 MATCH_COLOR。
// ------------------------------------------------------------
#let answerbox(h: 12cm) = {
  let s = (thickness: 0.7pt, paint: rgb("#999999"), dash: "dashed")
  block(width: 100%, height: h, stroke: (top: s, bottom: s, left: s, right: s))
}

// 题干框（实线，不会被误识别为答题区）
#let question(no, score, body) = block(
  width: 100%,
  inset: 10pt,
  radius: 3pt,
  stroke: 0.8pt,
)[
  #text(weight: "bold")[第 #no 题 · 论述题] #text(fill: gray, size: 9pt)[（#score 分）]
  #v(4pt)
  #body
]

// ------------------------------------------------------------
// 以下为具体内容
// ------------------------------------------------------------

#align(center)[
  #text(size: 15pt, weight: "bold")[主观题答题卡 · 模板] \
  #v(2pt)
  #text(size: 8.5pt, fill: gray)[点击虚线框内部即可打字作答；阅读器中「另存为」可保留答案。]
]

#v(1em)

#question[1][10][
  坎德尔在《追寻记忆的痕迹》中回顾了记忆的生理学基础。
  请结合书中内容，论述短时记忆转化为长时记忆的主要影响因素，
  并联系自身学习实践，简要说明这些机制对复习策略的启示。
]

#v(0.8em)
#text(size: 9pt, fill: gray)[答题区 ↓]
#v(2pt)
#answerbox(h: 15cm)
