print("---Petrol Vs Diesel Vs CNG Vs EV-----")

distance = int(input("Please enter the distance (in Km):"))

print("-------------------------------")
petrol_mileage = float(input("Enter the mileage of petrol (in l):"))
petrol_cost = float(input("Enter the price of petrol:"))

print("-------------------------------")
petrol_required = distance/petrol_mileage
petrol_price = petrol_required*petrol_cost

diesel_mileage = float(input("Enter the mileage of diesel (in l):"))
diesel_cost = float(input("Enter the price of diesel:"))

diesel_required = distance/diesel_mileage
diesel_price = diesel_required*diesel_cost
print("-----------------------------------------")

'''cng_mileage=float(input("Enter the mileage of cng (km/kg):"))
cng_cost=float(input("Enter the price of cng:"))

cng_required = distance/cng_mileage
cng_price = cng_required*cng_cost'''

print("---------------------------------")
print("petrol need is:",petrol_required,"l")
print("price of petrol is:",petrol_price)

print("-----------------------------")
print("diesel need is:",diesel_required,"l")
print("price of diesel is:",diesel_price)

'''print("---------------------------------")
print("cng need is:",cng_required,"kg")
print("price of cng is:",cng_price)'''

print("---------------------------------")

if diesel_price > petrol_price:
    Compare_price=diesel_price - petrol_price 
    print("Petrol is benificial by=",Compare_price)
    
elif  petrol_price > diesel_price :
    Compare_price=petrol_price - diesel_price
    print("Diesel is benificial by =",Compare_price) 

''''elif cng_price>petrol_price and diesel_price:
    Compare_price= cng_price - petrol_price or cng_price - diesel_price
    print("3 is more benificial",Compare_price)'''
    
'''elif cng_price>diesel_price:
    Compare_price= cng_price - diesel_price
    print("petrol is more benificial",Compare_price)
    
elif diesel_price>cng_price :
    Compare_price=diesel_price - cng_price 
    print("cng is benificial by=",Compare_price)
    
elif  petrol_price>cng_price:
    Compare_price=petrol_price - cng_price
    print("cng is benificial by =",Compare_price) '''
    
    



