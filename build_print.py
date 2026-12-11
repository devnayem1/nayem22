from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth
from pathlib import Path
from PIL import Image
import base64
P=Path(__file__).parent; A=P/'brand'/'nutmeg-logo-transparent.png'; img=Image.open(A)
NAVY=HexColor('#01306B'); DEEP=HexColor('#06182B'); CYAN=HexColor('#29ABE2'); CHAR=HexColor('#282F3B')

def logo(c,x,y,w,h): c.drawImage(str(A),x,y,w,h,mask='auto',preserveAspectRatio=True,anchor='c')
def txt(c,s,x,y,size=8,color=white,font='Helvetica'):
 c.setFillColor(color); c.setFont(font,size); c.drawString(x,y,s)
def line(c,x1,y1,x2,y2,color=CYAN,width=1): c.setStrokeColor(color); c.setLineWidth(width); c.line(x1,y1,x2,y2)
# business card 2 sides, 3.75 x 2.25 with 0.125 bleed around 3.5 x 2
w,h=3.75*72,2.25*72
c=canvas.Canvas(str(P/'print'/'business-card-front-back.pdf'),pagesize=(w,h))
# front
c.setFillColor(DEEP);c.rect(0,0,w,h,fill=1,stroke=0)
c.setFillColor(NAVY);p=c.beginPath();p.moveTo(w*.70,0);p.lineTo(w,0);p.lineTo(w,h);p.lineTo(w*.89,h);p.close();c.drawPath(p,fill=1,stroke=0)
logo(c,22,29,w*.72,h*.72)
line(c,22,20,w-22,20,CYAN,.7)
txt(c,'PERSPECTIVE  ELEVATED',22,10,6.4,white,'Helvetica-Bold')
c.showPage()
# back
c.setFillColor(DEEP);c.rect(0,0,w,h,fill=1,stroke=0)
c.setFillColor(CYAN);c.rect(0,h-5,w,5,fill=1,stroke=0)
txt(c,'GERRY BAGLEY',22,h-27,13,white,'Helvetica-Bold')
txt(c,'OWNER  |  FAA CERTIFIED REMOTE PILOT',22,h-40,6.4,CYAN,'Helvetica-Bold')
line(c,22,h-49,w-22,h-49,HexColor('#34516c'),.6)
txt(c,'nutmegaerialmedia.com',22,h-65,7.5,white)
txt(c,'gerry@nutmegaerialmedia.com',22,h-78,7.5,white)
line(c,w*.57,23,w*.57,h-59,HexColor('#34516c'),.6)
txt(c,'SERVICES',w*.62,h-65,6.5,CYAN,'Helvetica-Bold')
for i,s in enumerate(['Real Estate Photography','Golf & Recreation','Property & Roof Inspections','Construction & Agriculture','Events & Promotional Media']): txt(c,s,w*.62,h-78-i*10,5.6,white)
txt(c,'PERSPECTIVE ELEVATED',22,10,6.2,CYAN,'Helvetica-Bold')
c.save()
# circular decal 5.25in incl 0.125 bleed; content circle 5in
s=5.25*72;c=canvas.Canvas(str(P/'print'/'5-inch-circular-vinyl-decal.pdf'),pagesize=(s,s))
c.setFillColor(DEEP);c.circle(s/2,s/2,s/2,fill=1,stroke=0)
c.setStrokeColor(CYAN);c.setLineWidth(2);c.circle(s/2,s/2,s/2-10,fill=0,stroke=1)
c.setStrokeColor(NAVY);c.setLineWidth(1);c.circle(s/2,s/2,s/2-17,fill=0,stroke=1)
logo(c,36,s*.38,s-72,s*.34)
c.setFillColor(CYAN);c.setFont('Helvetica-Bold',8);c.drawCentredString(s/2,39,'PERSPECTIVE  ELEVATED')
c.setFillColor(white);c.setFont('Helvetica',6);c.drawCentredString(s/2,27,'NUTMEGAERIALMEDIA.COM')
c.save()
# bumper sticker 10.25x3.25 incl bleed
w,h=10.25*72,3.25*72;c=canvas.Canvas(str(P/'print'/'bumper-sticker-10x3.pdf'),pagesize=(w,h))
c.setFillColor(DEEP);c.rect(0,0,w,h,fill=1,stroke=0)
c.setFillColor(NAVY);p=c.beginPath();p.moveTo(w*.78,0);p.lineTo(w,0);p.lineTo(w,h);p.lineTo(w*.90,h);p.close();c.drawPath(p,fill=1,stroke=0)
logo(c,22,25,w*.57,h*.77)
line(c,w*.63,35,w*.63,h-35,CYAN,1)
txt(c,'AERIAL PHOTOGRAPHY',w*.67,h-55,9,CYAN,'Helvetica-Bold')
txt(c,'& VIDEOGRAPHY',w*.67,h-70,9,CYAN,'Helvetica-Bold')
txt(c,'nutmegaerialmedia.com',w*.67,h-100,8,white,'Helvetica-Bold')
txt(c,'PERSPECTIVE ELEVATED',w*.67,37,7,white,'Helvetica-Bold')
c.save()
# print guide
(P/'print'/'PRINT-SPECS.txt').write_text('''NUTMEG AERIAL MEDIA — PRINT ARTWORK\n\nBusiness card: 3.75 x 2.25 in PDF (includes 0.125 in bleed on each edge; trim size 3.5 x 2 in). Two pages: front, then back.\nCircular decal: 5.25 x 5.25 in PDF (includes 0.125 in bleed; nominal trim diameter 5 in).\nBumper sticker: 10.25 x 3.25 in PDF (includes 0.125 in bleed; nominal trim size 10 x 3 in).\n\nPlease confirm final stock, cutline, safe area, color profile and bleed requirements with the selected printer before production. The artwork uses the supplied raster logo, not an independently redrawn vector master. Request the original AI/EPS/SVG logo from the original designer for fully scalable production.\n''')
# shirt artwork SVG with embedded PNG
b64=base64.b64encode(A.read_bytes()).decode()
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="12in" height="8in" viewBox="0 0 1200 800"><rect width="1200" height="800" fill="none"/><image href="data:image/png;base64,{b64}" x="90" y="180" width="1020" height="302" preserveAspectRatio="xMidYMid meet"/><text x="600" y="565" text-anchor="middle" fill="#29ABE2" font-family="Arial,sans-serif" font-size="35" letter-spacing="12">PERSPECTIVE ELEVATED</text><path d="M270 615 H930" stroke="#29ABE2" stroke-width="3"/></svg>'''
(P/'print'/'tshirt-back-artwork.svg').write_text(svg)
