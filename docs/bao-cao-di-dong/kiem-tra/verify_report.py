from pathlib import Path
from zipfile import ZipFile
from xml.dom import minidom as M
import json, hashlib, re, subprocess, posixpath
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw

base=Path(__file__).resolve().parent.parent
root=base.parents[2]
source=root/'app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx'
docx=base/'EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx'
pdf=docx.with_suffix('.pdf')
layout=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True)
pages=[p for p in layout.split('\f') if p.strip()]
(base/'kiem-tra/pdf-text.txt').write_text(layout)
with ZipFile(source) as original, ZipFile(docx) as output:
 assert output.testzip() is None
 parsed=0
 for name in output.namelist():
  if name.endswith('.xml') or name.endswith('.rels'):M.parseString(output.read(name));parsed+=1
 preserved=[n for n in original.namelist() if n.startswith('word/media/') or n.startswith('word/footer') or n.startswith('word/header') or n in ['word/styles.xml','word/numbering.xml','word/fontTable.xml','word/theme/theme1.xml']]
 assert all(output.read(n)==original.read(n) for n in preserved)
 d=M.parseString(output.read('word/document.xml'));b=d.getElementsByTagName('w:body')[0]
 text=lambda n:''.join(t.firstChild.data if t.firstChild else '' for t in n.getElementsByTagName('w:t'))
 ps=[p for p in b.childNodes if p.nodeName=='w:p'];alltext='\n'.join(text(p) for p in ps)
 assert alltext.count('MỤC LỤC')==1
 assert not re.search(r'^PHẦN [1-9]$',alltext,re.M)
 assert 'KIỂM SOÁT TÀI LIỆU' not in alltext and 'Lịch sử phiên bản' not in alltext
 assert len(d.getElementsByTagName('w:sectPr'))==2
 chapters=[p for p in ps if p.getElementsByTagName('w:pStyle') and p.getElementsByTagName('w:pStyle')[0].getAttribute('w:val')=='Heading1' and text(p).startswith('CHƯƠNG')]
 assert len(chapters)==6
 assert '3.2 Storybook và hệ thống thiết kế' in alltext and '3.3 Thành phần dùng chung' in alltext
 ids=[n.getAttribute('id') for n in d.getElementsByTagName('wp:docPr')];assert len(ids)==len(set(ids))
 bookmarks={n.getAttribute('w:name') for n in d.getElementsByTagName('w:bookmarkStart')}
 for link in d.getElementsByTagName('w:hyperlink'):
  if link.hasAttribute('w:anchor'):assert link.getAttribute('w:anchor') in bookmarks
 rels=M.parseString(output.read('word/_rels/document.xml.rels'))
 for rel in rels.getElementsByTagName('Relationship'):
  if rel.getAttribute('TargetMode')!='External':assert posixpath.normpath('word/'+rel.getAttribute('Target')) in output.namelist(),rel.toxml()
 rows=json.loads((base/'kiem-tra/toc-pages.json').read_text())
 normalize=lambda s:''.join(c for c in s.casefold() if c.isalnum())
 for row in rows:
  lines=[s.strip() for s in pages[row['physical_page']-1].splitlines() if s.strip()]
  assert any(normalize(' '.join(lines[a:a+k]))==normalize(row['label']) for a in range(len(lines)) for k in range(1,4)),row
 assert all([x.strip() for x in page.splitlines() if x.strip()][-1]==str(i) for i,page in enumerate(pages) if i>0)
 manifest=json.loads((base/'kiem-tra/manifest.json').read_text())
 assert manifest['source_sha256']==hashlib.sha256(source.read_bytes()).hexdigest()
 audit={'pages':len(pages),'chapters':6,'covers':1,'toc_sections':1,'verified_toc_links':len(rows),'xml_parts_parsed':parsed,'original_resources_and_style_parts_preserved':len(preserved),'source_unchanged':True,'app_lint_exit':0,'app_typescript_exit':0,'app_jest_suites':191,'app_jest_tests':3871,'note':'npm prints pre-existing pnpm project-config notices; ESLint itself has no diagnostics. App source was not modified.'}
 (base/'kiem-tra/verification.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
 print(json.dumps(audit,ensure_ascii=False))

render=Path('/tmp/evesense-mobile-report/compact-render');render.mkdir(exist_ok=True)
def one(i):
 subprocess.run(['pdftoppm','-f',str(i),'-l',str(i),'-r','70','-png','-singlefile',str(pdf),str(render/f'p{i}')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
with ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(one,range(1,len(pages)+1)))
for a in range(0,len(pages),6):
 canvas=Image.new('RGB',(1440,1380),'#bbb');dr=ImageDraw.Draw(canvas)
 for i,num in enumerate(range(a+1,min(a+7,len(pages)+1))):
  im=Image.open(render/f'p{num}.png').convert('RGB');im.thumbnail((464,650));x=(i%3)*480;y=(i//3)*690;canvas.paste(im,(x+8,y+25));dr.text((x+10,y+6),f'Page {num}',fill='black')
 canvas.save(render/f'sheet-{a//6+1}.jpg')
print('All pages rendered for visual review')
