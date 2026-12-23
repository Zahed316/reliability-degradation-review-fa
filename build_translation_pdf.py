import re
import subprocess
import markdown
from pathlib import Path

BASE = Path('/home/antigravity/reliability_paper_fa')
MD_PATH = BASE / 'translation_full_fa.md'
HTML_PATH = BASE / 'translation_full_fa.html'
PDF_PATH = BASE / 'translation_full_fa.pdf'

md_text = MD_PATH.read_text(encoding='utf-8')

# Protect display math and inline math before markdown conversion
placeholders = {}
counter = 0

def stash(match, display=False):
    global counter
    key = f'@@MATH_{counter}@@'
    counter += 1
    placeholders[key] = (match.group(0), display)
    return f'\n\n{key}\n\n' if display else key

# Display math $$...$$
md_protected = re.sub(r'\$\$.*?\$\$', lambda m: stash(m, True), md_text, flags=re.DOTALL)
# Inline math $...$ (single line, not empty)
md_protected = re.sub(r'(?<!\$)\$(?!\$)([^$\n]+?)(?<!\$)\$(?!\$)', lambda m: stash(m, False), md_protected)

body_html = markdown.markdown(
    md_protected,
    extensions=['tables', 'fenced_code', 'toc'],
    output_format='html5'
)

