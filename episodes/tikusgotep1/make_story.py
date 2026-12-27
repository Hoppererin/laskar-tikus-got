import json
from pathlib import Path
d = Path(__file__).parent
lines = [l.strip() for l in (d/'script.txt').read_text().splitlines() if l.strip()]
cues, n = [], 0
for l in lines:
    cues.append(n); n += len(l.split())
SIZE = {'bagas':0.92,'dodi':0.94,'sasa':0.88,'ucup':0.86,'nenek':0.90,'nia':0.68,'vikri':0.95,'pakmamat':1.00}
def A(ch,x,z,yaw=0,face='neutralTalk',clip='rest',talk=False,prop=None,elev=None,to=None):
    a={'character':ch,'pos':[x,z],'yaw':yaw,'size':SIZE[ch],
       'faces':[{'f':0,'v':face}],'clips':[{'at':0,'clip':clip}]}
    if talk: a['talk']=True
    if prop: a['prop']=prop
    if elev is not None: a['elevation']=elev; a['contactShadow']=0
    if to: a['to']=to
    return a
INTERIOR={'lights':{'hemi':{'sky':'#e6ddd2','ground':'#8a7a6a','intensity':1.9},
 'key':{'color':'#fff0dc','intensity':1.8,'from':[0.5,0.8,0.7],'shadow':True}}}
SCENES={
 'teras':{'set':'kitchen','look':'INTERIOR_NEUTRAL','lookOverrides':INTERIOR,
   'setParams':{'chairs':[],'table':{'x':-3,'z':-4.5,'yaw':0,'length':5,'width':2,'height':1.6}},
   'shadow':{'focus':[-3,3,-3],'extent':26}},
 'kampung':{'set':'waterStreet','look':'DAY_SUN','setParams':{'bowls':None,
   'houses':{'lit':0.15,'roofColor':'#b5502e','wall':'#e8d9b8'}},'shadow':{'focus':[0,0,-4],'extent':45}},
 'atap':{'set':'waterStreet','look':'DAY_SUN','setParams':{'bowls':None,
   'houses':{'lit':0.1,'roofColor':'#a84828','wall':'#e2cf9f'}},'shadow':{'focus':[0,2,-4],'extent':45}},
 'malam':{'set':'nightField','look':'NIGHT_EMBER','setParams':{'houses':{'lit':0.75,'roof':'#5a2e22','wall':'#8a6a4a'}},
   'shadow':{'focus':[0,0,-4],'extent':40}},
}
def cam(tx,ty,tz,dist,h=4.4,side=1):
    dist*=1.38
    return {'fov':47,'keys':[
      {'u':0,'pos':[tx+side*dist*0.16,h,tz+dist],'target':[tx,ty,tz]},
      {'u':1,'pos':[tx+side*dist*0.10,h-0.2,tz+dist*0.85],'target':[tx,ty,tz],'ease':'linear'}]}
def props(items): return [{'type':'props','items':items}]
KALENG=props([{'shape':'cyl','pos':[-3,2.15,-4.5],'size':[0.85,1.1],'color':'#c0392b'},
              {'shape':'cyl','pos':[-3,2.75,-4.5],'size':[0.9,0.12],'color':'#e8b13a'}])
KOTAK=props([{'shape':'box','pos':[0,0.45,-1.2],'size':[1.7,0.9,1.1],'color':'#9aa3a8','rotY':18},
             {'shape':'box','pos':[0,0.95,-1.2],'size':[1.5,0.12,0.95],'color':'#c8cfd4','rotY':18}])
PETA=props([{'shape':'box','pos':[0,1.5,-1.6],'size':[2.4,1.5,0.08],'color':'#e8d9a8','rotX':-12},
            {'shape':'box','pos':[1.7,1.35,-1.5],'size':[1.0,1.25,0.08],'color':'#f4ecd8','rotY':-14}])
ATAP=props([{'shape':'box','pos':[0,2.6,-4.6],'size':[11,0.35,5],'color':'#a84828','rotX':10},
            {'shape':'box','pos':[2.6,3.6,-5.2],'size':[0.55,0.35,0.9],'color':'#d9a441'}])
WARUNG=props([{'shape':'box','pos':[0,3.4,-6],'size':[9,6.8,0.5],'color':'#7a5230'},
              {'shape':'box','pos':[0,2.5,-5.6],'size':[3.2,5,0.3],'color':'#4a3220'},
              {'shape':'box','pos':[0,6.4,-5.6],'size':[6.5,1.1,0.3],'color':'#c0392b'},
              {'shape':'box','pos':[2.9,4.6,-5.4],'size':[0.5,0.7,0.5],'color':'#ffd97a','glow':1.6}])
