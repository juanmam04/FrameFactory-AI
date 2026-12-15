export Q=1.5; D=$(python3 -c "import json;print(json.load(open('guia.json'))['D'])"); mkdir -p seg
python3 - <<P | xargs -P 2 -I{} sh -c 'set -- {}; [ -f seg/$1.mp4 ] || python3 film.py video $2 $3 seg/$1.mp4'
n=round($D*24); k=24*25
for i,a in enumerate(range(0,n,k)): print(f"{i:02d} {a/24} {min(n,a+k)/24}")
P
echo fin > seg/fin
