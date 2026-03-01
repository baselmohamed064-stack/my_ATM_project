pin="1234"
balance=1000
i=1
while 1<=5:
  a=input("enter your pin: ")
  if a==pin:
     print("1. withdraw")
     print("2. balance enquiry")
     print("3. deposit")
     print("4. exit")
     b=int(input("enter your choice: "))
     try:
       if b==1:
         c=int(input("enter the amount: "))
         if c<=balance:
           print("collect your cash")
           balance=balance-c
           print("your balance is: ",balance)
           break
         else:
            print("insufficient balance")
       elif b==2:
         print("your balance is: ",balance)
         break
       elif b==3:
         d=int(input("enter the amount: "))
         balance=balance+d
         print("your balance is: ",balance)
         break
       elif b==4:
         print("thank you")
         break  
     except:
       print("invalid choice")
  else:
    i=i+1
    print("wrong pin")
  if i==4:
     print("card blocked")
     break
