import json
from pathlib import Path
d = Path(__file__).parent
lines = [l.strip() for l in (d/'script.txt').read_text().splitlines() if l.strip()]
cues, n = [], 0
for l in lines:
    cues.append(n); n += len(l.split())
SIZE = {'bagas':0.92,'dodi':0.94,'sasa':0.88,'ucup':0.86,'nenek':0.90,'nia':0.68,'vikri':0.95,'vikri':1.00}
def A(ch,x,z,yaw=0,face='neutralTalk',clip='rest',talk=False,prop=None,elev=None,to=None):
    x*=0.78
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
   'houses':{'lit':0.15,'roofColor':'#7a6a5a','wall':'#d8e2e8'}},'shadow':{'focus':[0,0,-4],'extent':45}},
 'atap':{'set':'waterStreet','look':'DAY_SUN','setParams':{'bowls':None,
   'houses':{'lit':0.1,'roofColor':'#a84828','wall':'#e2cf9f'}},'shadow':{'focus':[0,2,-4],'extent':45}},
 'lemari':{'set':'kitchen','look':'INTERIOR_NEUTRAL','lookOverrides':INTERIOR,
   'setParams':{'chairs':[],'table':None,'wall':'#d8c4a8','tile':'#a87a5a','tileDark':'#8a6248'},
   'shadow':{'focus':[0,3,-4],'extent':30}},
 'malam':{'set':'nightField','look':'NIGHT_EMBER','setParams':{'houses':{'lit':0.75,'roof':'#5a2e22','wall':'#8a6a4a'}},
   'shadow':{'focus':[0,0,-4],'extent':40}},
}
def cam(tx,ty,tz,dist,h=5.8,side=1):
    dist*=1.66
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

LEMARI_NENEK=props([
  {'shape':'box','pos':[0,3.6,-6.4],'size':[6.4,7.2,0.8],'color':'#6a4a2a'},
  {'shape':'box','pos':[-1.6,3.6,-5.95],'size':[2.7,6.4,0.15],'color':'#7d5a34'},
  {'shape':'box','pos':[1.6,3.6,-5.95],'size':[2.7,6.4,0.15],'color':'#7d5a34'},
  {'shape':'cyl','pos':[0,2.2,-5.2],'size':[0.95,1.25],'color':'#b03a2e'},
  {'shape':'cyl','pos':[0,2.9,-5.2],'size':[1.0,0.14],'color':'#e8b13a'},
  {'shape':'box','pos':[-4.6,1.4,-5.2],'size':[2.2,2.8,1.0],'color':'#8a6238'}])
