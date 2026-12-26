# uzun soru paketini GitHub süre sınırına sığacak parçalara böler: quiz1..quiz5 (bu bölümlerin soruları qx ile ayrıca okundu)
import re
def ekle(L,n=5):
    K=[k for k in L['quiz'] if not re.match('g?(dogum|hira|hicret)',k)]; b=-(-len(K)//(4*n))*4   # bir soru ve üç cevabı bölünmez
    for i in range(n): L[f'quiz{i+1}']={k:L['quiz'][k] for k in K[i*b:(i+1)*b]}
    return L