# Restore math blocks wrapped with LTR isolation
for key, (raw, display) in placeholders.items():
    if display:
        # Remove outer <p>...</p> if markdown wrapped it
        body_html = body_html.replace(f'<p>{key}</p>', f'<div class="math-display" dir="ltr">{raw}</div>')
        body_html = body_html.replace(key, f'<div class="math-display" dir="ltr">{raw}</div>')
    else:
        body_html = body_html.replace(key, f'<span class="math-inline" dir="ltr">{raw}</span>')

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<title>ترجمه فارسی مقاله: مدل‌سازی و تحلیل داده‌های زوال عملکرد</title>
<link rel="stylesheet" href="file:///usr/share/javascript/katex/katex.min.css">
<script src="file:///usr/share/javascript/katex/katex.min.js"></script>
<script src="file:///usr/share/javascript/katex/contrib/auto-render.js"></script>
<style>
  @page {{
    size: A4 portrait;
    margin: 18mm 16mm 18mm 16mm;
    @bottom-center {{
      content: "صفحه " counter(page) " از " counter(pages);
      font-family: 'Vazirmatn', sans-serif;
      font-size: 9pt;
      color: #64748b;
    }}
  }}
  @page :first {{
    @bottom-center {{ content: none; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: 'Vazirmatn', sans-serif;
    direction: rtl;
    text-align: justify;
    font-size: 9.8pt;
    line-height: 1.85;
    color: #1e293b;
    margin: 0;
    padding: 0;
  }}
  .cover {{
    page-break-after: always;
    min-height: 255mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 20mm 12mm;
    background: linear-gradient(155deg, #0f172a 0%, #1e3a5f 60%, #0e7490 100%);
    color: #f8fafc;
    border-radius: 10px;
  }}
  .cover-badge {{
    display: inline-block;
    background: rgba(56, 189, 248, 0.2);
    border: 1px solid rgba(56, 189, 248, 0.5);
    color: #bae6fd;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 9.5pt;
    font-weight: 600;
  }}
  .cover h1 {{
    font-size: 24pt;
    line-height: 1.45;
    color: #ffffff;
    border: none;
    margin: 18px 0 12px 0;
    padding: 0;
    text-align: right;
  }}
  .cover .en-title {{
    font-size: 12pt;
    color: #cbd5e1;
    direction: ltr;
    text-align: left;
    line-height: 1.5;
    margin-bottom: 24px;
    font-family: 'DejaVu Sans', sans-serif;
  }}
  .cover-meta {{
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 8px;
    padding: 16px 20px;
    font-size: 10pt;
    line-height: 1.9;
    text-align: right;
  }}
  .cover-footer {{
    border-top: 1px solid rgba(255,255,255,0.2);
    padding-top: 12px;
    font-size: 9.5pt;
    color: #cbd5e1;
    display: flex;
    justify-content: space-between;
  }}
  h1 {{
    font-size: 16pt;
    color: #0f172a;
    border-bottom: 2.5px solid #0284c7;
    padding-bottom: 6px;
    margin: 22px 0 12px 0;
    text-align: right;
    page-break-after: avoid;
  }}
  h2 {{
    font-size: 13.5pt;
    color: #0c4a6e;
    border-right: 4px solid #0284c7;
    padding-right: 10px;
    margin: 20px 0 10px 0;
    text-align: right;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 11.5pt;
    color: #0369a1;
    margin: 16px 0 8px 0;
    text-align: right;
    page-break-after: avoid;
  }}
  h4, h5 {{
    font-size: 10.3pt;
    color: #1e3a5f;
    margin: 12px 0 6px 0;
    text-align: right;
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 8px 0; }}
  ul, ol {{
    margin: 6px 0 10px 0;
    padding-right: 22px;
  }}
  li {{ margin-bottom: 4px; }}
  blockquote {{
    background: #f0f9ff;
    border-right: 4px solid #0284c7;
    margin: 12px 0;
    padding: 10px 14px;
    border-radius: 6px 0 0 6px;
    font-size: 9.2pt;
    color: #0f172a;
    page-break-inside: avoid;
  }}
  blockquote p:last-child {{ margin-bottom: 0; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0 16px 0;
    font-size: 8.6pt;
    line-height: 1.55;
    page-break-inside: auto;
  }}
  tr {{ page-break-inside: avoid; page-break-after: auto; }}
  thead {{ display: table-header-group; }}
  th {{
    background: #0c4a6e;
    color: #ffffff;
    font-weight: 600;
    padding: 7px 6px;
    border: 1px solid #0c4a6e;
    text-align: right;
  }}
  td {{
    padding: 6px;
    border: 1px solid #cbd5e1;
    text-align: right;
    vertical-align: top;
  }}
  tbody tr:nth-child(even) {{ background: #f8fafc; }}
  .math-display {{
    direction: ltr;
    text-align: center;
    margin: 10px 0;
    padding: 6px 4px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    overflow-x: auto;
    page-break-inside: avoid;
  }}
  .math-inline {{
    direction: ltr;
    unicode-bidi: isolate;
    display: inline-block;
  }}
  code {{
    direction: ltr;
    unicode-bidi: isolate;
    background: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
    font-size: 8.5pt;
    font-family: 'DejaVu Sans Mono', monospace;
  }}
  hr {{
    border: none;
    border-top: 1px solid #cbd5e1;
    margin: 18px 0;
  }}
  .katex-display {{ margin: 0.3em 0 !important; }}
  .katex {{ font-size: 1.0em !important; }}
</style>
</head>
<body>
  <section class="cover">
    <div>
      <span class="cover-badge">ترجمه کامل تخصصی • IEEE Access 2020</span>
      <h1>مدل‌سازی و تحلیل داده‌های زوال عملکرد برای ارزیابی قابلیت اطمینان: یک مقاله مروری</h1>
      <div class="en-title">Modeling and Analysis of Performance Degradation Data for Reliability Assessment: A Review</div>
    </div>
    <div class="cover-meta">
      <div><strong>نویسندگان اصلی:</strong> Song Li، Zhiyong Chen، Qiaobin Liu، Wenku Shi و Kunheng Li</div>
      <div><strong>وابستگی:</strong> آزمایشگاه کلیدی دولتی شبیه‌سازی و کنترل خودرو، دانشگاه جیلین، چین</div>
      <div><strong>مشخصات انتشار:</strong> IEEE Access، جلد ۸، صفحات ۷۴۶۴۸–۷۴۶۷۸ (سال ۲۰۲۰)</div>
      <div><strong>محتوای این نسخه:</strong> ترجمه منسجم بخش‌های ۱ تا ۶ همراه با ۱۴ معادله، ۲ جدول مروری، شرح ۷ شکل و ارجاعات درون‌متنی [1] تا [296]</div>
    </div>
    <div class="cover-footer">
      <span>تهیه‌شده با واژه‌نامه یکپارچه و ویراستاری تخصصی فارسی</span>
      <span>DOI: 10.1109/ACCESS.2020.2987332</span>
    </div>
  </section>
  <main>
    {body_html}
  </main>
<script>
  document.addEventListener("DOMContentLoaded", function() {{
    renderMathInElement(document.body, {{
      delimiters: [
        {{left: "$$", right: "$$", display: true}},
        {{left: "$", right: "$", display: false}}
      ],
      throwOnError: false
    }});
  }});
</script>
</body>
</html>
"""

HTML_PATH.write_text(html, encoding='utf-8')
print('Wrote HTML:', HTML_PATH)

cmd = [
    'google-chrome',
    '--headless=new',
    '--disable-gpu',
    '--no-sandbox',
    '--allow-file-access-from-files',
    '--no-pdf-header-footer',
    '--virtual-time-budget=8000',
    f'--print-to-pdf={PDF_PATH}',
    f'file://{HTML_PATH}'
]
res = subprocess.run(cmd, capture_output=True, text=True)
print('Chrome exit:', res.returncode)
if res.stderr:
    print('Chrome stderr (tail):', res.stderr[-500:])
print('PDF exists:', PDF_PATH.exists(), 'size:', PDF_PATH.stat().st_size if PDF_PATH.exists() else 0)
