// Altın ışığın kim olduğunu ve ne yaptığını gösteren etiketler.
// Peygamberler, aileleri ve melekler çizilmez; ışığın üstünde adı, altında yaptığı iş yazar, simgesi okuma bilmeyene anlatır.
// Simgeler: Phosphor Icons (MIT)
import {T,clamp} from './world.js';import {store} from './game.js';import {NE} from './text6.js';
const P={
su:'M174,47.75a254.19,254.19,0,0,0-41.45-38.3,8,8,0,0,0-9.18,0A254.19,254.19,0,0,0,82,47.75C54.51,79.32,40,112.6,40,144a88,88,0,0,0,176,0C216,112.6,201.49,79.32,174,47.75Zm9.85,105.59a57.6,57.6,0,0,1-46.56,46.55A8.75,8.75,0,0,1,136,200a8,8,0,0,1-1.32-15.89c16.57-2.79,30.63-16.85,33.44-33.45a8,8,0,0,1,15.78,2.68Z',
kos:'M216.06,192v12A36,36,0,0,1,144,204V192a8,8,0,0,1,8-8h56A8,8,0,0,1,216.06,192ZM104,160h-56a8,8,0,0,0-8,8v12A36,36,0,0,0,112,180V168A8,8,0,0,0,104,160ZM76,16C64.36,16,53.07,26.31,44.2,45c-13.93,29.38-18.56,73,.29,96a8,8,0,0,0,6.2,2.93h50.55a8,8,0,0,0,6.2-2.93c18.85-23,14.22-66.65.29-96C98.85,26.31,87.57,16,76,16Zm78.8,152h50.55a8,8,0,0,0,6.2-2.93c18.85-23,14.22-66.65.29-96C202.93,50.31,191.64,40,180,40s-22.89,10.31-31.77,29c-13.93,29.38-18.56,73,.29,96A8,8,0,0,0,154.76,168Z',
anlat:'M128,24A104,104,0,0,0,36.18,176.88L24.83,210.93a16,16,0,0,0,20.24,20.24l34.05-11.35A104,104,0,1,0,128,24Zm32,128H96a8,8,0,0,1,0-16h64a8,8,0,0,1,0,16Zm0-32H96a8,8,0,0,1,0-16h64a8,8,0,0,1,0,16Z',
dua:'M235.32,180l-36.24-36.25L162.62,23.46A21.76,21.76,0,0,0,128,12.93,21.76,21.76,0,0,0,93.38,23.46L56.92,143.76,20.68,180a16,16,0,0,0,0,22.62l32.69,32.69a16,16,0,0,0,22.63,0L124.28,187a40.68,40.68,0,0,0,3.72-4.29,40.68,40.68,0,0,0,3.72,4.29L180,235.32a16,16,0,0,0,22.63,0l32.69-32.69A16,16,0,0,0,235.32,180ZM120,158.75a23.85,23.85,0,0,1-7,17L88.68,200,56,167.32l13.65-13.66a8,8,0,0,0,2-3.34l37-122.22A5.78,5.78,0,0,1,120,29.78Zm47.44,41.38L143,175.72a23.85,23.85,0,0,1-7-17v-129a5.78,5.78,0,0,1,11.31-1.68l37,122.22a8,8,0,0,0,2,3.34l14.49,14.49Z',
gemi:'M221.06,110.59,208,106.23V56a16,16,0,0,0-16-16H136V24a8,8,0,0,0-16,0V40H64A16,16,0,0,0,48,56v50.23l-13.06,4.36A16,16,0,0,0,24,125.77V152c0,61.54,97.89,86.72,102.06,87.76a8,8,0,0,0,3.88,0C134.11,238.72,232,213.54,232,152V125.77A16,16,0,0,0,221.06,110.59ZM136,168a8,8,0,0,1-16,0V104.87a8,8,0,0,1,16,0Zm56-67.1L130.53,80.41a8,8,0,0,0-5.06,0L64,100.9V56H192Z',
oku:'M240,56V200a8,8,0,0,1-8,8H160a24,24,0,0,0-24,23.94,7.9,7.9,0,0,1-5.12,7.55A8,8,0,0,1,120,232a24,24,0,0,0-24-24H24a8,8,0,0,1-8-8V56a8,8,0,0,1,8-8H88a32,32,0,0,1,32,32v87.73a8.17,8.17,0,0,0,7.47,8.25,8,8,0,0,0,8.53-8V80a32,32,0,0,1,32-32h64A8,8,0,0,1,240,56Z',
kaz:'M245.66,69.66a8,8,0,0,1-11.32,0L216,51.31l-71,71L133.66,111l71-71L186.34,21.66a8,8,0,0,1,11.32-11.32l48,48A8,8,0,0,1,245.66,69.66ZM88,176a8,8,0,0,1-5.66-13.66L133.66,111,99.31,76.68a16,16,0,0,0-22.62,0l-56,56A15.89,15.89,0,0,0,16,144v80a16,16,0,0,0,16,16h80a15.86,15.86,0,0,0,11.31-4.69l56-56a16,16,0,0,0,0-22.62L145,122.34,93.66,173.66A8,8,0,0,1,88,176Z',
kus:'M236.44,73.34,213.21,57.86A60,60,0,0,0,156,16h-.29C122.79,16.16,96,43.47,96,76.89V96.63L11.63,197.88l-.1.12A16,16,0,0,0,24,224h88A104.11,104.11,0,0,0,216,120V100.28l20.44-13.62a8,8,0,0,0,0-13.32ZM126.15,133.12l-60,72a8,8,0,1,1-12.29-10.24l60-72a8,8,0,1,1,12.29,10.24ZM164,80a12,12,0,1,1,12-12A12,12,0,0,1,164,80Z',
bebek:'M134.16,24.1a4,4,0,0,0-3.56,1.81C120.3,41.48,120,55.79,120,56a8,8,0,0,0,9.68,7.79A8.24,8.24,0,0,0,136,55.68,8,8,0,0,1,144.8,48a8.14,8.14,0,0,1,7.2,8.23,24,24,0,0,1-48-.27c0-.63.09-10.78,5.44-24a4,4,0,0,0-4.59-5.39A104.16,104.16,0,0,0,24.07,131.66C26,186.72,71.23,231,126.32,231.9a104,104,0,0,0,7.84-207.8ZM80,127.91a12,12,0,1,1,12,12A12,12,0,0,1,80,127.91Zm80.27,54.77a61,61,0,0,1-64.54,0,8,8,0,0,1,8.54-13.54,45,45,0,0,0,47.46,0,8,8,0,0,1,8.54,13.54ZM164,139.91a12,12,0,1,1,12-12A12,12,0,0,1,164,139.91Z',
dinle:'M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24Zm20,128a4.21,4.21,0,0,0,1.33-.22,8,8,0,0,1,5.34,15.08A20,20,0,0,1,128,148c0-8.85,4.77-15.23,9-20.87,3.77-5,7-9.38,7-15.13a16,16,0,0,0-32,0,8,8,0,0,1-16,0,32,32,0,0,1,64,0c0,11.07-5.66,18.63-10.2,24.71-3.6,4.81-5.8,7.93-5.8,11.29A4,4,0,0,0,148,152Zm36-32a8,8,0,0,1-8-8,48,48,0,0,0-96,0c0,11.9,6.71,20.5,13.82,29.6,7,8.92,14.18,18.15,14.18,30.4a20,20,0,0,0,34,14.29,8,8,0,1,1,11.19,11.42A36,36,0,0,1,92,172c0-6.74-5-13.14-10.79-20.55C73.54,141.63,64,129.41,64,112a64,64,0,0,1,128,0A8,8,0,0,1,184,120Z',
uyar:'M200,72H160.2c-2.91-.17-53.62-3.74-101.91-44.24A16,16,0,0,0,32,40V200a16,16,0,0,0,26.29,12.25c37.77-31.68,77-40.76,93.71-43.3v31.72A16,16,0,0,0,159.12,214l11,7.33A16,16,0,0,0,194.5,212l11.77-44.36A48,48,0,0,0,200,72ZM179,207.89l0,.11-11-7.33V168h21.6ZM200,152H168V88h32a32,32,0,1,1,0,64Z',
yap:'M232,56V88a4,4,0,0,1-4,4H136V52a4,4,0,0,1,4-4h84A8,8,0,0,1,232,56Zm-4,52H184v44h44a4,4,0,0,0,4-4V112A4,4,0,0,0,228,108ZM88,152h80V108H88Zm-60,0H72V108H28a4,4,0,0,0-4,4v36A4,4,0,0,0,28,152Zm200,16H136v36a4,4,0,0,0,4,4h84a8,8,0,0,0,8-8V172A4,4,0,0,0,228,168ZM28,92h92V52a4,4,0,0,0-4-4H32a8,8,0,0,0-8,8V88A4,4,0,0,0,28,92Zm-4,80v28a8,8,0,0,0,8,8h84a4,4,0,0,0,4-4V168H28A4,4,0,0,0,24,172Z',
sabir:'M200,75.64V40a16,16,0,0,0-16-16H72A16,16,0,0,0,56,40V76a16.08,16.08,0,0,0,6.41,12.8L114.67,128,62.4,167.2A16.07,16.07,0,0,0,56,180v36a16,16,0,0,0,16,16H184a16,16,0,0,0,16-16V180.36a16,16,0,0,0-6.36-12.77L141.26,128l52.38-39.59A16.05,16.05,0,0,0,200,75.64Z',
sifa:'M128,116a12,12,0,1,1-12,12A12,12,0,0,1,128,116Zm84.28,39.72a40,40,0,1,1-56.56,56.56L128,184.57l-27.72,27.71a40,40,0,1,1-56.56-56.56L71.43,128,43.72,100.28a40,40,0,1,1,56.56-56.56L128,71.43l27.72-27.71a40,40,0,1,1,56.56,56.56L184.57,128Zm-95.59,17.53L82.75,139.31,55,167A24,24,0,1,0,89,201ZM161.94,128,128,94.06,94.06,128,128,161.94Zm39-39A24,24,0,1,0,167,55L139.31,82.75l33.94,33.94Z',
mujde:'M208,144a15.78,15.78,0,0,1-10.42,14.94L146,178l-19,51.62a15.92,15.92,0,0,1-29.88,0L78,178l-51.62-19a15.92,15.92,0,0,1,0-29.88L78,110l19-51.62a15.92,15.92,0,0,1,29.88,0L146,110l51.62,19A15.78,15.78,0,0,1,208,144ZM152,48h16V64a8,8,0,0,0,16,0V48h16a8,8,0,0,0,0-16H184V16a8,8,0,0,0-16,0V32H152a8,8,0,0,0,0,16Zm88,32h-8V72a8,8,0,0,0-16,0v8h-8a8,8,0,0,0,0,16h8v8a8,8,0,0,0,16,0V96h8a8,8,0,0,0,0-16Z',
gece:'M240,96a8,8,0,0,1-8,8H216v16a8,8,0,0,1-16,0V104H184a8,8,0,0,1,0-16h16V72a8,8,0,0,1,16,0V88h16A8,8,0,0,1,240,96ZM144,56h8v8a8,8,0,0,0,16,0V56h8a8,8,0,0,0,0-16h-8V32a8,8,0,0,0-16,0v8h-8a8,8,0,0,0,0,16Zm65.14,94.33A88.07,88.07,0,0,1,105.67,46.86a8,8,0,0,0-10.6-9.06A96,96,0,1,0,218.2,160.93a8,8,0,0,0-9.06-10.6Z',
sev:'M240,102c0,70-103.79,126.66-108.21,129a8,8,0,0,1-7.58,0C119.79,228.66,16,172,16,102A62.07,62.07,0,0,1,78,40c20.65,0,38.73,8.88,50,23.89C139.27,48.88,157.35,40,178,40A62.07,62.07,0,0,1,240,102Z',
dag:'M254.88,195.92l-54.56-92.08A15.87,15.87,0,0,0,186.55,96h0a15.85,15.85,0,0,0-13.76,7.84l-15.64,26.39a4,4,0,0,0,0,4.07l26.8,45.47a8.13,8.13,0,0,1-1.89,10.55,8,8,0,0,1-11.8-2.26L101.79,71.88a16,16,0,0,0-27.58,0L1.11,195.94a8,8,0,0,0,1,9.52A8.23,8.23,0,0,0,8.23,208H247.77a8.29,8.29,0,0,0,6.09-2.55A8,8,0,0,0,254.88,195.92ZM64.43,120,88,80l23.57,40ZM140,52a24,24,0,1,1,24,24A24,24,0,0,1,140,52Z',
yol:'M228,200a28,28,0,0,1-54.83,8H72a48,48,0,0,1,0-96h96a24,24,0,0,0,0-48H72a8,8,0,0,1,0-16h96a40,40,0,0,1,0,80H72a32,32,0,0,0,0,64H173.17A28,28,0,0,1,228,200Z',
yildiz:'M234.29,114.85l-45,38.83L203,211.75a16.4,16.4,0,0,1-24.5,17.82L128,198.49,77.47,229.57A16.4,16.4,0,0,1,53,211.75l13.76-58.07-45-38.83A16.46,16.46,0,0,1,31.08,86l59-4.76,22.76-55.08a16.36,16.36,0,0,1,30.27,0l22.75,55.08,59,4.76a16.46,16.46,0,0,1,9.37,28.86Z',
bayrak:'M232,56V176a8,8,0,0,1-2.76,6c-15.28,13.23-29.89,18-43.82,18-18.91,0-36.57-8.74-53-16.85C105.87,170,82.79,158.61,56,179.77V224a8,8,0,0,1-16,0V56a8,8,0,0,1,2.77-6h0c36-31.18,68.31-15.21,96.79-1.12C167,62.46,190.79,74.2,218.76,50A8,8,0,0,1,232,56Z'
};
const LI={tr:0,en:1,ru:2};
export const AD=Object.fromEntries(`adem:Hz. Âdem|Adam|Адам
havva:Hz. Havva|Eve|Хава
idris:Hz. İdris|Idris|Идрис
nuh:Hz. Nuh|Noah|Нух
hud:Hz. Hud|Hud|Худ
salih:Hz. Salih|Salih|Салих
ibrahim:Hz. İbrahim|Abraham|Ибрахим
hacer:Hz. Hacer annemiz|Our mother Hagar|Мать наша Хаджар
ismail:Hz. İsmail|Ishmael|Исмаил
bebek:Bebek İsmail|Baby Ishmael|Малыш Исмаил
lut:Hz. Lut|Lot|Лут
musa:Hz. Musa|Moses|Муса
bmusa:Bebek Musa|Baby Moses|Малыш Муса
harun:Hz. Harun|Aaron|Харун
davud:Hz. Davud|David|Давуд
suleyman:Hz. Süleyman|Solomon|Сулейман
eyyub:Hz. Eyyub|Job|Айюб
zulkifl:Hz. Zülkifl|Dhul-Kifl|Зуль-Кифль
yunus:Hz. Yunus|Jonah|Юнус
ilyas:Hz. İlyas|Elijah|Ильяс
yahya:Hz. Yahya|John|Яхья
meryem:Hz. Meryem|Mary|Марьям
isa:Hz. İsa|Jesus|Иса
rasul:Peygamberimiz ﷺ|Our Prophet ﷺ|Наш Пророк ﷺ
hatice:Hz. Hatice annemiz|Our mother Khadija|Мать наша Хадиджа
halime:Halime, sütannesi|Halima, his nurse|Халима, кормилица
crasul:Peygamberimiz ﷺ (çocukken)|Our Prophet ﷺ as a child|Наш Пророк ﷺ ребёнком
dede:Abdülmuttalib|Abdulmuttalib|Абдульмутталиб
melek:Melek|The angel|Ангел
cebrail:Melek Cebrail|Angel Gabriel|Ангел Джибриль
ali:Hz. Ali|Ali|Али
ebubekir:Hz. Ebû Bekir|Abu Bakr|Абу Бакр
safa:Safa tepesi|Safa hill|Холм Сафа
merve:Merve tepesi|Marwa hill|Холм Марва
haci:Bugün hacılar da burada yürür|Pilgrims still walk here today|И сегодня паломники ходят здесь`.split('\n').map(l=>{const i=l.indexOf(':');return [l.slice(0,i),l.slice(i+1).split('|')]}));
export const IS=Object.fromEntries(`anlat:anlat:İnsanlara anlatıyor|Teaching people|Учит людей
uyar:uyar:İyiliğe çağırıyor|Calling to what is good|Зовёт к добру
dua:dua:Dua ediyor|Praying|Молится
kos:kos:Su arıyor, koşuyor|Running to find water|Бежит, ищет воду
susadi:su:Susadı, su bekliyor|Thirsty, waiting for water|Хочет пить, ждёт воду
su:su:Su bulundu!|Water is found!|Вода нашлась!
cennet:sev:Cennette|In the Garden|В Раю
nimet:sev:Yeni evlerine geldiler|They reach their new home|Пришли в новый дом
vahiy:dinle:Allah'ın sözünü dinliyor|Listening to the words of Allah|Слушает слова Аллаха
getir:oku:İlk ayetleri getiriyor|Bringing the first verses|Приносит первые аяты
mujde:mujde:Müjde veriyor|Bringing good news|Приносит добрую весть
dinle:dinle:Müjdeyi dinliyor|Hearing the good news|Слушает добрую весть
kus:kus:Kuşları anlıyor|Understands the birds|Понимает птиц
sukur:dua:Allah'a şükrediyor|Thanking Allah|Благодарит Аллаха
zikir:kus:Dağlar ve kuşlarla Allah'ı anıyor|Praising Allah with birds and mountains|Славит Аллаха с птицами и горами
sabir:sabir:Sabrediyor|Being patient|Терпит
sifa:sifa:Hastalara yardım ediyor|Helping the sick|Помогает больным
sifal:su:Bu suyla iyileşiyor|This water heals him|Эта вода его лечит
dusun:dag:Mağarada düşünüyor|Thinking in the cave|Размышляет в пещере
kur:oku:Kur'an'ı öğretiyor|Teaching the Qur'an|Учит Корану
sar:sev:Onu teselli ediyor|Comforting him|Утешает его
gece:gece:Gece yolculuğunda|On the night journey|В ночном пути
namaz:dua:Namaz kıldırıyor|Leading the prayer|Ведёт молитву
mirac:yildiz:Göklere yükseliyor|Rising through the heavens|Возносится к небесам
tas:yap:Kâbe için taş taşıyor|Carrying stones for the Kaaba|Носит камни для Каабы
duvar:yap:Kâbe'nin duvarını örüyor|Building the Kaaba|Строит Каабу
kaz:kaz:Kuyuyu arıyor, kazıyor|Digging for the well|Копает колодец
yol:yol:Yol gösteriyor|Showing the way|Показывает путь
ayri:sev:Haksızlığı durduruyor|Stopping the injustice|Прекращает несправедливость
koru:sabir:Kâbe'nin yanında bekliyor|Waiting by the Kaaba|Ждёт у Каабы
baris:sev:Herkesi barıştırıyor|Making peace|Мирит людей
ortu:sev:Onu örtüyor, teselli ediyor|Covering and comforting him|Укрывает и утешает его
magara:dag:Düşünüyor, ibadet ediyor|Thinking and worshipping|Размышляет и поклоняется
kucak:bebek:Kucağında bebek Peygamberimiz ﷺ|Holding our Prophet ﷺ as a baby|Держит малыша, нашего Пророка ﷺ
bak:sev:Koyunlarına bakıyor|Caring for her sheep|Заботится об овцах
kuzu:sev:Kuzularla ilgileniyor|Looking after the lambs|Присматривает за ягнятами
emanet:sev:Emanetleri geri veriyor|Giving back the entrusted things|Возвращает доверенные вещи
gizli:dua:Mağarada, Allah'a güveniyor|In the cave, trusting in Allah|В пещере, уповает на Аллаха
yanin:sev:Peygamberimizin ﷺ yanında|Beside our Prophet ﷺ|Рядом с нашим Пророком ﷺ
yolda:yol:Medine'ye gidiyor|On the way to Medina|Идёт в Медину
kerpic:yap:Kerpiç taşıyor|Carrying mud bricks|Носит кирпичи
kir:bebek:Sepette, güvende|Safe in the chest|В сундуке, в безопасности`.split('\n').map(l=>{const [k,i,...t]=l.split(':');return [k,{i,t:t.join(':').split('|')}]}));
// film cümlesi → ışıktaki kişi/iş. Listede olmayan cümlede ışık çıkmaz: adı bilinmeyen ışık çocuğu şaşırtır.
export const WHO=Object.fromEntries(`p1.2 adem/anlat
p1.3 adem/cennet havva
p2.2 idris/anlat
p3.2 nuh/uyar
p4.3 hud/uyar
p6.3 ibrahim/dua
p8.1 ibrahim/dua hacer/nimet bebek
p8.2 hacer/kos bebek/susadi haci
p13.2 bmusa/kir
p13.5 musa/vahiy
p13.6 musa/uyar harun
p13.9 musa/anlat
p14.1 musa/dua
p14.2 harun/anlat
p14.6 harun/uyar
p15.5 davud/zikir
p16.1 suleyman/kus
p16.3 suleyman/sukur
p16.6 suleyman/uyar
p17.4 eyyub/dua
p17.5 eyyub/sifal
p18.2 zulkifl/sabir
p19.1 yunus/uyar
p20.2 ilyas/anlat
p20.3 ilyas/uyar
p23.6 yahya
p24.2 meryem/dinle melek/mujde
p24.3 meryem/sukur
p24.4 meryem
p24.5 isa/sifa
p24.7 isa/mujde
p25.1 rasul
p25.3 rasul/kur
s1.1 ibrahim/dua hacer/nimet bebek
s1.2 hacer/kos bebek/susadi
s1.3 hacer/su bebek
s1.5 ibrahim/duvar ismail/tas
s1.6 ibrahim/duvar ismail/tas
s4.3 dede/kaz
s4.4 dede/su
s4.7 dede/kaz
s7.6 rasul/vahiy
s9.2 rasul/dusun
s9.3 rasul/vahiy cebrail/getir
s9.4 hatice/sar rasul
s9.5 rasul
s9.6 rasul/anlat
s10.1 rasul/anlat
s10.7 rasul/sabir
s11.2 rasul/gece
s11.3 rasul/namaz
s11.4 rasul/mirac
s11.6 rasul/anlat
s12.2 rasul/yol
s15.5 rasul/anlat
s16.3 rasul/anlat
s16.6 rasul/anlat`.split('\n').map(l=>{const [k,...a]=l.split(' ');return [k,a.map(x=>x.split('/'))]}));
let lng='tr';export const dil=l=>lng=l;
const CV=new Map();
function yuz(ad,is,n){const key=[ad,is,n,lng].join();if(CV.has(key))return CV.get(key);const L=LI[lng],A=AD[ad]?.[L]||ad,W=IS[is],B=(W?W.t[L]:'')+(n!=null?(W?' · ':'')+n:''),yer=/^(safa|merve|haci)$/.test(ad),c=document.createElement('canvas'),x=c.getContext('2d'),F='"Alegreya Sans","Segoe UI",sans-serif';
 const f1='800 46px '+F,f2='700 38px '+F;x.font=f1;let w=x.measureText(A).width;x.font=f2;if(B)w=Math.max(w,x.measureText(B).width);const ic=W?.i||(ad=='haci'?'kos':yer?'dag':/^b(ebek|musa)$/.test(ad)?'bebek':'yildiz'),H=B?128:96,R=H-24,Wd=Math.ceil(w+R+58);c.width=Wd;c.height=H+26;
 x.fillStyle=yer?'#5b3a1eee':'#0d1c50ee';x.strokeStyle='#ffd987';x.lineWidth=5;x.beginPath();x.roundRect(4,4,Wd-8,H-8,H/2.6);x.fill();x.stroke();x.beginPath();x.moveTo(Wd/2-15,H-5);x.lineTo(Wd/2,H+20);x.lineTo(Wd/2+15,H-5);x.fillStyle='#ffd987';x.fill();
 x.beginPath();x.arc(H/2,H/2,R/2,0,7);x.fillStyle='#ffd987';x.fill();const k=R*.72/256;x.save();x.translate(H/2-128*k,H/2-128*k);x.scale(k,k);x.fillStyle='#14225a';x.fill(new Path2D(P[ic]));x.restore();
 x.textBaseline='middle';x.font=f1;x.fillStyle='#fff';x.fillText(A,H/2+R/2+16,B?H*.34:H/2+2);if(B){x.font=f2;x.fillStyle='#ffe2a0';x.fillText(B,H/2+R/2+16,H*.7)}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.generateMipmaps=false;t.minFilter=T.LinearFilter;const o={t,a:c.width/c.height,h:B?1:.75};if(CV.size>60){const [q,v]=CV.entries().next().value;v.t.dispose();CV.delete(q)}CV.set(key,o);return o}
