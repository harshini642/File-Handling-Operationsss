import os
if os.path.exists("codingal.txt"):
    with open("codingal.txt","r")as f:
        for line in f.readlines():
            s=line.split()
            print(s)

else:
    f=open("codingal2.txt","x")

