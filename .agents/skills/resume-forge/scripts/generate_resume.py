"""
generate_resume.py
==================
Converts a tailored resume (markdown string or file) into an ATS-safe .docx file.
Called during the resume-forge workflow after the tailored content is assembled.

Usage:
    python generate_resume.py --input resume_content.md --output MyResume.docx
    python generate_resume.py --input resume_content.md --output MyResume.docx --pdf

Requirements:
    pip install python-docx --break-system-packages
    pip install markdown --break-system-packages
    (For PDF: pip install docx2pdf --break-system-packages  — requires LibreOffice on Linux)
"""

import argparse
import re
import os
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


# ─── STYLE CONSTANTS ─────────────────────────────────────────────────────────

FONT_NAME = "Calibri"
FONT_SIZE_BODY = 10.5
FONT_SIZE_NAME = 16
FONT_SIZE_SECTION = 12
FONT_SIZE_ROLE = 11
COLOR_BLACK = RGBColor(0, 0, 0)
COLOR_DARK = RGBColor(30, 30, 30)
MARGIN_INCHES = 0.65


# ─── DOCUMENT SETUP ──────────────────────────────────────────────────────────

def setup_document():
    """Create a new document with ATS-safe margins and default font."""
    doc = Document()

    # Set margins (ATS parsers need standard margins)
    for section in doc.sections:
        section.top_margin = Inches(MARGIN_INCHES)
        section.bottom_margin = Inches(MARGIN_INCHES)
        section.left_margin = Inches(MARGIN_INCHES)
        section.right_margin = Inches(MARGIN_INCHES)

    # Set default paragraph font
    style = doc.styles['Normal']
    font = style.font
    font.name = FONT_NAME
    font.size = Pt(FONT_SIZE_BODY)
    font.color.rgb = COLOR_DARK

    # Remove default spacing between paragraphs
    from docx.shared import Pt as DPt
    style.paragraph_format.space_before = DPt(0)
    style.paragraph_format.space_after = DPt(2)

    return doc


def set_paragraph_font(para, size=None, bold=False, color=None):
    """Apply font settings to all runs in a paragraph."""
    for run in para.runs:
        if size:
            run.font.size = Pt(size)
        run.font.bold = bold
        if color:
            run.font.color.rgb = color
        run.font.name = FONT_NAME


def add_horizontal_rule(doc):
    """Add a thin horizontal line (ATS-safe: uses paragraph bottom border)."""
    para = doc.add_paragraph()
    para.paragraph_format.space_before = Pt(0)
    para.paragraph_format.space_after = Pt(2)
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '999999')
    pBdr.append(bottom)
    pPr.append(pBdr)
    return para


# ─── SECTION BUILDERS ────────────────────────────────────────────────────────

def add_name_block(doc, name, credentials, contact_line, linkedin):
    """Add the name/contact header block."""
    # Name
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(name)
    run.font.size = Pt(FONT_SIZE_NAME)
    run.font.bold = True
    run.font.name = FONT_NAME
    run.font.color.rgb = COLOR_BLACK
    p.paragraph_format.space_after = Pt(0)

    # Credentials (e.g. P.Eng. | MBA | PMP)
    if credentials:
        p2 = doc.add_paragraph()
        run2 = p2.add_run(credentials)
        run2.font.size = Pt(FONT_SIZE_BODY + 0.5)
        run2.font.bold = False
        run2.font.name = FONT_NAME
        p2.paragraph_format.space_after = Pt(1)

    # Contact line
    p3 = doc.add_paragraph()
    run3 = p3.add_run(contact_line)
    run3.font.size = Pt(FONT_SIZE_BODY)
    run3.font.name = FONT_NAME
    p3.paragraph_format.space_after = Pt(1)

    # LinkedIn
    p4 = doc.add_paragraph()
    run4 = p4.add_run(linkedin)
    run4.font.size = Pt(FONT_SIZE_BODY)
    run4.font.name = FONT_NAME
    p4.paragraph_format.space_after = Pt(4)

    add_horizontal_rule(doc)


