temperature= int(input("Please enter the temperature in Celcius "))
if temperature < 25:
    outfit= "jacket"
    print ("Today is cold")
    print ("Wear a", outfit)
else:
    outfit= "t-shirt"
    print ("Today is a fine weather")
    print ("Wear a", outfit)
weather= input ("Please enter the weather ")
if weather== "raining":
    print ("Bring an umbrella")

wind_speed= int(input ("Please enter the windspeed "))
if wind_speed > 30:
    print ("Wear a windbreaker over your", outfit)
else:
    print ("No need to wear a windbreaker over your", outfit)

print ("temperature", temperature)
print ("outfit", outfit)
print ("windspeed", wind_speed)
print ("weather", weather)
