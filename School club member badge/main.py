name= input ("Insert member name: ")
club= input ("Insert club name: ")
membernumber= 12
points= 15
isactive= True
print ("Member Number:", membernumber, "-> type:", type(membernumber))
print ("Points:", points, "-> type", type(isactive))
print ("Active:", isactive, "-> type:", type(isactive))
badgecode= name[0:3] + club[-1:] + str(membernumber)
print ("Badge code", badgecode)
print ("======= CLUB BADGE =======")
print ("Member: ", name)
print ("Club: ", club)
print ("Code: ", badgecode)
print ("Points: " + str(points) + " | Active: " + str(isactive))
