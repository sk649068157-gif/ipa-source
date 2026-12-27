import re
import urllib.request
UP="https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist.conf"
DIRECT=["futunn.com","futu.com","futuniuniu.com","futuhk.com","futustatic.com","moomoo.com","futu.cn","futubull.cn"]
text=urllib.request.urlopen(UP,timeout=30).read().decode()
# 删除上游里所有富途/moomoo 的 Proxy 行，让它们走黑名单默认直连
lines=[l for l in text.splitlines() if not re.search(r'(futu|moomoo)[^,]*,Proxy$', l.strip())]
text="\n".join(lines)+"\n"
block="# 孙先生自定义：富途直连（小组件空白修复）\n"+"\n".join(f"DOMAIN-SUFFIX,{d},DIRECT" for d in DIRECT)+"\n"
assert "[Rule]" in text
out=text.replace("[Rule]\n","[Rule]\n"+block,1)
open("shadowrocket.conf","w").write(out)
print(len(out.splitlines()))
