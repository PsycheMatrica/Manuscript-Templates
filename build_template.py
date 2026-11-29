"""Build the original macro-free Word template without reading a source template.

Copyright 2026 GyeongCheol Cho. CC BY-NC-SA 4.0.
Run with Python 3 and lxml. Output is deterministic except ZIP timestamps.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as E

BASE = Path(__file__).parent / 'templates/APA7/Methodological-Paper'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M='http://schemas.openxmlformats.org/officeDocument/2006/math'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
NS={'w':W,'m':M,'r':R}

def node(tag, **attrs):
    prefix, local=tag.split(':')
    el=E.Element('{'+NS[prefix]+'}'+local)
    for k,v in attrs.items(): el.set('{'+W+'}'+k,str(v))
    return el

def add(parent,tag,**attrs):
    el=node(tag,**attrs);parent.append(el);return el

def run(p,text,bold=False,italic=False,style=None):
    r=add(p,'w:r')
    if bold or italic or style:
        rp=add(r,'w:rPr')
        if bold:add(rp,'w:b')
        if italic:add(rp,'w:i')
        if style:add(rp,'w:rStyle',val=style)
    t=add(r,'w:t');t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=text
    return r

def para(parent,text='',style='Normal',page=False):
    p=add(parent,'w:p');pr=add(p,'w:pPr');add(pr,'w:pStyle',val=style)
    if page:add(pr,'w:pageBreakBefore')
    if text:run(p,text)
    return p

def field(p,code,cached):
    r=add(p,'w:r');add(r,'w:fldChar',fldCharType='begin')
    r=add(p,'w:r');i=add(r,'w:instrText');i.set('{http://www.w3.org/XML/1998/namespace}space','preserve');i.text=' '+code+' '
    r=add(p,'w:r');add(r,'w:fldChar',fldCharType='separate')
    run(p,cached)
    r=add(p,'w:r');add(r,'w:fldChar',fldCharType='end')

bookmark_id=0
def bookmark(p,name,writer):
    global bookmark_id
    bookmark_id+=1
    add(p,'w:bookmarkStart',id=bookmark_id,name=name);writer();add(p,'w:bookmarkEnd',id=bookmark_id)

def ref(p,name,cached):field(p,'REF '+name+' \\h \\* CHARFORMAT',cached)

styles=E.Element('{'+W+'}styles',nsmap={'w':W})
defaults=add(styles,'w:docDefaults');rp=add(add(defaults,'w:rPrDefault'),'w:rPr')
add(rp,'w:rFonts',ascii='Times New Roman',hAnsi='Times New Roman',eastAsia='Malgun Gothic',cs='Times New Roman')
add(rp,'w:sz',val=24);add(rp,'w:color',val='000000');add(rp,'w:lang',val='en-US')

def style(sid,name,align='left',indent=0,bold=False,italic=False,page=False,keep=False,line=480,kind='paragraph',size=24):
    s=add(styles,'w:style',type=kind,styleId=sid)
    if sid=='Normal':s.set('{'+W+'}default','1')
    elif sid not in ['Title','Caption','Heading1','Heading2','Heading3','Heading4','Heading5']:s.set('{'+W+'}customStyle','1')
    add(s,'w:name',val=name)
    if kind=='paragraph' and sid!='Normal':add(s,'w:basedOn',val='Normal')
    add(s,'w:qFormat');add(s,'w:uiPriority',val=10)
    if kind=='paragraph':
        add(s,'w:next',val='Normal');pr=add(s,'w:pPr')
        add(pr,'w:spacing',before=0,after=0,line=line,lineRule='auto')
        add(pr,'w:ind',left=0,right=0,firstLine=indent);add(pr,'w:jc',val=align);add(pr,'w:widowControl')
        if keep:add(pr,'w:keepNext');add(pr,'w:keepLines')
        if page:add(pr,'w:pageBreakBefore')
        if sid.startswith('Heading'):add(pr,'w:outlineLvl',val=int(sid[-1])-1)
    rp=add(s,'w:rPr');add(rp,'w:rFonts',ascii='Times New Roman',hAnsi='Times New Roman',eastAsia='Malgun Gothic',cs='Times New Roman')
    add(rp,'w:sz',val=size);add(rp,'w:color',val='000000');add(rp,'w:b',val=int(bold));add(rp,'w:i',val=int(italic))
    return s

style('Normal','Normal',indent=720)
style('Title','Title','center',bold=True,keep=True)
for i in range(1,6):
    s=style('Heading'+str(i),'heading '+str(i),'center' if i==1 else 'left',720 if i>3 else 0,True,i in [3,5],keep=True)
    add(s,'w:link',val='Heading'+str(i)+'Char')
    c=style('Heading'+str(i)+'Char','Heading '+str(i)+' Char',bold=True,italic=i in [3,5],kind='character')
    add(c,'w:link',val='Heading'+str(i))
for sid,name,al,b,i,pg,k,ln in [
 ('TitlePageTitle','Title Page Title','center',True,False,False,True,480),
 ('TitlePageText','Title Page Text','center',False,False,False,False,480),
 ('AuthorNoteHeading','Author Note Heading','center',True,False,False,True,480),
 ('AuthorNote','Author Note','left',False,False,False,False,480),
 ('SectionLabel','Section Label','center',True,False,True,True,480),
 ('AbstractText','Abstract Text','left',False,False,False,False,480),
 ('Keywords','Keywords','left',False,False,False,False,480),
 ('Caption','Caption','left',True,False,False,True,480),
 ('TableTitle','Table Title','left',False,True,False,True,480),
 ('FigureTitle','Figure Title','left',False,True,False,True,480),
 ('TableBody','Table Body','left',False,False,False,False,240),
 ('TableColumnHeading','Table Column Heading','center',False,False,False,True,240),
 ('TableNote','Table Note','left',False,False,False,False,480),
 ('FigureImage','Figure Image','center',False,False,False,True,480),
 ('FigureNote','Figure Note','left',False,False,False,False,480),
 ('Equation','Equation','center',False,False,False,False,480),
 ('EquationNumberParagraph','Equation Number Paragraph','right',False,False,False,False,480),
 ('ReferencesHeading','References Heading','center',True,False,True,True,480),
 ('ReferenceEntry','Reference Entry','left',False,False,False,False,480),
 ('AppendixLabel','Appendix Label','center',True,False,True,True,480),
 ('AppendixTitle','Appendix Title','center',True,False,False,True,480),
 ('Header','header','left',False,False,False,False,480),
 ('FootnoteText','Footnote Text','left',False,False,False,False,240),
]:
    s=style(sid,name,al,0,b,i,pg,k,ln,size=20 if sid=='FootnoteText' else 24)
    if sid=='ReferenceEntry':
        ind=s.find('w:pPr/w:ind',NS);ind.attrib.clear();ind.set('{'+W+'}left','720');ind.set('{'+W+'}hanging','720')
    if sid=='Keywords':s.find('w:pPr/w:ind',NS).set('{'+W+'}firstLine','720')
style('EquationNumber','Equation Number',kind='character')
for sid,name in [('APATable','APA Table'),('EquationLayout','Equation Layout')]:
    s=style(sid,name,kind='table');tp=add(s,'w:tblPr');b=add(tp,'w:tblBorders')
    for edge in ['top','left','bottom','right','insideH','insideV']:
        add(b,'w:'+edge,val='single' if sid=='APATable' and edge in ['top','bottom'] else 'nil',sz=4,color='000000')

doc=E.Element('{'+W+'}document',nsmap=NS);body=add(doc,'w:body')
p=para(body,'A Methodological Study of a Statistical Model','TitlePageTitle');add(p.find('w:pPr',NS),'w:spacing',before=1440,after=240,line=480,lineRule='auto')
para(body,'[Author names]','TitlePageText');para(body,'[Department and institution]','TitlePageText')
p=para(body,'Author Note','AuthorNoteHeading');add(p.find('w:pPr',NS),'w:spacing',before=480,after=0,line=480,lineRule='auto')
para(body,'[Add author identifiers, disclosures, and correspondence details as required.]','AuthorNote')
para(body,'[Replace every bracketed prompt with manuscript content before submission.]','AuthorNote')
para(body,'Abstract','SectionLabel')
para(body,'[Summarize the problem, proposed method, evaluation, and principal findings in one paragraph. Follow the journal’s length requirement.]','AbstractText')
p=para(body,style='Keywords');run(p,'Keywords: ',italic=True);run(p,'[topic], [method], [application]')
para(body,'A Methodological Study of a Statistical Model','Title',page=True)
para(body,'[Introduce the research question, explain the limits of existing approaches, and state the contribution. Use the paper title above in place of an Introduction heading.]')
para(body,'Method','Heading1')
para(body,'[Define the model and its assumptions, then explain the estimation or testing steps.]')
p=para(body);run(p,'The illustrative model appears in Equation ');ref(p,'Equation_Example','(1)');run(p,'. Replace the mathematical expression with your model.')
t=add(body,'w:tbl');pr=add(t,'w:tblPr');add(pr,'w:tblStyle',val='EquationLayout');add(pr,'w:tblW',w=9360,type='dxa');add(pr,'w:tblLayout',type='fixed');grid=add(t,'w:tblGrid')
for width in [8280,1080]:add(grid,'w:gridCol',w=width)
row=add(t,'w:tr')
for idx,width in enumerate([8280,1080]):
    cell=add(row,'w:tc');cp=add(cell,'w:tcPr');add(cp,'w:tcW',w=width,type='dxa');add(cp,'w:vAlign',val='center')
    p=para(cell,style='Equation' if idx==0 else 'EquationNumberParagraph')
    if idx==0:
        # The negative right indent offsets the number cell, centering the equation
        # on the full text width while leaving the right cell for its number.
        add(p.find('w:pPr',NS),'w:ind',left=0,right=-1080,firstLine=0)
        math=add(p,'m:oMath');mr=add(math,'m:r');mt=add(mr,'m:t');mt.text='y = βx + ε'
    else:
        def eqnumber():run(p,'(');field(p,'SEQ Equation \\* ARABIC','1');run(p,')')
        bookmark(p,'Equation_Example',eqnumber)
para(body,'Simulation','Heading1')
p=para(body);run(p,'[Describe conditions, replications, evaluation measures, and results.] Summarize results in ');ref(p,'Table_Example','Table 1');run(p,' and display the main pattern in ');ref(p,'Figure_Example','Figure 1');run(p,'.')
p=para(body,style='Caption')
def tablecaption():run(p,'Table ');field(p,'SEQ Table \\* ARABIC','1')
bookmark(p,'Table_Example',tablecaption)
para(body,'Performance Across Simulation Conditions','TableTitle')
t=add(body,'w:tbl');pr=add(t,'w:tblPr');add(pr,'w:tblStyle',val='APATable');add(pr,'w:tblW',w=9360,type='dxa');add(pr,'w:tblLook',firstRow=1,noVBand=1,noHBand=1,val='04A0')
g=add(t,'w:tblGrid')
for width in [4560,2400,2400]:add(g,'w:gridCol',w=width)
for ri,values in enumerate([['Condition','Bias','RMSE'],['[Condition 1]','[value]','[value]'],['[Condition 2]','[value]','[value]']]):
    row=add(t,'w:tr');rpr=add(row,'w:trPr');add(rpr,'w:cantSplit')
    if ri==0:add(rpr,'w:tblHeader')
    for width,value in zip([4560,2400,2400],values):
        cell=add(row,'w:tc');cp=add(cell,'w:tcPr');add(cp,'w:tcW',w=width,type='dxa')
        if ri==0:
            borders=add(cp,'w:tcBorders');add(borders,'w:bottom',val='single',sz=4,color='000000')
        para(cell,value,'TableColumnHeading' if ri==0 else 'TableBody')
p=para(body,style='TableNote');run(p,'Note. ',italic=True);run(p,'[Define abbreviations and describe how the reported measures were calculated.]')
p=para(body,style='Caption')
def figcaption():run(p,'Figure ');field(p,'SEQ Figure \\* ARABIC','1')
bookmark(p,'Figure_Example',figcaption)
para(body,'Pattern of the Main Evaluation Measure','FigureTitle');para(body,'[Insert an original figure here]','FigureImage')
p=para(body,style='FigureNote');run(p,'Note. ',italic=True);run(p,'[Explain the display and add source information when required.]')
para(body,'Illustration','Heading1');para(body,'[Apply the method to an empirical or worked example. Describe the data, analysis choices, and interpretation.]')
para(body,'Discussion','Heading1')
p=para(body);run(p,'[Explain the contribution, limitations, and implications.] Place detailed derivations in ');ref(p,'Appendix_A_Example','Appendix A');run(p,' and supplementary results in ');ref(p,'Appendix_B_Example','Appendix B');run(p,'.')
para(body,'References','ReferencesHeading');para(body,'[Enter each verified reference in its own paragraph using Reference Entry. This style supplies the hanging indent; check the bibliographic content against the source.]','ReferenceEntry')
for name,letter,title,text in [('Appendix_A_Example','A','Derivations and Technical Details','[Present derivations, assumptions, or proofs that support the main text.]'),('Appendix_B_Example','B','Additional Evaluation Results','[Present supplementary analyses and explain how they relate to the main findings.]')]:
    p=para(body,style='AppendixLabel')
    def ap():run(p,'Appendix ');field(p,'SEQ Appendix \\* ALPHABETIC',letter)
    bookmark(p,name,ap);para(body,title,'AppendixTitle');para(body,text)
sect=add(body,'w:sectPr');hr=add(sect,'w:headerReference',type='default');hr.set('{'+R+'}id','rIdHeader')
add(sect,'w:pgSz',w=12240,h=15840);add(sect,'w:pgMar',top=1440,bottom=1440,left=1440,right=1440,header=720,footer=720,gutter=0)
header=E.Element('{'+W+'}hdr',nsmap={'w':W});p=para(header,style='Header');tabs=add(p.find('w:pPr',NS),'w:tabs');add(tabs,'w:tab',val='right',pos=9360)
run(p,'SHORT PAPER TITLE');r=add(p,'w:r');add(r,'w:tab');field(p,'PAGE','1')
settings=E.Element('{'+W+'}settings',nsmap={'w':W});add(settings,'w:updateFields',val='false');add(settings,'w:defaultTabStop',val=720)
compat=add(settings,'w:compat');add(compat,'w:compatSetting',name='compatibilityMode',uri='http://schemas.microsoft.com/office/word',val=15)

def xml(el):return E.tostring(el,xml_declaration=True,encoding='UTF-8',standalone=True)
ct='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.template.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/><Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>'''
rels='''<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>'''
docrels='''<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rIdSettings" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/><Relationship Id="rIdHeader" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/></Relationships>'''
core='''<?xml version="1.0" encoding="UTF-8"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>APA 7 Methodological Paper Template</dc:title><dc:creator>GyeongCheol Cho</dc:creator><dc:description>Original macro-free template. Contact g.cho@psychematrica.org. CC BY-NC-SA 4.0. OpenAI ChatGPT assisted with implementation; GyeongCheol Cho directed the project and is responsible for its contents.</dc:description><cp:version>1.0.0</cp:version><dcterms:created xsi:type="dcterms:W3CDTF">2026-11-29T00:00:00Z</dcterms:created></cp:coreProperties>'''
BASE.mkdir(parents=True,exist_ok=True)
parts={'[Content_Types].xml':ct,'_rels/.rels':rels,'word/_rels/document.xml.rels':docrels,'word/document.xml':xml(doc),'word/styles.xml':xml(styles),'word/header1.xml':xml(header),'word/settings.xml':xml(settings),'docProps/core.xml':core}
with ZipFile(BASE/'APA7_Methodological_Paper.dotx','w',ZIP_DEFLATED) as z:
    for path,data in parts.items():z.writestr(path,data)
print(BASE/'APA7_Methodological_Paper.dotx')
