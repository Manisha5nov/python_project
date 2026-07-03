email=input("enter a number =")
if "@" in email and "." in email:
    print("Valid email address")
    if ("@" in email) and (email.count("@")==1):
        if email[-3]==".":
            for i in email:
                if i==" ":
                    print("Invalid email 1")
                    break
            else:
                print("Valid email address")
        else:
            print("Invalid email 2")
    else:
        print("Invalid email 2")
            
else:
    print("Invalid email address")
    