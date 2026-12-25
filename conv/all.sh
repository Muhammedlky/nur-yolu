for c in 2 0 7 10 1 3 4 5 6 8 9 11; do q=0; [ $c = 2 -o $c = 0 ] && q=1; timeout 420 python3 conv/auto.py $c tr girl 380 $q > au_$c.log 2>&1; done; echo BITTI > au_done
