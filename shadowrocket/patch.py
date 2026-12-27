import urllib.request
UP="https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist.conf"
DIRECT=["futunn.com","futu.com","futuniuniu.com","futuhk.com","futustatic.com","moomoo.com","futu.cn","futubull.cn"]
text=urllib.request.urlopen(UP,timeout=30).read().decode()
block="# 孙先生自定义：富途直连（小组件空白修复）\n"+"\n".join(f"DOMAIN-SUFFIX,{d},DIRECT" for d in DIRECT)+"\n"
assert "[Rule]" in text
out=text.replace("[Rule]\n","[Rule]\n"+block,1)
open("shadowrocket.conf","w").write(out)
print(len(out.splitlines()))
