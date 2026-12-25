python3 conv/line.py $1 $2 2>&1 | grep -v 404 | cut -c1-700 | head -20; python3 -c "
import cv2,numpy as np;n=len('$1'.split(','));cv2.imwrite('sheet.jpg',np.vstack([cv2.imread(f'e{i}.png') for i in range(n)]))"
