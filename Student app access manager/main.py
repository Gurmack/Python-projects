print ("Pick between the coding app, math app, english app, science app or the reading app")
camera= 1
mic= 2
storage= 4
approvedapps= ["coding app", "math app", "english app", "science app", "reading app"]
restrictedapps= ["gaming app", "shopping app", "social media app"]
requestedapp= input ("Which app do you want to access? ").lower()
print ("\n---IDENTITY OPERATOR CHECK---")
studentage= 41
if type(studentage) is int:
    print ("student age is stored as a number")
if type(studentage) is not str:
    print ("student age is not stored in text")
print ("\n---MEMBERSHIP OPERATOR CHECK---")
if requestedapp in approvedapps:
    print (requestedapp, "is an approved student app")
else:
    print (requestedapp, "is not an approved student app")
if requestedapp not in restrictedapps:
    print ("This app is not in the restricted list")
else:
    print ("Access denied because the app is restricted")
print ("\n---APP PERMISSION SETTINGS---")
studentspermission= camera | mic
print ("Permission bits:", bin(studentspermission))
if studentspermission & camera:
    print ("Camera permission: Enabled")
if studentspermission & mic:
    print ("Mic permission: Enabled")
if studentspermission & storage:
    print ("Storage permission: Enabled")
else:
    print ("Storage permission: Disabled")
print ("\n---BIT SHIFT DEMONSTRATION---")
print ("Camera bit:", bin(camera))
print ("After left shift:", bin(camera << 1))
print ("Storage bit:", bin(storage))
print ("After right shift:", bin(storage << 1))
print ("\n---FINAL ACCESS RESULT---")
if requestedapp in approvedapps and requestedapp not in restrictedapps:
    print ("Access granted to", requestedapp)
else:
    print ("Access denied to", requestedapp)
