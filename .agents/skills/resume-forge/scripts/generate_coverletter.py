"""
generate_coverletter.py  — part of resume-forge skill
Converts a cover letter markdown file into an ATS-safe .docx.
Usage: python generate_coverletter.py --input letter.md --output letter.docx [--pdf]
"""
import argparse
import re
import sys
from pathlib import Path

# Windows often defaults redirected console output to cp1252, while the lint
# report uses Unicode symbols. Configure UTF-8 when supported and replace any
# unencodable character rather than failing before document generation.
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

try:
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("ERROR: python-docx not installed. Run: pip install python-docx --break-system-packages")
    sys.exit(1)

FONT = "Calibri"
BODY_SIZE = 11
NAME_SIZE = 14
MARGIN = 1.0  # inches


def setup_doc():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(MARGIN)
        section.bottom_margin = Inches(MARGIN)
        section.left_margin = Inches(MARGIN)
        section.right_margin = Inches(MARGIN)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(BODY_SIZE)
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.space_after = Pt(0)
    return doc


def add_hr(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "4")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "AAAAAA")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_para(doc, text, bold=False, size=None, italic=False, space_after=8, color=None):
    if not text.strip():
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        return
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    # Handle **bold** inline
    parts = re.split(r"(\*\*.*?\*\*)", text)
    for part in parts:
        if part.startswith("**") and part.endswith("**"):
            run = p.add_run(part[2:-2])
            run.bold = True
        else:
            run = p.add_run(part)
            if bold:
                run.bold = True
            if italic:
                run.italic = True
        run.font.name = FONT
        run.font.size = Pt(size or BODY_SIZE)
        if color:
            run.font.color.rgb = RGBColor(*color)
    return p


def build(doc, text):
    lines = [l.rstrip() for l in text.strip().split("\n")]
    i = 0
    first_line = True
    expect_sig = False
    while i < len(lines):
        line = lines[i]

        # Horizontal rule
        if line == "---":
            add_hr(doc)
            i += 1
            continue

        # Empty line → small spacer
        if not line.strip():
            add_para(doc, "", space_after=4)
            i += 1
            continue

        # First line = name (large, bold)
        if first_line:
            add_para(doc, line, bold=True, size=NAME_SIZE, space_after=2)
            first_line = False
            i += 1
            continue

        # RE: line — bold
        if line.startswith("RE:"):
            add_para(doc, line, bold=True, space_after=10)
            i += 1
            continue

        # "Sincerely," line
        if line.startswith("Sincerely"):
            add_para(doc, line, space_after=16)
            expect_sig = True
            i += 1
            continue

        # Signature name (line right after "Sincerely,")
        if expect_sig and line.strip():
            add_para(doc, line, bold=True, size=BODY_SIZE + 1, space_after=4)
            expect_sig = False
            i += 1
            continue

        # P.S. — italic gray
        if line.startswith("P.S."):
            add_para(doc, line, italic=True, size=BODY_SIZE - 0.5,
                     color=(100, 100, 100), space_after=4)
            i += 1
            continue

        # Default body paragraph
        add_para(doc, line, space_after=8)
        i += 1


def export_pdf(docx_path, pdf_path):
    import subprocess
    result = subprocess.run(
        ["libreoffice", "--headless", "--convert-to", "pdf", "--outdir",
         str(Path(pdf_path).parent), str(docx_path)],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"WARNING: PDF conversion failed: {result.stderr}")
        return False
    generated = Path(pdf_path).parent / (Path(docx_path).stem + ".pdf")
    if generated != Path(pdf_path):
        generated.rename(pdf_path)
    return True


def lint(text):
    issues = []
    bad_opens = ["i am excited to apply", "i am writing to express",
                 "i was thrilled", "please consider", "i would like to apply"]
    for b in bad_opens:
        if b in text.lower():
            issues.append(("WARN", f'Generic opener detected: "{b}"'))
    word_count = len(text.split())
    if word_count < 200:
        issues.append(("WARN", f"Cover letter may be too short ({word_count} words; target 250–400)"))
    elif word_count > 500:
        issues.append(("WARN", f"Cover letter may be too long ({word_count} words; target 250–400)"))
    else:
        issues.append(("OK", f"Word count: {word_count} ✓"))
    ai_words = ["leveraged", "spearheaded", "synergies", "robust", "streamlined",
                "innovative", "passionate", "dynamic"]
    for w in ai_words:
        if w in text.lower():
            issues.append(("WARN", f'AI-risk word: "{w}"'))
    return issues


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--pdf", action="store_true")
    args = parser.parse_args()

    md = Path(args.input).read_text(encoding="utf-8")

    print("\n── LINT CHECK ──────────────────────────────")
    for severity, msg in lint(md):
        icon = "✓" if severity == "OK" else "⚠"
        print(f"  {icon} [{severity}] {msg}")

    print("\n── GENERATING DOCX ─────────────────────────")
    doc = setup_doc()
    build(doc, md)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
    print(f"  ✓ Saved: {out}")

    if args.pdf:
        print("── GENERATING PDF ──────────────────────────")
        pdf = out.with_suffix(".pdf")
        if export_pdf(out, pdf):
            print(f"  ✓ Saved: {pdf}")

    print("\n✓ Done.\n")


if __name__ == "__main__":
    main()
