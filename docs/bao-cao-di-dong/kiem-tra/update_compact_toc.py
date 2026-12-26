from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.dom import minidom as M
import subprocess, unicodedata, json

OUT=Path(__file__).resolve().parent.parent
path=OUT/'EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx'
layout=subprocess.check_output(['pdftotext','-layout',str(path.with_suffix('.pdf')),'-'],text=True)
pages=layout.split('\f')
normalize=lambda s:''.join(c for c in unicodedata.normalize('NFKC',s).casefold() if c.isalnum())
with ZipFile(path) as z:package={n:z.read(n) for n in z.namelist()}
d=M.parseString(package['word/document.xml']);body=d.getElementsByTagName('w:body')[0]
ps=[p for p in body.childNodes if p.nodeName=='w:p']
text=lambda p:''.join(t.firstChild.data if t.firstChild else '' for t in p.getElementsByTagName('w:t'))
results=[]
for row in ps:
 ts=list(row.getElementsByTagName('w:t'))
 if not ts or not row.getElementsByTagName('w:tab') or not ts[-1].firstChild:continue
 if not ts[-1].firstChild.data.isdigit():continue
 if not any(t.getAttribute('w:leader')=='dot' for t in row.getElementsByTagName('w:tab')):continue
 label=''.join(t.firstChild.data if t.firstChild else '' for t in ts[:-1])
 candidates=[]
 for idx,page in enumerate(pages):
  lines=[s.strip() for s in page.splitlines() if s.strip()]
  if any(normalize(' '.join(lines[a:a+k]))==normalize(label) for a in range(len(lines)) for k in range(1,4)):
   candidates.append(idx)
 assert candidates,label
 page_index=max(candidates)
 targets=[p for p in ps if normalize(text(p))==normalize(label) and p is not row]
 assert len(targets)==1,(label,len(targets))
 target=targets[0];ts[-1].firstChild.data=str(page_index)
 bid=40000+len(results);name=f'MobileReportRef{bid}'
 begin=d.createElement('w:bookmarkStart');begin.setAttribute('w:id',str(bid));begin.setAttribute('w:name',name)
 target.insertBefore(begin,next((n for n in target.childNodes if n.nodeName!='w:pPr'),None))
 end=d.createElement('w:bookmarkEnd');end.setAttribute('w:id',str(bid));target.appendChild(end)
 link=d.createElement('w:hyperlink');link.setAttribute('w:anchor',name);link.setAttribute('w:history','1')
 for n in list(row.childNodes):
  if n.nodeName=='w:r':link.appendChild(n)
 row.appendChild(link)
 results.append({'label':label,'page':page_index,'physical_page':page_index+1,'bookmark':name})
package['word/document.xml']=d.toxml(encoding='UTF-8')
app=M.parseString(package['docProps/app.xml'])
app.getElementsByTagName('Pages')[0].firstChild.data=str(len([p for p in pages if p.strip()]))
package['docProps/app.xml']=app.toxml(encoding='UTF-8')
with ZipFile(path,'w',ZIP_DEFLATED) as z:
 for name,data in package.items():z.writestr(name,data)
(OUT/'kiem-tra/toc-pages.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
print('Updated unified TOC:',len(results),'linked entries')