def add_section_heading(doc, heading_text):
    """Add a section heading with underline rule."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(1)
    run = p.add_run(heading_text.upper())
    run.font.size = Pt(FONT_SIZE_SECTION)
    run.font.bold = True
    run.font.name = FONT_NAME
    run.font.color.rgb = COLOR_BLACK
    add_horizontal_rule(doc)
    return p


def add_role_header(doc, title, company, location, dates):
    """Add role title line and company/dates line."""
    # Title
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(title)
    run.font.size = Pt(FONT_SIZE_ROLE)
    run.font.bold = True
    run.font.name = FONT_NAME
    run.font.color.rgb = COLOR_BLACK

    # Company | Location | Dates
    p2 = doc.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(2)
    run2 = p2.add_run(f"{company}  |  {location}  |  {dates}")
    run2.font.size = Pt(FONT_SIZE_BODY)
    run2.font.bold = False
    run2.font.italic = True
    run2.font.name = FONT_NAME
    run2.font.color.rgb = RGBColor(80, 80, 80)


def add_bullet(doc, text, level=0):
    """Add a bullet point."""
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.left_indent = Inches(0.2 + level * 0.2)

    # Handle **bold** inline markers
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = p.add_run(part[2:-2])
            run.bold = True
        else:
            run = p.add_run(part)
        run.font.name = FONT_NAME
        run.font.size = Pt(FONT_SIZE_BODY)
    return p


def add_body_text(doc, text):
    """Add regular body paragraph."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = p.add_run(part[2:-2])
            run.bold = True
        else:
            run = p.add_run(part)
        run.font.name = FONT_NAME
        run.font.size = Pt(FONT_SIZE_BODY)
    return p


# ─── MARKDOWN PARSER ─────────────────────────────────────────────────────────

def parse_and_build(doc, markdown_text):
    """
    Parse a structured resume markdown and build the docx.

    Expected markdown structure:
    # NAME
    ## CREDENTIALS_LINE
    ## CONTACT_LINE
    ## LINKEDIN_LINE
    ---
    ## SECTION HEADING
    ### Role Title
    #### Company | Location | Dates
    - bullet
    - bullet
    Plain text paragraphs
    """
    lines = markdown_text.strip().split('\n')
    i = 0
    name = ""
    credentials = ""
    contact_line = ""
    linkedin = ""
    in_header = True

    while i < len(lines):
        line = lines[i].rstrip()

        # Name (H1)
        if line.startswith('# ') and in_header:
            name = line[2:].strip()
            i += 1
            continue

        # Header metadata lines (H2 before first ---)
        if line.startswith('## ') and in_header:
            val = line[3:].strip()
            if not credentials:
                credentials = val
            elif not contact_line:
                contact_line = val
            elif not linkedin:
                linkedin = val
            i += 1
            continue

        # End of header block
        if line == '---' and in_header:
            add_name_block(doc, name, credentials, contact_line, linkedin)
            in_header = False
            i += 1
            continue

        # Horizontal rule (not header)
        if line == '---':
            add_horizontal_rule(doc)
            i += 1
            continue

        # Section heading (H2)
        if line.startswith('## '):
            add_section_heading(doc, line[3:].strip())
            i += 1
            continue

        # Role title (H3)
        if line.startswith('### '):
            role_title = line[4:].strip()
            # Look ahead for company line (H4)
            if i + 1 < len(lines) and lines[i + 1].startswith('#### '):
                company_line = lines[i + 1][5:].strip()
                parts = [p.strip() for p in company_line.split('|')]
                company = parts[0] if len(parts) > 0 else ''
                location = parts[1] if len(parts) > 1 else ''
                dates = parts[2] if len(parts) > 2 else ''
                add_role_header(doc, role_title, company, location, dates)
                i += 2
            else:
                # Role title without company line
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(4)
                run = p.add_run(role_title)
                run.bold = True
                run.font.size = Pt(FONT_SIZE_ROLE)
                run.font.name = FONT_NAME
                i += 1
            continue

        # Subsection (H4 standalone — used for skill groups)
        if line.startswith('#### '):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(1)
            run = p.add_run(line[5:].strip())
            run.bold = True
            run.font.size = Pt(FONT_SIZE_BODY + 0.5)
            run.font.name = FONT_NAME
            i += 1
            continue

        # Bullet point
        if line.startswith('- ') or line.startswith('* '):
            add_bullet(doc, line[2:].strip())
            i += 1
            continue

        # Empty line
        if not line.strip():
            i += 1
            continue

        # Default: body text
        add_body_text(doc, line)
        i += 1

    return doc


# ─── PDF EXPORT ──────────────────────────────────────────────────────────────

def export_to_pdf(docx_path, pdf_path):
    """Convert .docx to .pdf using LibreOffice (available on Ubuntu sandbox)."""
    import subprocess
    output_dir = str(Path(pdf_path).parent)
    result = subprocess.run(
        ['libreoffice', '--headless', '--convert-to', 'pdf', '--outdir', output_dir, str(docx_path)],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"WARNING: PDF conversion failed: {result.stderr}")
        print("Install LibreOffice or use an online converter.")
        return False
    # LibreOffice names the PDF after the input file — rename if needed
    generated = Path(output_dir) / (Path(docx_path).stem + '.pdf')
    if generated != Path(pdf_path):
        generated.rename(pdf_path)
    return True