const V=new T.Vector3();
// ışığın ya da bir yerin üstünde duran etiket; uzaklaşınca okunur boyda kalır
export function etiket(ad,is,{y=2.5,k=1,kat=0}={}){const m=new T.SpriteMaterial({transparent:true,depthTest:false,depthWrite:false,fog:false,toneMapped:false}),s=new T.Sprite(m);s.renderOrder=90;s.position.y=y;s.center.set(.5,-kat);s.userData.noRef=true;
 s.userData.yaz=(i,n)=>{const f=yuz(ad,i,n);m.map=f.t;m.needsUpdate=true;s.userData.f=f};s.userData.yaz(is);
 s.onBeforeRender=(R,sc,cam)=>{const f=s.userData.f,d=s.getWorldPosition(V).distanceTo(cam.position),fo=Math.tan(cam.fov*Math.PI/360),h=clamp(d*fo*.22,.34,4.2)*f.h*k*Math.min(1,cam.aspect*.85);if(Math.abs(s.scale.y-h)>.004){s.scale.set(h*f.a,h,1);s.updateMatrixWorld()}m.opacity=clamp((d-1.2)/1.2)*clamp((75-d)/12)};return s}
// ---- ilk karşılaşmada kısa açıklama ----
export function isikNe(lang,oku,sus){if(store.get('isik'))return Promise.resolve();dil(lang);const L=LI[lang];return new Promise(r=>{const e=document.createElement('section');e.id='isik';e.setAttribute('role','dialog');e.setAttribute('aria-modal','true');e.setAttribute('aria-labelledby','isb');e.innerHTML='<div class="card"><div class="isr" aria-hidden="true"><div class="ish"><img alt=""><i></i></div><div class="isg"><i></i></div></div><h2 id="isb"></h2><p></p><p></p><button class="pri"></button></div>';e.querySelector('img').src=yuz('hacer','kos').t.image.toDataURL();const [h,p,q,b]=['h2','p','p+p','button'].map(s=>e.querySelector(s));h.textContent=NE.b[L];p.textContent=NE.p[L];q.textContent=NE.q[L];b.textContent=NE.t[L];b.onclick=()=>{store.set('isik',1);sus?.();e.remove();r(1)};document.body.append(e);b.focus();oku?.()})}
