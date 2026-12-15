from lib import *
cells=[striezel(),kernoel(),sturm(),kaeseplatte(),korb(),passkarte()]
b='<rect width="1500" height="1000" fill="#F6EFE2"/>'
for i,c in enumerate(cells):
    x=250+(i%3)*500;y=250+(i//3)*500
    b+=teller(x,y,190)+g(c,x,y-10 if i!=0 else y,0.8)
open('ill.svg','w').write(svg(1500,1000,b,'t'))
