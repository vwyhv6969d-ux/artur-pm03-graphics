import csv
from pathlib import Path
from xml.sax.saxutils import escape

with open("tickets.csv", encoding="utf-8-sig", newline="") as src:
    rows = [(r["Категория"], int(r["Обращения"])) for r in csv.DictReader(src)]
if len(rows) != 4 or any(n <= 0 for _, n in rows):
    raise ValueError("Для макета нужны четыре положительных значения")
rows.sort(key=lambda r: -r[1])
total = sum(n for _, n in rows)
ink, teal, accent = "#132D40", "#176D73", "#BE4822"
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">',
       '<title>Обращения в техподдержку за неделю</title>']
def rect(key,x,y,w,h,color):
    svg.append(f'<rect id="{key}" x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')
def label(x,y,s,size,color=ink,bold=False,anchor="start"):
    weight = 700 if bold else 400
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(str(s))}</text>')
rect("paper",0,0,1200,800,"#FAF8F1")
rect("rule",62,55,50,6,accent)
label(129,65,"СЛУЖБА ПОДДЕРЖКИ     /     ЗА НЕДЕЛЮ",22,teal,True)
label(62,151,"По каким вопросам обращались",57,ink,True)
lead=rows[0][1]
label(62,215,f"Из {total} обращений {lead} касались доступа. Это {lead/total:.0%} всех обращений.".replace("%"," %"),32)
label(62,303,"Тема",23,teal,True)
label(310,303,"Число обращений",23,teal,True)
label(1136,303,"Доля",23,teal,True,"end")
for j,(name,n) in enumerate(rows):
    y=342+j*86
    width=round(624*n/lead,4)
    rect(f"bar{j+1}",310,y,width,46,teal)
    label(62,y+35,name,36)
    label(330+width,y+35,n,34,ink,True)
    share=f"{100*n/total:.1f}".removesuffix(".0").replace(".",",")
    label(1136,y+35,share+" %",32,ink,False,"end")
rect("baseline",62,702,1074,2,"#B2C1BB")
label(62,753,"Учебные данные. Каждое обращение учтено один раз.",23)
svg.append("</svg>")
Path("draft.svg").write_text("\n".join(svg), encoding="utf-8")
