import sys; sys.path.insert(0,'conv'); from look import *
gs=lambda **k:{a:{"pattern":"linen" if a=="thobe" else "solid","color":c} for a,c in k.items()}
B=dict(gender=1,caucasian=.6,asian=.1,african=.3,eyes='darkbrown',eyebrows='eyebrow001',underwear=True,shoes='sandals',rig='game',hair='short02',outfit='none',teeth='none',tongue=False)
make('a1',B|dict(ageYears=35,top='thobe',facialHair='full_beard',beardColor='#3a281c',hat='keffiyeh',accessories=['waist_sash'],garmentStyles=gs(thobe='#d8c9a8',waist_sash='#7a3b22')))
make('a2',B|dict(ageYears=62,top='thobe',facialHair='long_beard',beardColor='#b9b2a6',hairTint='#cfc9bd',accessories=['shoulder_drape','belt'],garmentStyles=gs(thobe='#b79a72',shoulder_drape='#5a4632')))
make('a3',B|dict(ageYears=28,top='long_tunic',bottom='trousers',facialHair='short_beard',beardColor='#2c1e14',accessories=['shoulder_drape','waist_sash'],garmentStyles=gs(long_tunic='#8a6a48',trousers='#6b5a44',shoulder_drape='#a34f2c',waist_sash='#4a3a2a')))
make('a4',B|dict(gender=0,ageYears=30,top='thobe',facialHair='none',hair='none',accessories=['shoulder_drape'],garmentStyles=gs(thobe='#7d8a8c',shoulder_drape='#d9cbb0')))
make('a5',B|dict(ageYears=12,top='long_tunic',bottom='trousers',height=.3,facialHair='none',accessories=['belt'],garmentStyles=gs(long_tunic='#c9b48a',trousers='#7a6648')))
make('a6',B|dict(ageYears=45,top='tunic',bottom='wrapper_long',facialHair='full_beard',beardColor='#4a3626',accessories=['waist_sash'],garmentStyles=gs(tunic='#c2ab82',wrapper_long='#8c7350',waist_sash='#5a3a26')))
look(['a1','a2','a3','a4','a5','a6'],'look.png',([0,1.3,3.6],[0,1.02,0]))
