import sys; sys.path.insert(0,'conv'); from look import *
gs=lambda **k:{a:{"pattern":"linen" if a=="thobe" else "solid","color":c} for a,c in k.items()}
B=dict(eyes='darkbrown',eyebrows='eyebrow001',underwear=True,shoes='sandals',rig='game',outfit='none',teeth='none',tongue=False,top='thobe',garmentStyles=gs(thobe='#ffffff'),weight=.42,muscle=.5)
M=B|dict(gender=1,facialHair='full_beard'); F=B|dict(gender=0,hair='none',facialHair='none',makeup=0,breastSize=.3)
P={
'm1':M|dict(ageYears=27,caucasian=.7,asian=.1,african=.2,hair='short02',facialHair='short_beard',beardColor='#2a1c12',skinTint='#e6c2a2',seed=11,height=.55),
'm2':M|dict(ageYears=40,caucasian=.65,asian=.1,african=.25,hair='short02',beardColor='#33231a',skinTint='#dcb592',seed=23,modifiers={'nose/nose-hump':.4,'head/head-oval':.4}),
'm3':M|dict(ageYears=50,caucasian=.45,asian=.05,african=.5,hair='short01',beardColor='#4b4038',skinTint='#d0a27c',seed=37,height=.45,weight=.55),
'm4':M|dict(ageYears=68,caucasian=.75,asian=.05,african=.2,hair='short02',hairTint='#d8d3c8',beardColor='#cfc9bf',skinTint='#e2bfa0',seed=41,height=.42),
'm5':M|dict(ageYears=34,african=1,caucasian=0,asian=0,hair='buzz',facialHair='short_beard',beardColor='#17110d',seed=53),
'm6':M|dict(ageYears=36,caucasian=.45,asian=.55,african=0,hair='short02',facialHair='goatee',beardColor='#241912',skinTint='#ecc9a6',seed=61),
'f1':F|dict(ageYears=26,caucasian=.7,asian=.1,african=.2,skinTint='#ecc9ab',seed=71),
'f2':F|dict(ageYears=42,caucasian=.6,asian=.1,african=.3,skinTint='#dcb592',seed=83),
'f3':F|dict(ageYears=66,caucasian=.7,asian=.1,african=.2,skinTint='#e2bfa0',seed=97),
'cb':B|dict(gender=1,ageYears=12,facialHair='none',hair='short02',caucasian=.7,asian=.15,african=.15,skinTint='#ecc9ab',seed=5,height=.35),
'cg':B|dict(gender=0,ageYears=12,facialHair='none',hair='none',caucasian=.7,asian=.15,african=.15,skinTint='#ecc9ab',seed=8,height=.35,breastSize=0),
}
if __name__=='__main__':
    for k in (sys.argv[1:] or P): make(k,P[k],info=k in('m1','cg'))
    look(['m4','m6','f1','f3','cb','cg'],'look.png',([0,1.55,2.6],[0,1.25,0]))
