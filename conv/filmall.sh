cd .; for i in $@; do [ -f film/$i.ok ] && continue; timeout 900 python3 conv/film.py 56 7 $i 2>&1 | grep -v 404 && F=1 bash conv/enc.sh $i  && touch film/$i.ok; done; echo FILMDONE
