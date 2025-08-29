a=int(input("enter your 1 number:"));
b=int(input("enter your 2 number:"));
c=int(input("enter your 3 number:"));
d=int(input("enter your 4 number:"));
e=int(input("enter your 5 number:"));
total=a+b+c+d+e;
percentage=(total/500)*100;
print("total=",total,"percent=",percentage);
if percentage>=80:
    print("grade a");
elif percentage>60:
    print("grade b");
elif percentage>40:
    print("grade c");
    
else:
    print("grade d");