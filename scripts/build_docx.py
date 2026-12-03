#!/usr/bin/env python3
"""K.3: build manuscript/Final_Manuscript.docx from manuscript/manuscript_rendered.md + tables/*.csv + figures/*.png.
Handles: # headings, **bold**, *italic*, ~sub~, ^sup^; tables inserted (editable) before Figure captions;
figures embedded after their captions section. Single-spaced, line numbers, page numbers."""
import os
import re

import pandas as pd
from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MS = os.path.join(ROOT, "manuscript")
TOKEN = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|~[^~]+~|\^[^^]+\^)")


def add_runs(par, text):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**"):
            r = par.add_run(part[2:-2])
            r.bold = True
        elif part.startswith("*"):
            r = par.add_run(part[1:-1])
            r.italic = True
        elif part.startswith("~"):
            r = par.add_run(part[1:-1])
            r.font.subscript = True
        elif part.startswith("^"):
            r = par.add_run(part[1:-1])
            r.font.superscript = True
        else:
            par.add_run(part)


def line_numbers(section):
    sp = section._sectPr
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:restart"), "continuous")
    sp.append(ln)


def page_number(section):
    p = section.footer.paragraphs[0]
    r = p.add_run()
    for tag, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), tag)
        else:
            e = OxmlElement("w:instrText")
            e.text = txt
        r._r.append(e)


def add_table(doc, csv, caption):
    doc.add_paragraph().add_run(caption).bold = True
    df = pd.read_csv(csv).fillna("")
    t = doc.add_table(rows=1, cols=len(df.columns))
    t.style = "Table Grid"
    for i, c in enumerate(df.columns):
        t.rows[0].cells[i].text = str(c)
    for _, row in df.iterrows():
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(8)
    doc.add_paragraph()


def main():
    md = open(os.path.join(MS, "manuscript_rendered.md"), encoding="utf-8").read()
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    line_numbers(sec)
    page_number(sec)
    tables = [("table1_data", "Table 1"), ("table2_associations", "Table 2"), ("table3_targets", "Table 3"),
              ("table4_locked_test", "Table 4")]
    for block in re.split(r"\n\s*\n", md):
        b = block.strip()
        if not b:
            continue
        if b.startswith("## Figure captions"):
            doc.add_page_break()
            doc.add_heading("Tables", level=1)
            for name, _ in tables:
                cap = open(os.path.join(ROOT, "tables", f"{name}.md")).read().split("\n")[0].strip("*")
                add_table(doc, os.path.join(ROOT, "tables", f"{name}.csv"), cap)
            doc.add_page_break()
        m = re.match(r"^(#+)\s+(.*)", b)
        if m:
            lvl = len(m.group(1))
            h = doc.add_heading(level=min(lvl, 3) if lvl > 1 else 0)
            add_runs(h, m.group(2))
            continue
        if re.match(r"^\d+\. ", b) and "\n" in b:  # reference list
            for line in b.split("\n"):
                add_runs(doc.add_paragraph(), line.strip())
            continue
        p = doc.add_paragraph()
        add_runs(p, " ".join(x.strip() for x in b.split("\n")))
        fm = re.match(r"^\*\*Figure (\d)\.\*\*", b)
        if fm:
            names = {"S": "figS1_change_2019_2024", "1": "fig1_flow", "2": "fig2_associations", "3": "fig3_specification_curve", "4": "fig4_locked_test", "5": "fig5_trends"}
            doc.add_picture(os.path.join(ROOT, "figures", names[fm.group(1)] + ".png"), width=Mm(160 if fm.group(1) != "1" else 80))
    out = os.path.join(MS, "Final_Manuscript.docx")
    doc.save(out)
    print("saved", out)


if __name__ == "__main__":
    main()
