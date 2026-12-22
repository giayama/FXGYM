import re
p='index.html'
s=open(p,encoding='utf-8',newline='').read()
n=len(re.findall(r'\bdate:\s*"\d{4}/\d{2}/\d{2}"',s))
assert n, '找不到訓練日期'
desc=f'福星健客 {n} 次訓練紀錄'
s=re.sub(r'(id="totalSessions">)\d*(<)',rf'\g<1>{n}\g<2>',s)
tags=f'<meta property="og:title" content="福星健客">\n<meta property="og:description" content="{desc}">\n<meta name="description" content="{desc}">'
if 'property="og:description"' in s:
    s=re.sub(r'(<meta (?:property="og:description"|name="description") content=")[^"]*(")',rf'\g<1>{desc}\g<2>',s)
else:
    s=s.replace('<title>福星健客</title>','<title>福星健客</title>\n'+tags,1)
open(p,'w',encoding='utf-8',newline='').write(s)
print(desc)
