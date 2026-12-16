export PAG=vertical.html Q=1.5
printf "v1a 1.25 30.25\nv1b 30.25 59.5\nv2 91.75 124.75\nv3a 343 369\nv3b 369 395\n" | xargs -P 2 -L1 sh -c 'python3 film2.py video $1 $2 $0.mp4'
echo fin > shorts.fin
