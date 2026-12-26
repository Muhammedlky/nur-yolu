// Kelimelerin harekeli Arapçası ve okunuşu: [Arapça, tr okunuş, en okunuş, ru okunuş]. Sesi: audio/arapca.mp3
export const AR=Object.fromEntries(`allah|اللَّه|Allâh|Allāh|Аллах
peygamber|نَبِيّ|nebî|nabī|наби́
melek|مَلَك|melek|malak|ма́ляк
halife|خَلِيفَة|halîfe|khalīfa|хали́фа
ilim|عِلْم|ilm|ʿilm|ильм
secde|سَجْدَة|secde|sajda|са́джда
kibir|كِبْر|kibr|kibr|кибр
seytan|شَيْطَان|şeytân|shayṭān|шайта́н
cennet|جَنَّة|cenne|janna|джа́нна
tovbe|تَوْبَة|tevbe|tawba|та́уба
dua|دُعَاء|duâ|duʿāʾ|дуа́
sabir|صَبْر|sabr|ṣabr|сабр
kulluk|عِبَادَة|ibâde|ʿibāda|иба́да
put|صَنَم|sanem|ṣanam|са́нам
kavim|قَوْم|kavm|qawm|каум
mucize|مُعْجِزَة|mu‘cize|muʿjiza|му́джиза
kuran|الْقُرْآن|el-Kur’ân|al-Qurʾān|аль-Кура́н
rivayet|رِوَايَة|rivâye|riwāya|рива́я
hadis|حَدِيث|hadîs|ḥadīth|хади́с
mirac|مِعْرَاج|mi‘râc|miʿrāj|мира́дж
bismillah|بِسْمِ اللَّه|bismillâh|bismillāh|бисмилля́х
subhanallah|سُبْحَانَ اللَّه|sübhânallâh|subḥāna llāh|субха́на-Лла́х
sukur|شُكْر|şükr|shukr|шукр
nimet|نِعْمَة|ni‘me|niʿma|ни́ма
rahmet|رَحْمَة|rahme|raḥma|ра́хма
emanet|أَمَانَة|emâne|amāna|ама́на
kabe|الْكَعْبَة|el-Ka‘be|al-Kaʿba|аль-Ка́ба
zemzem|زَمْزَم|zemzem|zamzam|за́мзам
namaz|صَلَاة|salâh|ṣalāh|саля́
hac|حَجّ|hacc|ḥajj|хаджж
esenlik|سَلَام|selâm|salām|саля́м
misafir|ضَيْف|dayf|ḍayf|дайф
mujde|بُشْرَى|büşrâ|bushrā|бу́шра
kurban|قُرْبَان|kurbân|qurbān|курба́н
imtihan|امْتِحَان|imtihân|imtiḥān|имтиха́н
vaat|وَعْد|va‘d|waʿd|ваад
umit|رَجَاء|recâ|rajāʾ|раджа́
ruya|رُؤْيَا|ru’yâ|ruʾyā|ру́йа
af|عَفْو|afv|ʿafw|афв
adalet|عَدْل|adl|ʿadl|адль
iftira|بُهْتَان|bühtân|buhtān|бухта́н
vahiy|وَحْي|vahy|waḥy|вахй
hicret|هِجْرَة|hicre|hijra|хи́джра
sahabe|صَحَابَة|sahâbe|ṣaḥāba|саха́ба
tevekkul|تَوَكُّل|tevekkül|tawakkul|тава́ккуль
istisare|شُورَى|şûrâ|shūrā|шу́ра
kible|قِبْلَة|kıble|qibla|ки́бля
ezan|أَذَان|ezân|adhān|аза́н
sadaka|صَدَقَة|sadaka|ṣadaqa|са́дака
ikra|اِقْرَأ|ikra'|iqraʾ|и́кра
yetim|يَتِيم|yetîm|yatīm|яти́м
bereket|بَرَكَة|bereke|baraka|ба́рака
kardeslik|أُخُوَّة|uhuvve|ukhuwwa|уху́вва
cesaret|شَجَاعَة|şecâ‘a|shajāʿa|шаджа́а`.split('\n').map(l=>{const q=l.split('|');return [q[0],q.slice(1)]}));
// okunuş, oyunun dilinde
export const oku=(id,lang)=>AR[id]?.[{tr:1,en:2,ru:3}[lang]]||'';
// [başlangıç, süre, ikinci okuyuşun yeri] (conv/arapca.py yazar)
export const ARS={"allah":[0.0,1.827,0.916],"peygamber":[2.077,1.898,0.969],"melek":[4.226,1.717,0.974],"halife":[6.193,2.15,1.133],"ilim":[8.592,1.64,0.849],"secde":[10.483,1.876,1.013],"kibir":[12.608,1.557,0.798],"seytan":[14.415,1.973,1.073],"cennet":[16.638,1.824,1.009],"tovbe":[18.713,1.851,0.942],"dua":[20.813,1.921,1.071],"sabir":[22.985,1.821,0.989],"kulluk":[25.055,2.047,1.006],"put":[27.352,1.682,0.861],"kavim":[29.283,1.737,1.02],"mucize":[31.27,2.181,1.126],"kuran":[33.701,2.143,1.199],"rivayet":[36.094,2.217,1.165],"hadis":[38.562,1.89,1.053],"mirac":[40.702,2.049,1.039],"bismillah":[43.001,2.494,1.426],"subhanallah":[45.745,2.815,1.655],"sukur":[48.81,1.772,0.934],"nimet":[50.832,1.995,1.127],"rahmet":[53.077,1.847,1.007],"emanet":[55.175,1.938,0.889],"kabe":[57.363,1.954,1.077],"zemzem":[59.568,2.023,1.064],"namaz":[61.84,1.793,0.951],"hac":[63.883,1.846,0.968],"esenlik":[65.979,1.75,0.977],"misafir":[67.979,1.782,0.878],"mujde":[70.011,1.875,1.03],"kurban":[72.135,1.935,0.994],"imtihan":[74.32,2.171,1.108],"vaat":[76.741,1.658,0.876],"umit":[78.649,1.935,0.976],"ruya":[80.834,1.894,1.038],"af":[82.979,1.799,0.924],"adalet":[85.028,1.615,0.871],"iftira":[86.892,1.912,1.016],"vahiy":[89.054,1.661,0.895],"hicret":[90.966,1.746,0.933],"sahabe":[92.962,2.072,1.11],"tevekkul":[95.284,1.925,1.058],"istisare":[97.459,1.804,0.955],"kible":[99.513,1.499,0.77],"ezan":[101.262,1.848,1.003],"sadaka":[103.36,2.027,1.086],"kardeslik":[105.637,1.87,1.029],"cesaret":[107.758,2.155,1.124],"yetim":[110.162,1.783,0.928],"bereket":[112.196,1.843,0.943],"ikra":[114.289,1.578,0.809]};
