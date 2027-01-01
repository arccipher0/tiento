"""An original standalone study for showing Tiento without reproducing book pages."""
from pathlib import Path
from xml.etree import ElementTree as X
title='Lantern Steps'
# Pitches are at sounding octave. Quarter=2. Finger numbers indicate the left hand.
tones={
 'b':('B3',2,0,0),'c':('C#4',2,2,1),'d':('D4',2,3,2),'e':('E4',1,0,0),
 'f':('F#4',1,2,1),'g':('G4',1,3,2),'a':('A4',1,5,4),'h':('B4',1,7,4),
 'D':('D3',4,0,0),'A':('A2',5,0,0),'G':('G3',3,0,0),'E':('E2',6,0,0),'F':('F#3',4,4,3)
}
music=[
 ('d2 f1 g1 a2','D6'),('e3 d1 c2','A6'),('b2 d2 g2','G4 D2'),
 ('f4 e2','D4 A2'),('d1 e1 f2 h2','G6'),('g2 f1 e1 d2','E4 G2'),
 ('c2 e2 g2','A6'),('f3 e1 d2','D6'),('b1 d1 g2 f2','G4 D2'),
 ('a2 f2 d2','D4 A2'),('e2 g1 f1 e2','A6'),('d6','D6')
]
def tag(parent,key,t=None,**kw):
 el=X.SubElement(parent,key,kw)
 if t is not None:el.text=str(t)
 return el
root=X.Element('score-partwise',{'version':'4.0'})
tag(tag(root,'work'),'work-title',title)
tag(tag(root,'identification'),'creator','Tiento',type='composer')
part=tag(tag(root,'part-list'),'score-part',id='P1');tag(part,'part-name','Guitar')
tag(tag(part,'score-instrument',id='P1-I1'),'instrument-name','Classical Guitar')
part=tag(root,'part',id='P1')
for i,voices in enumerate(music):
 bar=tag(part,'measure',number=str(i+1))
 if i in (3,6,9):tag(bar,'print',**{'new-system':'yes'})
 if not i:
  attr=tag(bar,'attributes')
  tag(attr,'divisions',2);k=tag(attr,'key');tag(k,'fifths',2);tag(k,'mode','major')
  sig=tag(attr,'time');tag(sig,'beats',3);tag(sig,'beat-type',4)
  c=tag(attr,'clef');tag(c,'sign','G');tag(c,'line',2);tag(c,'clef-octave-change',-1)
  direction=tag(bar,'direction',placement='above')
  metro=tag(tag(direction,'direction-type'),'metronome')
  tag(metro,'beat-unit','quarter');tag(metro,'per-minute',90);tag(direction,'sound',tempo='90')
 for v,code in enumerate(voices):
  if v:tag(tag(bar,'backup'),'duration',6)
  t=0;row=code.split()
  for j,n in enumerate(row):
   ch,amt=n[0],int(n[1]);name,string,fret,left=tones[ch]
   child=tag(bar,'note');pitch=tag(child,'pitch')
   tag(pitch,'step',name[0]);
   if '#'in name:tag(pitch,'alter',1)
   tag(pitch,'octave',int(name[-1])+1)
   tag(child,'duration',amt);tag(child,'voice',v+1)
   tag(child,'type',{1:'eighth',2:'quarter',3:'quarter',4:'half',6:'half'}[amt])
   if amt in [3,6]:tag(child,'dot')
   tag(child,'stem','down'if v else 'up')
   if amt==1:
    if j+1<len(row)and row[j+1].endswith('1')and not t%2:tag(child,'beam','begin',number='1')
    elif j and row[j-1].endswith('1')and t%2:tag(child,'beam','end',number='1')
   tech=tag(tag(child,'notations'),'technical')
   if not v:tag(tech,'fingering',left)
   tag(tech,'fret',fret);tag(tech,'string',string)
   t+=amt
  assert t==6
 if i==len(music)-1:tag(tag(bar,'barline',location='right'),'bar-style','light-heavy')
X.indent(root)
target=Path(__file__).with_name('Lantern-Steps.musicxml')
X.ElementTree(root).write(target,encoding='utf-8',xml_declaration=True)
print(target,len(music),'bars',len(X.parse(target).findall('.//note')),'notes')
