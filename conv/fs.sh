python3 conv/film.py 1 .1 $1 2>&1 | grep -v 404 | tail -12; python3 - $1 <<'P'
import cv2,numpy as np,sys
l=sys.argv[1].split(','); r=[cv2.resize(cv2.imread(f'./film/{i}/000.jpg'),(720,405)) for i in l]
if len(r)%2: r.append(r[0]*0)
cv2.imwrite('./sheet.jpg',np.vstack([np.hstack(r[i:i+2]) for i in range(0,len(r),2)]))
P
