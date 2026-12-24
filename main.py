import os
line = "I drove past your street today and almost knocked, just to say the soup you made that winter is still the best thing anyone ever did for me."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(line+"\n")
