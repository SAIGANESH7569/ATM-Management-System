username='sai'
password='sg7569'

c_name=input("enetr your useer name : ")
c_pass=str(input("enter your password: "))

if c_name==username and c_pass==password:
    print('''
    1.deposite
    2.withdraw
    3.ministatement
    4.exit    
    ''')
    amount=50000
    option=int(input("select your option: "))
    if option==1:
        dep=int(input("enter amount to deposit: "))
        amount+=dep
        print("totalamount",amount)
    elif option==2:
        withd=int(input("enter thye amount to withdraw: "))
        amount-=withd
        print("total amount",amount)
    elif option==3:
        print("======ATM======")
        print("username:",username)
        print("totalamount:",amount)
        print("THANKS FOR VISITING")
        print("====================")
    elif option==4:
        exit()
else:
    print("please enter the correct logins")


        
