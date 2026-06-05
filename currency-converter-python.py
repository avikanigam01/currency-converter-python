#currency conversion
try:
    a= int(input("Enter amount in indian rupee: "))
    currency= int(input("Enter currency in which you want to convert 1 for USD and 2 for EUR: "))
    def eur(a):
        return a/95
    def usd(a):
        b =a/80
        return b
    if currency==1:
        print ("Your amount in usd is: $ ", usd(a))
    elif currency==2:
        print ("Your amount in usd is: ", eur(a),"eur")
    else:
        print("Currency not supported")
except Exception as e:
    print(e)