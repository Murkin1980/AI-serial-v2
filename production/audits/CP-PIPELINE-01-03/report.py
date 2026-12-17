from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import HexColor
from pathlib import Path
from textwrap import wrap
import re
for k,v in [('R',''),('B','-Bold')]:fm.registerFont(TTFont(k,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+v+'.ttf'))
c=Canvas('AI-SERIAL-PIPELINE-RU.pdf',pagesize=(595,842),invariant=1)
c.setTitle('AI Serial • Аудит производства видео')
def txt(x,y,s,z=10,f='R',color='193149'):
 c.setFillColor(HexColor('#'+color));c.setFont(f,z);c.drawString(x,y,s)
def page(label):
 
 txt(38,801,'AI SERIAL    /    PRODUCTION     +     01—03',9,'B','008577')
 txt(455,801,'17.12.2026     /     %02d'%c.getPageNumber(),9,'B')
 c.setStrokeColor(HexColor('#bfd5db'));c.line(38,785,557,785)
 txt(38,29,'REUSE_COMPONENT      •      $0      /      '+label,8,'B','45637b')
def para(s,y,z=10.4,b=False):
 s=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('**','').replace('`','')
 f='B' if b else 'R';l=''
 for w in s.split():
  if fm.stringWidth(l+' '+w,f,z)>513:
   txt(38,y,l,z,f,'007768' if b else '193149');y-=z*1.4;l=''
  l=(l+' '+w).strip()
 txt(38,y,l,z,f,'007768' if b else '193149');return y-z*1.4-5
def pic(p,x,y,w,h):
 c.drawImage(p,x,y,w,h,preserveAspectRatio=True,mask='auto')
def section(title,lines,label='Анализ'):
 page(label);txt(38,746,title,18,'B');y=710
 for s in lines:
  if not s.strip():continue
  b=s.startswith('## ');s=s.replace('## ','')
  if y<62+len(s)*.135:
   c.showPage();page(label);y=751
  y=para(s,y,10.5 if b else 9.5,b)
 c.showPage()
def md(n):return Path(n+'.md').read_text().splitlines()[1:]
section('Производство видео   /   Итог',md('EXECUTIVE-REPORT'),'Решение')
page('Архитектура');txt(38,750,'Что уже связано в проекте',18,'B');pic('AS-IS.png',35,485,525,240)
txt(38,463,'Пунктир — передача не подтверждена. Справа — отдельная проверка.',10)
txt(38,422,'Предлагаемый процесс',18,'B');pic('PROPOSED.png',34,63,528,340);c.showPage()
page('Наблюдения');txt(38,746,'Границы визуальной проверки',18,'B')
pic('evidence/pilot.jpg',37,525,248,200);pic('evidence/a.jpg',296,525,260,200)
para('Слева — кадр 240 сцены E01-S006. Справа — сравнение A/B/C. Блокинг спальни и кандидаты лица не дают основания утвердить внешность Армана.',510)
pic('evidence/demo.jpg',38,381,517,88);pic('evidence/c.jpg',38,141,517,230)
para('Вверху — кадры 1, 10, 192 и 240 демо. Ниже — контактный лист. Контакт губ требует более крупного плана и проверки вычисленной геометрии.',114);c.showPage()
section('Удалённый расчёт',md('KAGGLE-EVIDENCE'))
section('Пилот и контракты',[l for l in md('AI-SERIAL-PIPELINE-AS-IS') if not l.startswith('!')])
a='\n'.join(md('CP-PIPELINE-01-REPOSITORY-AUDIT')).split('## ')
for title,parts in [('Внешние проекты',a[:3]),('Монтаж и управление',a[3:6]),('Инструменты OpenTV',a[6:])]:
 section(title,('\n## '.join(['']+parts)).splitlines())
for name,title in [('COMPONENT-REUSE-MATRIX','Выбор компонентов')]:
 import json
 rows=json.loads(Path(name+'.json').read_text())
 for j in (0,10):
  section(title+'   /   '+str(j+1)+'–'+str(j+10),[t for r in rows[j:j+10] for t in ['## '+r['function']+'   /   '+r['external'],r['current']+' → '+r['recommendation']+'. Ограничение — '+r['constraint']+'.']])
for n,t in [('AI-SERIAL-PIPELINE-PROPOSED','Управление сегментами'),('ANIMATION-SOLUTIONS-MATRIX','Риг, движение и речь'),('HARDWARE-REQUIREMENTS','Ресурсы'),('CP-PIPELINE-03-SECURITY-LICENSE-AUDIT','Периметр и лицензии'),('PRODUCTION-COST-ANALYSIS','Стоимость принятой секунды'),('CP-PIPELINE-04-09-ROADMAP','Условия следующих проверок')]:
 lines=[s.replace('|','   /   ').strip(' /') for s in md(n) if not s.startswith(('!','|---','```','{'))]
 if n.startswith('CP-PIPELINE-03'):
  k=lines.index('## Предлагаемая изоляция');section(t,lines[:k]);lines=lines[k:];t='Изоляция и коммерческое использование'
 if n.startswith('CP-PIPELINE-04'):
  k=next(i for i,l in enumerate(lines) if l.startswith('## 07'));section(t,lines[:k]);lines=lines[k:];t='Приёмка и экономика'
 section(t,lines)
c.save()
