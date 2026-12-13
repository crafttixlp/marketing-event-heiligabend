from schrift import *
rows=["ABCDEFGHIJKLM","NOPQRSTUVWXYZ","ÄÖÜ abcdefghijklm","nopqrstuvwxyz äöüß","0123456789 .,’-–:!·&€#","Z’sammkommen 4 Höfe. 20 Schätze. 1 Tisch."]
s=''
for i,r in enumerate(rows):
    s+=render(r,20,90+i*110,60,'#2E2118')[0]
open('/tmp/plakate/fc_test.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1700 720"><rect width="1700" height="720" fill="#FBF7EE"/>{s}</svg>')
