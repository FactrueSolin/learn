"""把 Typst 编译出的 PDF 转成可填写答题卡。

原理：扫描页面中「虚线 + 指定灰色」的矩形（即 main.typ 中 answerbox 画出的
答题框），在每个框上叠加一个多行文本表单域（AcroForm widget）。
填写后的答案保存在 PDF 文件本身里。

用法：
    python make_fillable.py 输入.pdf 输出.pdf
"""

import sys

import fitz  # PyMuPDF

# 与 main.typ 中 answerbox 的描边颜色 rgb("#999999") 保持一致
MATCH_COLOR = (0.6, 0.6, 0.6)
COLOR_TOL = 0.05
MIN_W = 60   # pt，小于此宽高的不算答题框
MIN_H = 40   # pt


def color_match(c):
    return c is not None and all(abs(a - b) <= COLOR_TOL for a, b in zip(c, MATCH_COLOR))


def item_rect(item):
    """把 get_drawings() 里的路径元素转成包围矩形。"""
    kind = item[0]
    if kind == "re":
        return fitz.Rect(item[1])
    if kind == "qu":
        return fitz.Quad(item[1]).rect
    if kind == "l":
        return fitz.Rect(item[1], item[2])
    if kind == "c":
        return fitz.Rect(item[1], item[2], item[3], item[4])
    return None


def collect_boxes(page):
    """找出本页所有答题框的矩形，按阅读顺序返回。"""
    boxes = []
    for d in page.get_drawings():
        if not d.get("dashes"):          # 只匹配虚线
            continue
        if not color_match(d.get("color")):
            continue
        bbox = None
        for it in d["items"]:
            r = item_rect(it)
            if r is None or r.is_empty:
                continue
            bbox = r if bbox is None else bbox | r
        if bbox and bbox.width >= MIN_W and bbox.height >= MIN_H:
            boxes.append(bbox)

    # 一个框的四条边可能被拆成多条路径，把相交/邻近的框合并
    merged = True
    while merged and boxes:
        merged = False
        out = []
        while boxes:
            b = boxes.pop()
            grown = b + (-6, -6, 6, 6)
            hit = next((o for o in out if grown.intersects(o)), None)
            if hit is None:
                out.append(b)
            else:
                out[out.index(hit)] = hit | b
                merged = True
        boxes = out

    return sorted(boxes, key=lambda r: (round(r.y0), r.x0))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]

    doc = fitz.open(src)
    n = 0
    for page in doc:
        for r in collect_boxes(page):
            n += 1
            w = fitz.Widget()
            w.field_name = f"answer_{n}"
            w.field_type = fitz.PDF_WIDGET_TYPE_TEXT
            w.field_flags = fitz.PDF_TX_FIELD_IS_MULTILINE
            w.rect = fitz.Rect(r.x0 + 3, r.y0 + 2, r.x1 - 3, r.y1 - 2)
            w.fontname = "Helv"
            w.text_fontsize = 11
            w.fill_color = None      # 透明，露出底下的虚线框
            w.border_color = None
            w.border_width = 0
            page.add_widget(w)

    if n == 0:
        sys.exit(
            "未检测到答题框：请确认 PDF 由 main.typ 编译，"
            "且 answerbox 的虚线颜色与脚本 MATCH_COLOR 一致。"
        )

    doc.save(dst, garbage=3, deflate=True)
    print(f"已注入 {n} 个可填写答题区 -> {dst}")


if __name__ == "__main__":
    main()
