a = input("enter the string that you want to convert")



reverse = a[::-1]
reverse = reverse[0:2]
reverse = reverse[::-1]

firsttwo = a[0:2]




if(len(a)==3):
    b = a[::-1]
    print(b)
else:
    b = a.strip(a[0:2])
    c = b[::-1]
    x = c.strip(c[0:2])
    x = x[::-1]

    j = f"9sn{x}3js"
    print(j)


ask = input(" if you want to decode print print yes  ")
if(ask == "yes"):
 def decode():
   
   u =  j.strip(j[0:3])
   u = u[::-1]
   u= u.strip(u[0:2])
   u = u[::-1]
   k = f"{firsttwo}{u}{reverse}"
   print(k)

decode()


 








