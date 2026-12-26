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
kardeslik|أُخُوَّة|uhuvve|ukhuwwa|уху́вва
cesaret|شَجَاعَة|şecâ‘a|shajāʿa|шаджа́а`.split('\n').map(l=>{const q=l.split('|');return [q[0],q.slice(1)]}));
// okunuş, oyunun dilinde
export const oku=(id,lang)=>AR[id]?.[{tr:1,en:2,ru:3}[lang]]||'';
