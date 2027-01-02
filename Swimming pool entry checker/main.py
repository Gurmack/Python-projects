print ("=====SWIMMING POOL ENTRY CHECKER=====")
age= int(input ("How old are you? "))
swimmingmeters= input ("Can you swim 25 meters? ").strip().lower()
adultsupervision= input ("Is an adult accompanied with you? ").strip().lower()
print ()
print ("=====Entry decision=====")
print ("-" * 32)
if age < 4:
    print ("Age Group: Toddler/Baby")
elif age < 13:
    print ("Age Group: Child")
elif age < 18:
    print ("Age Group: Teenager")
elif age < 70:
    print ("Age Group: Adult")
else:
    print ("Age Group: Senior")
if swimmingmeters == "yes" and adultsupervision == "yes":
    print ("Deep pool   : Allowed - You can swim in the deep pool")
if age < 13 or swimmingmeters == "no":
    print ("Shallow end: Stay in the shallow end")
if not (adultsupervision == "yes"):
    print ("No adult with you: Ask a lifeguard to supervise you")
