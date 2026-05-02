#attendance
medical = input("Do you have any medical conditions? (True/False): \n")

if (medical == True):
    print("Allowed to attend exam")
else:
    atten = int(input("What is your attendance percentage? \n"))
    if atten >= 75:
        print("\nYou can attend exam")
    else:
        print("\nYou can't attend exam")