# ─── LINT CHECK ──────────────────────────────────────────────────────────────

def lint_markdown(markdown_text):
    """
    Quick lint pass on the markdown resume content.
    Returns list of (severity, message) tuples.
    """
    issues = []
    lines = markdown_text.split('\n')
    bullet_lines = [l.strip()[2:] for l in lines if l.strip().startswith('- ')]

    # Check weak verbs
    weak_verbs = ['responsible for', 'helped with', 'involved in', 'worked on',
                  'assisted with', 'participated in', 'supported the', 'was part of']
    for b in bullet_lines:
        for wv in weak_verbs:
            if b.lower().startswith(wv) or f' {wv} ' in b.lower():
                issues.append(('WARN', f'Weak verb/phrase detected: "{wv}" in bullet: {b[:60]}...'))

    # Check metric coverage
    metric_pattern = re.compile(r'\$[\d,]+|\d+[%KM+]|[\d,]+ (accounts|clients|projects|users|countries|months|years)|≥\d|\d+ (year|month)')
    bullets_with_metrics = sum(1 for b in bullet_lines if metric_pattern.search(b))
    if bullet_lines:
        metric_pct = bullets_with_metrics / len(bullet_lines) * 100
        if metric_pct < 60:
            issues.append(('WARN', f'Only {metric_pct:.0f}% of bullets have metrics (target ≥60%). Add numbers to strengthen.'))
        else:
            issues.append(('OK', f'{metric_pct:.0f}% of bullets have metrics ✓'))

    # Check AI-red-flag words
    ai_words = ['leveraged', 'spearheaded', 'synergies', 'robust', 'streamlined',
                'innovative', 'dynamic', 'proactive', 'cutting-edge', 'best-in-class']
    full_text = markdown_text.lower()
    for word in ai_words:
        if word in full_text:
            issues.append(('WARN', f'AI-detection risk word: "{word}" — consider replacing'))

    # Check for street address
    if re.search(r'\d{4,5}\s+\d+\s+(Ave|St|Blvd|Dr|Rd|Way)', markdown_text):
        issues.append(('ERROR', 'Full street address detected — remove for privacy'))

    # Check PII
    if re.search(r'(date of birth|dob|born|marital|religion|nationality)', markdown_text.lower()):
        issues.append(('ERROR', 'Potential PII detected (DOB, marital status, etc.) — remove'))

    # Check length (approximate — assumes 45 lines per page)
    content_lines = [l for l in lines if l.strip() and not l.startswith('#')]
    est_pages = len(content_lines) / 45
    if est_pages > 2.3:
        issues.append(('WARN', f'Resume may exceed 2 pages (~{est_pages:.1f} estimated) — trim'))
    else:
        issues.append(('OK', f'Estimated length: ~{est_pages:.1f} pages ✓'))

    # Check LinkedIn URL
    if 'linkedin.com' not in markdown_text.lower():
        issues.append(('WARN', 'LinkedIn URL not found — add your linkedin.com/in/… URL'))

    return issues


# ─── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description='Generate ATS-safe .docx resume from markdown')
    parser.add_argument('--input', required=True, help='Input markdown file path')
    parser.add_argument('--output', required=True, help='Output .docx file path')
    parser.add_argument('--pdf', action='store_true', help='Also export to PDF')
    parser.add_argument('--lint-only', action='store_true', help='Only run lint check, no output')
    args = parser.parse_args()

    # Read input
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"ERROR: Input file not found: {input_path}")
        sys.exit(1)

    markdown_text = input_path.read_text(encoding='utf-8')

    # Lint
    print("\n── LINT CHECK ──────────────────────────────")
    issues = lint_markdown(markdown_text)
    errors = 0
    for severity, msg in issues:
        icon = '✓' if severity == 'OK' else ('✗' if severity == 'ERROR' else '⚠')
        print(f"  {icon} [{severity}] {msg}")
        if severity == 'ERROR':
            errors += 1
    print()

    if args.lint_only:
        return

    if errors > 0:
        print(f"ERROR: {errors} critical issue(s) found. Fix before generating output.")
        sys.exit(1)

    # Build document
    print("── GENERATING DOCX ─────────────────────────")
    doc = setup_document()
    doc = parse_and_build(doc, markdown_text)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    print(f"  ✓ Saved: {output_path}")

    # PDF export
    if args.pdf:
        print("── GENERATING PDF ──────────────────────────")
        pdf_path = output_path.with_suffix('.pdf')
        success = export_to_pdf(output_path, pdf_path)
        if success:
            print(f"  ✓ Saved: {pdf_path}")

    print("\n✓ Done.\n")


if __name__ == '__main__':
    main()