LENTERA=props([{'shape':'box','pos':[2.8,1.1,-2.2],'size':[0.55,0.8,0.55],'color':'#ffd97a','glow':1.8}])
# (scene, actors, camera, vfx, sfx)
S=[
 ('teras',[A('bagas',-4.6,-2.6,25,'worried','shrugOut',True),A('nenek',-1.8,-3.4,-25,'angryTalk','pointUp')],cam(-3.2,3.9,-3,11.5),KALENG,[{'type':'pop_soft','at':2,'gain':-5}]),
 ('teras',[A('nenek',-3,-3,10,'angryTalk','reachForward',True),A('bagas',-5.2,-2.2,35,'blank','rest')],cam(-3.4,4.1,-3,9.5,side=-1),KALENG,[]),
 ('teras',[A('bagas',-3.4,-2.6,15,'plead' if False else 'worried','shrugOut',True),A('nenek',-1.6,-3.6,-30,'deadpan','rest')],cam(-3,4,-3,9),KALENG,[]),
 ('teras',[A('nenek',-3.2,-3,-10,'smug','pointUp',True),A('bagas',-5,-2.4,40,'stunned','recoil')],cam(-3.4,4.1,-3,9,side=-1),KALENG,[{'type':'bell_pop','at':4,'gain':-7}]),
 ('teras',[A('bagas',-4.8,-2.4,30,'hollowShock','armsUp',True),A('nenek',-1.7,-3.5,-25,'dotSmile','nod')],cam(-3.2,3.8,-3.4,10.5),KALENG,[{'type':'click','at':10,'gain':-3}]),
 ('kampung',[A('dodi',-1.8,-2,20,'bigHappy','wave',True,prop='pencil'),A('bagas',1.8,-2.4,-20,'blank','rest')],cam(0,3.8,-2.2,12),None,[{'type':'whoosh_quick','at':0,'gain':-6}]),
 ('kampung',[A('dodi',-0.6,-2,10,'smug','pointUp',True,prop='ticket'),A('bagas',2,-2.6,-25,'neutralTalk','look')],cam(0.4,3.9,-2.2,10.5,side=-1),None,[]),
 ('kampung',[A('ucup',-1.6,-2,20,'bigHappy','armsUp',True),A('dodi',1.4,-2.6,-15,'laugh','shrugOut'),A('bagas',3.4,-3,-30,'happyArcs','rest')],cam(0.6,3.7,-2.5,13),None,[{'type':'pop_b','at':3,'gain':-6}]),
 ('kampung',[A('sasa',-2.6,-1.6,35,'angryTalk','runLeaning',True,to=[1.6,-2.2]),A('bagas',2.8,-3,-25,'stunned','recoil'),A('dodi',4.4,-3.6,-35,'smug','rest')],cam(0.4,3.8,-2.6,13.5,side=-1),props([{'shape':'cyl','pos':[-1.2,1.6,-1.4],'size':[0.14,4.6],'color':'#8a6a3a','rotZ':55}]),[{'type':'whoosh_air','at':2,'gain':-7}]),
 ('kampung',[A('bagas',-2.4,-2,20,'worried','pointUp',True),A('dodi',0.4,-2.6,-5,'bigHappy','pointUp'),A('sasa',2.8,-2.8,-25,'smug','rest'),A('ucup',4.6,-3.4,-35,'happyArcs','rest')],cam(0.8,4.2,-2.8,15),ATAP,[]),
 ('kampung',[A('dodi',-1,-2,15,'bigHappy','presentPlate',True,prop='ticket'),A('bagas',1.9,-2.6,-20,'neutralTalk','nod')],cam(0.3,3.9,-2.3,11,side=-1),ATAP,[]),
 ('atap',[A('bagas',-2.2,-3.4,20,'worried','reachForward',True,elev=2.8),A('sasa',1.8,-3.8,-20,'smug','pointUp',elev=3.1)],cam(0,5.4,-3.6,12.5),ATAP,[]),
 ('atap',[A('bagas',-1.4,-3.2,25,'scream','armsUp',True,elev=2.5),A('sasa',2.2,-3.8,-25,'stunned','reachForward',elev=3.1)],cam(0.2,5.2,-3.5,11,side=-1),ATAP,[{'type':'riser','at':0,'gain':-9,'lead':0.4}]),
 ('kampung',[A('bagas',-2.6,-2.4,25,'hollowShock','recoil',True),A('sasa',2.4,-2.8,-25,'stunned','armsUp'),A('dodi',4.4,-3.6,-35,'blank','rest')],cam(0.6,3.6,-2.6,13),KOTAK,[{'type':'hit','at':8,'gain':-2}] if False else [{'type':'pop_c','at':8,'gain':-3}]),
 ('kampung',[A('bagas',-2.8,-2.6,30,'stunned','reachForward',True),A('dodi',2.6,-3,-30,'worried','look',prop='ticket')],cam(0,3.4,-2.4,11.5,side=-1),KOTAK+PETA,[{'type':'camera_shutter','at':12,'gain':-7}]),
 ('kampung',[A('dodi',-2.6,-2.6,25,'stunned','offer',True,prop='photo'),A('bagas',2.6,-3,-25,'hollowShock','rest')],cam(0,3.6,-2.4,11),PETA,[]),
 ('kampung',[A('bagas',-2.4,-2.6,20,'nervous','pointUp',True),A('sasa',1.2,-3,-15,'worried','look'),A('ucup',3.8,-3.6,-30,'blank','rest')],cam(0.4,3.8,-2.8,13,side=-1),PETA,[{'type':'riser_burst','at':0,'gain':-8,'lead':0.2}]),
 ('malam',[A('bagas',-3,-2.4,25,'neutralTalk','shrugOut',True),A('dodi',-0.4,-3,-5,'smug','rest',prop='ticket'),A('sasa',2,-3.2,-20,'happyArcs','rest'),A('ucup',4.2,-3.8,-35,'bigHappy','rest')],cam(0.5,3.7,-3,14.5),PETA+LENTERA,[{'type':'whoosh_quick','at':0,'gain':-6}]),
 ('malam',[A('dodi',-1.4,-2.4,15,'angryTalk','pointUp',True,prop='ticket'),A('bagas',1.8,-3,-20,'worried','look')],cam(0.2,3.9,-2.6,11,side=-1),PETA+LENTERA,[]),
 ('malam',[A('sasa',-1.4,-2.4,15,'angryTalk','handUpQuick',True),A('bagas',1.8,-3,-20,'bigHappy','nod'),A('dodi',4,-3.6,-35,'smug','rest')],cam(0.6,3.8,-2.8,12.5),LENTERA,[]),
 ('malam',[A('ucup',-1.2,-2.4,15,'bigHappy','shrugOut',True),A('bagas',1.6,-3,-20,'laugh','rest'),A('sasa',3.8,-3.6,-30,'laugh','rest')],cam(0.7,3.7,-2.8,12.5,side=-1),LENTERA,[{'type':'bell_pop','at':8,'gain':-7}]),
 ('malam',[A('bagas',-2.8,-2.6,25,'smug','shrugOut',True),A('dodi',0.2,-3.2,-5,'laugh','rest'),A('sasa',2.6,-3.4,-25,'happyArcs','rest'),A('ucup',4.8,-4,-40,'laugh','rest')],cam(0.8,3.7,-3.2,14),PETA+LENTERA,[]),
 ('malam',[A('bagas',-2.2,-2.6,25,'stunned','reachForward',True),A('dodi',2.2,-3.2,-25,'worried','look',prop='ticket')],cam(0,3.5,-2.7,11.5),PETA+LENTERA,[{'type':'click','at':6,'gain':-6}]),
 ('malam',[A('bagas',-1.2,-2.4,10,'nervous','pointUp',True),A('sasa',2,-3.2,-20,'worried','look')],cam(0.3,3.9,-2.7,11,side=-1),PETA+LENTERA,[{'type':'riser','at':0,'gain':-10,'lead':0.5}]),
 ('malam',[A('bagas',-3,-2.6,30,'worried','look',True),A('dodi',-0.4,-3.2,0,'blank','look'),A('sasa',2,-3.4,-20,'worried','look'),A('ucup',4.2,-4,-35,'blank','look')],cam(0.5,3.8,-3.2,14),LENTERA,[]),
 ('malam',[A('bagas',-3.4,-2.2,35,'nervous','look',True),A('dodi',3.6,-2.6,-35,'worried','look',prop='ticket')],cam(0,4,-3.4,15,side=-1),WARUNG,[{'type':'whoosh_quick','at':0,'gain':-6}]),
 ('malam',[A('bagas',0,-2.2,0,'nervous','shrugOut',True)],cam(0,4.2,-2.6,10),WARUNG,[{'type':'riser_fear','at':0,'gain':-11}]),
 ('malam',[A('bagas',-3.6,-2,40,'stunned','pointUp',True),A('sasa',3.6,-2.4,-40,'angryTalk','pointUp')],cam(0,4.1,-3.2,15.5),WARUNG,[{'type':'bell_pop','at':0,'gain':-6}]),
]
assert len(S)==len(lines),(len(S),len(lines))
shots=[]
for i,(scene,actors,camera,vfx,sfx) in enumerate(S):
    sh={'id':f'{i:02d}_{scene}','cue':cues[i],**SCENES[scene],'actors':actors,'camera':camera}
    if vfx: sh['vfx']=vfx
    if sfx: sh['sfx']=sfx
    shots.append(sh)
story={'audio':'audio/tikusgotep1.wav','width':540,'height':960,'endHoldFrames':30,
 'names':['Bagas','Dodi','Sasa','Ucup','Nenek','Rukmini','Nia','Vikri','Mamat','Desember','HP'],
 'sfx':[],'shots':shots}
(d/'story.json').write_text(json.dumps(story,indent=1))
(d/'direction.json').write_text(json.dumps({'title':'Tikus Got EP1','names':story['names'],
 'lockedCast':'CHARACTER-BIBLE.md + cast.json (jangan berubah antar-episode)'},indent=1))
plan=[]
for i,(scene,actors,_,_,_) in enumerate(S):
    a=actors[0]; plan.append(f"{scene} {a['character']} {a['faces'][0]['v']} {a['clips'][0]['clip']} 11")
(d/'plan.txt').write_text('\n'.join(plan)+'\n')
print(len(shots),'shots,',n,'words, cues',cues)
