"""Make the B&N Detailing QR code + printable flyer.

Usage:  python3 make_flyer.py https://your-site-url.com
Makes:  qr.png (big QR code), flyer.html and flyer.pdf
        (2 flyers per letter page; cut in half -> 250 sheets = 500 flyers)
Needs:  pip install segno   (and Playwright for the PDF)
"""
import sys, io, pathlib, subprocess

here = pathlib.Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else None

if url:
    import segno
    qr = segno.make(url, error="h")
    qr.save(here / "qr.png", scale=30, border=2)
    buf = io.BytesIO()
    qr.save(buf, kind="svg", scale=10, border=0, dark="#0b1530", xmldecl=False, svgns=True)
    qr_svg = buf.getvalue().decode()
    shown = url.replace("https://", "").replace("http://", "").rstrip("/")
else:
    qr_svg = '<div style="width:100%;aspect-ratio:1;display:grid;place-items:center;border:3px dashed #0b1530;font:700 18px Inter;text-align:center">DRAFT<br>QR goes here<br>once the site is live</div>'
    shown = "your-site-url-here"

one = f"""
<div class="fly">
  <div class="top">
    <div class="logo">B<span>&amp;</span>N Detailing</div>
    <div class="h">Your car, detailed<br>in your driveway.</div>
    <div class="s">Mobile interior + exterior detailing · Aurora, CO</div>
  </div>
  <div class="mid">
    <div class="list">
      <div class="row"><b>Exterior Shine</b><i>$69</i></div>
      <div class="row"><b>Interior Deep Clean</b><i>$99</i></div>
      <div class="row hot"><b>Full Detail</b><i>$149</i></div>
      <div class="small">Car prices. Midsize SUVs/trucks a bit more.<br>Big SUVs &amp; vans: free quote.</div>
      <div class="code">$20 OFF your first Full Detail<br>code <b>NEIGHBOR20</b></div>
    </div>
    <div class="qr">
      {qr_svg}
      <div class="scan">Scan to book<br>in 60 seconds</div>
    </div>
  </div>
  <div class="bot">We come to you · Pay after the job · {shown}</div>
</div>"""

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>B&amp;N Detailing flyer</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;900&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
@page{{size:letter;margin:0}}
*{{box-sizing:border-box}}body{{margin:0;font-family:Inter,sans-serif;color:#0b1530}}
.page{{width:8.5in;height:11in;display:grid;grid-template-rows:1fr 1fr}}
.fly{{border-bottom:1px dashed #999;display:grid;grid-template-rows:auto 1fr auto;overflow:hidden}}
.fly:last-child{{border:0}}
.top{{background:#1546d6;color:#fff;padding:.2in .4in .16in}}
.logo{{font:900 20pt Archivo}}.logo span{{color:#e4ff3a}}
.h{{font:900 26pt/1.02 Archivo;margin:.05in 0}}
.s{{font-size:12pt;color:#dbe4ff}}
.mid{{display:grid;grid-template-columns:1fr 2.2in;gap:.3in;padding:.14in .4in;align-items:center}}
.row{{display:flex;justify-content:space-between;font-size:15pt;padding:.06in 0;border-bottom:2px solid #d6def7}}
.row i{{font:900 17pt Archivo;font-style:normal}}
.row.hot{{background:#e4ff3a;padding:.06in .1in;border:0;margin-top:.04in}}
.small{{font-size:9.5pt;color:#4a5578;margin:.08in 0}}
.code{{background:#0b1530;color:#fff;font-size:12pt;padding:.08in .12in;border-radius:8px;text-align:center}}
.code b{{color:#e4ff3a;font:900 14pt Archivo}}
.qr svg{{width:100%;height:auto;display:block}}
.scan{{font:900 15pt/1.1 Archivo;text-align:center;margin-top:.08in;color:#1546d6}}
.bot{{background:#e4ff3a;text-align:center;font:700 12pt Inter;padding:.12in}}
</style></head><body><div class="page">{one}{one}</div></body></html>"""

(here / "flyer.html").write_text(html)
print("wrote flyer.html" + (" and qr.png" if url else " (DRAFT, no QR yet)"))

js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{(here/'flyer.html').resolve()}');await p.waitForTimeout(1500);
await p.pdf({{path:'{(here/'flyer.pdf').resolve()}',format:'Letter',printBackground:true}});await b.close();}})();"""
try:
    subprocess.run(["node", "-e", js], check=True)
    print("wrote flyer.pdf")
except Exception as e:
    print("PDF skipped (open flyer.html in Chrome and print instead):", e)
