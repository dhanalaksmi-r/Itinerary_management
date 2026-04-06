import random
import mysql.connector as mc
conn=mc.connect(host='localhost',password='dhana@250611',user='root',database='itinerary_management')
cursor=conn.cursor()


def guide():
    global a,b
    guider=random.randint(0,10)
    names=["Adhiban Cyrus","Bharath Ram","Logha Vani","Janani","Balaji","Navneet","Athi sankara Kailash","Keerthana","Kamale","Nandhini"]
    phone=["9836826891","9283829119","7281928911","8329917910","9389217810","9372879171","9028718918","8919783287","7278618781","9287197197"]
    a,b=names[guider],phone[guider]
              
def planner():
    global l,choice,a,b,fees,city,fee
    l=[]
    
    cursor.execute("select * from places")
    place=cursor.fetchall()
    print("Select your preferred place from the below places:")
    print("\n")
    print("Pcode","Place")
    for x in place:
        for i in x:
             print(i,end="  ")
        print("\n")
#place code 
    pc=input("Enter your preferred pcode:")
    d={"P01":"chf","P02":"cop","P03":"kop","P04":"map","P05":"trp"}
    k=d[pc]
    d1={"P01":"CHENNAI","P02":"COIMBATORE","P03":"KODAIKANAL","P04":"MADURAI","P05":"TRICHY"}
    city=d1[pc]
         
    if pc!="":
         print("                                      Details of accomodation                                       ")#accomodation 
         y="select * from {} where fcode between 'A01' and 'A10'".format(k)
         cursor.execute(y)
         acc=cursor.fetchall()
         for x in acc:
             for j in x:
                 print(j)
             print()
        
         ach=input("Enter accomodation code (eg A09) : ")
         y="select fname,Address,contact from {} where fcode='{}'".format(k,ach)
         cursor.execute(y)
         a=cursor.fetchall()
         for x in a:
             l.append(x)
         
         print("                                      Food Details                                      ")#food details
         
         y='select * from {} where fcode between "F01" and "F10" '.format(k)
         
         cursor.execute(y)
         food=cursor.fetchall()
         for x in food:
              for i in x:
                  print(i)
              print()
         stop=1
         
         while stop!=0:
              fch=input("Enter food code (eg F02) : ")
              
              cursor.execute("select fname,Address,contact from {} where fcode='{}'".format(k,fch))
              f=cursor.fetchall()
             
              for x in f:
                  l.append(x)
              stop=int(input("Press any number to append more food places or 0 to stop:"))
         print("                                      Spots                                        ")                #spots
         y='select * from {} where fcode between "E01" and "E10" '.format(k)
         
         
         cursor.execute(y)
         ecc=cursor.fetchall()
         for x in ecc:
             for j in x:
                 print(j)
             print()
         stop=1
         
         while stop!=0:
             fch=input("Enter spot code (eg E02) : ")
             stop=int(input("Enter 1 to append more spots or 0 to stop:"))
             cursor.execute("select fname,Address,contact from {} where fcode='{}'".format(k,fch))
             e=cursor.fetchall()
             
             for x in e:
                 l.append(x)
    print("Do you need to hire a tour guide?\nIf yes, book by paying rs:2000")            
    choice=input("Enter yes to confirm booking:")
    if choice=="yes":
        guide()
        
        fee=input("Pay amount-2000:")
        if fee=="2000":
            fees="paid"
    else:
        pass
    
        



login=input("Enter 'S' to login into the tour planner:")

if login=='S':
    person=input("Enter your name:")
    contact=int(input("Enter your mobile number:"))
    date=input("Enter date of journey (eg:03.01.2025)")
    
    planner()
else:
    print("Invalid login")

    
    
  
print("*"*100)
print("                                                   WE PLAN, YOU ENJOY!!!                                                ")
print("*"*100)
print("Name(tour coordinator):",person)
print("Contact(tour coordinator)",contact)
print("Date of journey:",date)
print("Place:",city)

if choice=="yes":
    
    print("*"*100)
    print("                                                     TOUR GUIDE                                               ")
    print("*"*100)
    print("Name(Guide):",a)
    print("Contact:",b)
    print("Fees for tour guide:",fees,fee)
print("*"*100)
print("                                       Entire details of the journey                                             ")
print("*"*100)
print("#ACCOMODATION\n#FOOD\n#SPOTS")
for i in l:
    for x in i:
        print(x)
    print()
print("                                              Wander well, my friend (•‿•)                                                ")
print("                                           Wishing you miles of smiles (•‿•)                                            ")
    
        

       
         
         
    
    

    

    




   
   
    
  
    

