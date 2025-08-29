a=int(input("enter your 1 number:"));
b=int(input("enter your 2 number:"));
c=int(input("enter your 3 number:"));
if(a>b and a<c)or(a<b and a>c):
    print("middle number=:",a);
elif(b>a and b<c) or (b<a and b>c):
    print("middle=:",b);
else:
    print("middle=",c);