attendance = float(input("Please enter your attendance percentage: "))
cause = input ("Was there a medical cause for your attendance? y/n: ")
if attendance >= 75:
    print ("You are allowed to sit in the exam.")
else:
    if cause.lower () == 'y':
     print ("You are allowed to sit in the exam.")
    else:
       print ("Sorry, you are not allowed to sit in the exam.")  