WARUNG_SIANG=props([
  {'shape':'box','pos':[-4.8,0.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':-12},
  {'shape':'box','pos':[-3.2,0.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':-5},
  {'shape':'box','pos':[-1.6,0.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':2},
  {'shape':'box','pos':[0,0.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':9},
  {'shape':'box','pos':[1.6,0.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':-8},
  {'shape':'box','pos':[3.2,0.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':-1},
  {'shape':'box','pos':[4.8,0.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':6},
  {'shape':'box','pos':[-4.3999999999999995,1.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':1},
  {'shape':'box','pos':[-2.8000000000000003,1.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':8},
  {'shape':'box','pos':[-1.2000000000000002,1.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':-9},
  {'shape':'box','pos':[0.4,1.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':-2},
  {'shape':'box','pos':[2.0,1.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':5},
  {'shape':'box','pos':[3.6,1.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':-12},
  {'shape':'box','pos':[5.2,1.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':-5},
  {'shape':'box','pos':[-3.2,2.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':-3},
  {'shape':'box','pos':[-1.6,2.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':4},
  {'shape':'box','pos':[0,2.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':11},
  {'shape':'box','pos':[1.6,2.55,-6.0],'size':[1.55,1.05,1.1],'color':'#b39868','rotY':-6},
  {'shape':'box','pos':[3.2,2.55,-6.0],'size':[1.55,1.05,1.1],'color':'#c2a878','rotY':1},
  {'shape':'box','pos':[0,0.16,-4.3],'size':[13,0.32,2.2],'color':'#4a86a0'},
  {'shape':'cyl','pos':[-4.4,0.75,-4.2],'size':[0.7,1.1],'color':'#c0392b'},
  {'shape':'cyl','pos':[4.6,0.75,-4.4],'size':[0.7,1.1],'color':'#2e6da4'}])
KARDUS=props([{'shape':'box','pos':[2.6,0.8,-3.4],'size':[1.8,1.6,1.4],'color':'#b08954','rotY':12},
              {'shape':'box','pos':[2.7,2.2,-3.5],'size':[1.5,1.3,1.2],'color':'#c09a62','rotY':-18},
              {'shape':'box','pos':[0.9,0.5,-2.2],'size':[1.4,1.0,1.1],'color':'#a87f4e','rotY':35}])
PIRING=props([{'shape':'cyl','pos':[0,1.15,-2.6],'size':[1.5,0.14],'color':'#f4f2ee'},
              {'shape':'box','pos':[-0.35,1.4,-2.6],'size':[0.55,0.4,0.55],'color':'#d9a441','rotY':20},
              {'shape':'box','pos':[0.35,1.4,-2.6],'size':[0.55,0.4,0.55],'color':'#c98a3a','rotY':-15}])
KUNCI=props([{'shape':'cyl','pos':[1.15,2.6,-3.1],'size':[0.34,0.1],'color':'#e8b13a'},
             {'shape':'box','pos':[1.15,2.15,-3.1],'size':[0.13,0.85,0.08],'color':'#e8b13a'},
             {'shape':'box','pos':[1.32,1.85,-3.1],'size':[0.3,0.13,0.08],'color':'#e8b13a'}])
JEJAK=props([{'shape':'box','pos':[-0.7,0.06,-1.8],'size':[0.5,0.1,0.95],'color':'#3a2c1e','rotY':14},
             {'shape':'box','pos':[0.15,0.06,-1.1],'size':[0.5,0.1,0.95],'color':'#3a2c1e','rotY':-10},
             {'shape':'box','pos':[0.95,0.06,-0.5],'size':[0.5,0.1,0.95],'color':'#3a2c1e','rotY':16}])
TAS=props([{'shape':'box','pos':[0,0.55,-1.7],'size':[1.6,1.1,1.0],'color':'#1f9d55','rotY':-14},
           {'shape':'box','pos':[0,1.18,-1.7],'size':[1.3,0.16,0.8],'color':'#14663a','rotY':-14}])
# (scene, actors, camera, vfx, sfx)
S=[
 ('lemari',[A('bagas',-3,-2.2,30,'hollowShock','recoil',True),A('vikri',2.2,-3.4,-25,'smug','pointUp'),A('dodi',-5,-3,40,'blank','rest',prop='ticket')],cam(0,3.9,-3,14),LEMARI_NENEK,[{'type':'bell_pop','at':0,'gain':-6}]),
 ('lemari',[A('bagas',-2.6,-2.4,25,'neutralTalk','pointUp',True),A('dodi',0.2,-3,-5,'bigHappy','wave',prop='ticket'),A('sasa',2.6,-3.4,-25,'smug','rest'),A('ucup',4.6,-4,-38,'happyArcs','rest')],cam(0.6,3.8,-3,14.5,side=-1),LEMARI_NENEK,[{'type':'whoosh_quick','at':0,'gain':-6}]),
 ('lemari',[A('dodi',-1.6,-2.4,18,'stunned','offer',True,prop='photo'),A('bagas',1.9,-3,-22,'worried','look')],cam(0,3.7,-2.6,11.5),PETA+LEMARI_NENEK,[]),
 ('lemari',[A('bagas',-3.2,-2.2,32,'nervous','look',True),A('vikri',2.4,-3.6,-28,'dotSmile','rest')],cam(0,4,-3.2,14,side=-1),LEMARI_NENEK,[]),
 ('lemari',[A('dodi',-1.2,-2.4,14,'smug','pointUp',True,prop='ticket'),A('bagas',1.8,-3,-20,'neutralTalk','nod'),A('ucup',4,-3.6,-32,'bigHappy','rest')],cam(0.5,3.8,-2.8,12.5),LEMARI_NENEK,[]),
 ('lemari',[A('ucup',-1.8,-2.2,22,'bigHappy','presentPlate',True),A('vikri',2,-3.4,-22,'happyArcs','rest'),A('bagas',4.2,-3.8,-35,'worried','look')],cam(0.6,3.7,-2.9,13,side=-1),LEMARI_NENEK+PIRING,[{'type':'pop_b','at':4,'gain':-6}]),
 ('lemari',[A('sasa',-2.8,-1.8,38,'angryTalk','runLeaning',True,to=[2.2,-3]),A('bagas',3.4,-3.2,-30,'stunned','recoil')],cam(0.4,3.8,-2.7,13.5),LEMARI_NENEK+KARDUS,[{'type':'whoosh_air','at':2,'gain':-7}]),
 ('lemari',[A('sasa',-0.8,-2.4,12,'angryTalk','handUpQuick',True),A('bagas',2.2,-3.2,-25,'bigHappy','nod')],cam(0.4,3.9,-2.7,11.5,side=-1),LEMARI_NENEK+KARDUS,[]),
 ('lemari',[A('bagas',-1.6,-2.2,20,'worried','reachForward',True),A('vikri',2.4,-3.6,-28,'blank','look')],cam(0.2,3.8,-2.9,12),LEMARI_NENEK,[]),
 ('lemari',[A('bagas',0,-2.2,0,'deadpan','shrugOut',True)],cam(0,4,-2.4,9.5,side=-1),LEMARI_NENEK,[{'type':'bell_pop','at':6,'gain':-7}]),
 ('lemari',[A('ucup',-1.8,-2.2,22,'bigHappy','shrugOut',True),A('vikri',1.9,-3.4,-22,'laugh','rest'),A('bagas',4.2,-3.8,-35,'laugh','rest')],cam(0.6,3.7,-2.9,13),LEMARI_NENEK+PIRING,[]),
 ('lemari',[A('vikri',-0.6,-2.6,8,'laugh','presentPlate',True),A('ucup',2.4,-3.2,-26,'bigHappy','armsUp')],cam(0.5,3.9,-2.9,11.5,side=-1),LEMARI_NENEK+PIRING,[{'type':'pop_soft','at':3,'gain':-5}]),
 ('lemari',[A('bagas',-2.8,-2.4,28,'stunned','pointUp',True),A('vikri',0.6,-3.2,-8,'dotSmile','rest'),A('sasa',3.6,-3.6,-32,'worried','look')],cam(0.3,3.8,-3,13),LEMARI_NENEK+KUNCI,[{'type':'click','at':5,'gain':-4}]),
 ('kampung',[A('sasa',-0.6,-2,10,'scream','armsUp',True,elev=1.1),A('bagas',2.8,-3,-28,'hollowShock','recoil')],cam(0.6,4.3,-2.8,12,side=-1),WARUNG_SIANG+KARDUS,[{'type':'riser','at':0,'gain':-9,'lead':0.4}]),
 ('kampung',[A('sasa',1.4,-2.6,-16,'hollowShock','recoil',True),A('bagas',-2.8,-2.4,28,'scream','armsUp'),A('ucup',4.4,-3.6,-38,'stunned','rest')],cam(0.5,3.7,-3,13.5),WARUNG_SIANG+KARDUS,[{'type':'pop_c','at':2,'gain':-3}]),
 ('kampung',[A('bagas',-1.4,-2.2,18,'scream','armsUp',True),A('dodi',1.9,-3,-22,'worried','look',prop='ticket')],cam(0.2,3.8,-2.7,11.5,side=-1),WARUNG_SIANG,[{'type':'whoosh_quick','at':3,'gain':-6}]),
 ('kampung',[A('vikri',-0.8,-2.6,10,'angryTalk','pointUp',True),A('bagas',2.2,-3,-24,'blank','rest'),A('sasa',4.3,-3.6,-36,'blank','rest')],cam(0.7,3.9,-3,13),WARUNG_SIANG,[{'type':'riser_fear','at':0,'gain':-11}]),
 ('kampung',[A('dodi',-1.4,-2.4,16,'nervous','offer',True,prop='ticket'),A('vikri',2,-3.4,-22,'deadpan','look')],cam(0.2,3.8,-2.9,11.5,side=-1),WARUNG_SIANG,[]),
 ('kampung',[A('dodi',-1.2,-2.4,14,'smug','pointUp',True,prop='pencil'),A('bagas',1.9,-3,-22,'worried','nod'),A('ucup',4.1,-3.6,-34,'happyArcs','rest')],cam(0.6,3.8,-2.9,12.5),WARUNG_SIANG,[]),
 ('kampung',[A('vikri',-0.4,-2.6,6,'smug','shrugOut',True),A('bagas',2.4,-3.2,-26,'deadpan','rest')],cam(0.6,4,-3,11.5,side=-1),WARUNG_SIANG+KUNCI,[{'type':'bell_pop','at':5,'gain':-7}]),
 ('kampung',[A('bagas',-3,-2.4,28,'deadpan','shrugOut',True),A('dodi',-0.2,-3.2,0,'worried','look',prop='ticket'),A('sasa',2.4,-3.4,-24,'angryTalk','rest'),A('ucup',4.6,-4,-38,'bigHappy','presentPlate')],cam(0.6,3.7,-3.1,14.5),WARUNG_SIANG+PIRING,[]),
 ('kampung',[A('ucup',-1.2,-2.4,15,'bigHappy','armsUp',True),A('bagas',1.8,-3,-20,'laugh','rest'),A('sasa',4,-3.6,-32,'laugh','rest')],cam(0.7,3.7,-2.9,12.5,side=-1),PIRING,[{'type':'pop_b','at':4,'gain':-6}]),
 ('malam',[A('dodi',-1.6,-2.4,18,'worried','reachForward',True),A('bagas',1.9,-3,-22,'neutralTalk','look'),A('sasa',4.1,-3.6,-34,'blank','rest')],cam(0.6,3.7,-2.9,13),TAS+LENTERA,[{'type':'whoosh_quick','at':0,'gain':-6}]),
 ('malam',[A('dodi',-1.2,-2.4,14,'hollowShock','armsUp',True),A('bagas',1.9,-3,-22,'stunned','recoil'),A('ucup',4.2,-3.8,-36,'blank','rest')],cam(0.7,3.8,-3,13,side=-1),TAS+LENTERA,[{'type':'riser_fear','at':0,'gain':-10}]),
 ('malam',[A('bagas',-1.6,-2.4,18,'worried','shrugOut',True),A('dodi',1.7,-3.2,-20,'worried','look')],cam(0,3.7,-2.8,11.5),TAS+LENTERA,[]),
 ('malam',[A('sasa',-1.4,-2.4,16,'angryTalk','pointUp',True),A('bagas',1.8,-3,-20,'stunned','look'),A('dodi',4.1,-3.6,-34,'worried','rest')],cam(0.6,3.8,-2.9,12.5,side=-1),LENTERA+JEJAK,[]),
 ('malam',[A('bagas',-2.4,-2.6,24,'stunned','reachForward',True),A('sasa',2.2,-3.2,-24,'worried','look')],cam(0,3.4,-2.5,11.5),JEJAK+LENTERA,[{'type':'click','at':6,'gain':-6}]),
 ('malam',[A('bagas',-3.2,-2.2,34,'nervous','shrugOut',True),A('dodi',-0.2,-3.2,0,'worried','look'),A('sasa',2.4,-3.4,-24,'angryTalk','pointUp'),A('ucup',4.6,-4,-38,'blank','look')],cam(0.6,3.9,-3.1,15),JEJAK+LENTERA,[{'type':'bell_pop','at':0,'gain':-6}]),
]
assert len(S)==len(lines),(len(S),len(lines))
shots=[]
for i,(scene,actors,camera,vfx,sfx) in enumerate(S):
    sh={'id':f'{i:02d}_{scene}','cue':cues[i],**SCENES[scene],'actors':actors,'camera':camera}
    if vfx: sh['vfx']=vfx
    if sfx: sh['sfx']=sfx
    shots.append(sh)
story={'audio':'audio/tikusgotep5.wav','width':540,'height':960,'endHoldFrames':30,
 'names':['Bagas','Dodi','Sasa','Ucup','Nenek','Rukmini','Nia','Vikri','Mamat','Desember','HP'],
 'sfx':[],'shots':shots}
(d/'story.json').write_text(json.dumps(story,indent=1))
(d/'direction.json').write_text(json.dumps({'title':'Tikus Got EP5','names':story['names'],
 'lockedCast':'CHARACTER-BIBLE.md + cast.json (jangan berubah antar-episode)'},indent=1))
plan=[]
for i,(scene,actors,_,_,_) in enumerate(S):
    a=actors[0]; plan.append(f"{scene} {a['character']} {a['faces'][0]['v']} {a['clips'][0]['clip']} 11")
(d/'plan.txt').write_text('\n'.join(plan)+'\n')
print(len(shots),'shots,',n,'words, cues',cues)
