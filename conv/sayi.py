# rakamları okunduğu gibi yazar: yaz('tr',"1453'te") -> "bin dört yüz elli üç'te"; ses modelleri rakamları yanlış okuyor
import re
TB=' bir iki üç dört beş altı yedi sekiz dokuz'.split(' ');TO=' on yirmi otuz kırk elli altmış yetmiş seksen doksan'.split(' ')
def tr(n):
    o=[]
    if n>=1000: o+=[TB[n//1000]] if n>=2000 else []; o+=['bin']; n%=1000
    if n>=100: o+=[TB[n//100]] if n>=200 else []; o+=['yüz']; n%=100
    return ' '.join(x for x in o+[TO[n//10],TB[n%10]] if x)
EB='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();EO='  twenty thirty forty fifty sixty seventy eighty ninety'.split(' ')
EI={1:'first',2:'second',3:'third',5:'fifth',8:'eighth',9:'ninth',12:'twelfth'}
def e2(n): return EB[n] if n<20 else EO[n//10]+('-'+EB[n%10] if n%10 else '')
def en(n):
    if n<100: return e2(n)
    if n<1000: return EB[n//100]+' hundred'+(' and '+e2(n%100) if n%100 else '')
    a,b=divmod(n,100); return e2(a)+' '+('hundred' if not b else ('oh '+EB[b] if b<10 else e2(b)))
def eno(n):
    if n<20: return EI.get(n,EB[n]+'th')
    return EO[n//10][:-1]+'ieth' if n%10==0 else EO[n//10]+'-'+eno(n%10)
RB=' один два три четыре пять шесть семь восемь девять десять одиннадцать двенадцать тринадцать четырнадцать пятнадцать шестнадцать семнадцать восемнадцать девятнадцать'.split(' ');RO='  двадцать тридцать сорок пятьдесят шестьдесят семьдесят восемьдесят девяносто'.split(' ');RH=' сто двести триста четыреста пятьсот шестьсот семьсот восемьсот девятьсот'.split(' ')
R1={1:'перв',2:'втор',4:'четвёрт',6:'шест',7:'седьм',8:'восьм',40:'сороков'};H1={5:'пятисот',7:'семисот',9:'девятисот'}
def ru(n):
    o=['тысяча'] if n>=1000 else []; n%=1000; o.append(RH[n//100]); n%=100; o+=[RB[n]] if n<20 else [RO[n//10],RB[n%10]]; return ' '.join(x for x in o if x)
def ruo(n,c): # c: ый | ого | ом
    if n%1000%100==0: return ru(n-n%1000)+' '+H1.get(n%1000//100,'')+{'ый':'ый','ого':'ого','ом':'ом'}[c]
    k=n%100; m=k if k<20 or k%10==0 else k%10; pre=ru(n-m) if n-m else ''
    if m==3: s={'ый':'третий','ого':'третьего','ом':'третьем'}[c]
    else:
        st=R1.get(m) or (RB[m] if m<20 else RO[m//10]).rstrip('ь'); st={'пятьдесят':'пятидесят','шестьдесят':'шестидесят','семьдесят':'семидесят','восемьдесят':'восьмидесят','девяносто':'девяност'}.get(st,st)
        s=st+(({'ый':'ой'}.get(c,c)) if m in(2,6,7,8,40) else c)
    return (pre+' '+s).strip()
def yaz(l,s):
    N=lambda f:(lambda m:f(int(m[0])))
    if l=='tr': return re.sub(r'\d+',N(tr),s)
    if l=='en':
        M='January|February|March|April|May|June|July|August|September|October|November|December'
        s=re.sub(rf'(\d+) ({M})',lambda m:f'the {eno(int(m[1]))} of {m[2]}',s); return re.sub(r'\d+',N(en),s)
    M='января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря'
    s=re.sub(rf'(\d+) (?={M})',lambda m:ruo(int(m[1]),'ого')+' ',s)
    for w,c in(('году','ом'),('года','ого'),('год','ый')): s=re.sub(rf'(\d+) (?={w}\b)',lambda m:ruo(int(m[1]),c)+' ',s)
    return re.sub(r'\d+',N(ru),s)
if __name__=='__main__':
    import json
    L=json.load(open('conv/lines.json'))
    for i,l in enumerate(('tr','en','ru')):
        print(l,' | '.join(m for m in(re.search(r'(\S+ )?\S*\d.{0,14}',yaz2)and yaz(l,re.search(r'(\S+ )?\S*\d.{0,14}',yaz2)[0]) for p in L if p not in('qx','wx') for k in L[p] for yaz2 in[L[p][k]['t'][i]] if re.search(r'\d',yaz2))))
