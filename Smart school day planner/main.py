print ("Smart school day planner")

print ("Answer these 3 quetions and we will plan your day!")

weather= input("What type of weather is it?: ").strip().lower()

homework= input("How much homework do you have?: ").strip().lower()

day= input("What day is it? Monday-Sunday: ").strip().capitalize()

# Topic 1 -- if-elif-else: classify the day

if day in ("Saturday", "Sunday"):

    print("Day type : Weekend - enjoy your free time!")

elif day == "Monday":

    print("Day type : First day of the week. Pack your weekly planner.")

elif day == "Friday":

    print("Day type : Last school day. Return library books today.")

elif day in ("Tuesday", "Wednesday", "Thursday"):

    print("Day type : Regular school day. Stay focused!")

else:

    print("Day type : Day not recognised. Please check the spelling.")

# Topic 2 -- AND operator: sunny AND homework done

if weather == "sunny" and homework == "yes":

    print("After school: Head to the park - great weather and homework is done!")

# Topic 3 -- OR operator: rainy OR cloudy

if weather == "rainy" or weather == "cloudy":

    print("Weather tip : Pack your umbrella - it may get wet outside.")

# Topic 4 -- NOT operator: homework NOT done

if not (homework == "yes"):

    print("Homework : Not done yet. Finish it before going out!")

# Topic 5 -- Combining AND + OR + NOT together

if weather == "rainy" and not (homework == "yes"):

    print("Best plan : Stay in, finish homework, then watch your favourite show.")

elif weather == "sunny" and homework == "yes" and not (day in ("Saturday", "Sunday")):

    print("Best plan : All set for a great school day - you are prepared!")

elif day in ("Saturday", "Sunday") and weather == "sunny":

    print("Best plan : Perfect weekend weather - head outside and have fun!")

else:

    print("Best plan : Take it one step at a time - you have got this!")
