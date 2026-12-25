homework= int(input ("How many minutes does it take to do your homework? "))
if homework > 40:
    start_time= "now"
    print ("that homework takes ALOT of time!")
else:
    start_time= "now and quickly"
    print ("that homework is VERY quick!")
free_time= int (input ("How many minutes do you have after homework? "))
if free_time < 5:
    play_time= "do more homework"
    print ("you don't have much free time")
else:
    play_time= "play outside"
    print ("you have some playtime")
print ("===========DAILY PLAN============")
print ("When you should start: ", start_time)
print ("What you should do after homework: ", play_time)
