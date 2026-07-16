P = 201120
M = 10000000
while True :
   N = input("Enter your name: ")
   S = int(input("Enter your password: "))
   if S == P :
       print(f"                         Hello {N} ")
       print(f"Balance ({M})")
       print ("                   Deposit (1)  Withdrawal (2)")
       H = input("Enter your choice: ")
       if H == "1":
           O = int(input("Enter your amount: "))
           M = M + O
           print(f"Balance ({M})")
           print("Thank you")
           break
       elif H == "2":
           while True :
               H = int(input("Enter your amount: "))
               if H <= M:
                   M = M - H
                   print(f"Balance ({M})")
                   print("Thank you")
                   break
               else:
                   print("Ihsufficient balance")
           break

   else:
       print("Password is incorrect")
# FUTURE GOOGLE AI ENGINEER IN THE MAKING.
# M.A