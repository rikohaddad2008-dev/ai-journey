try :
    mass=float(input("what is your weight in kg ?"))
    height =float(input("what is your height in m"))
    bmi=mass/height**2

    approx=round(bmi,1)
    print(f"{approx} ")
    if bmi<=18.5 :
        print("underweight")
    elif bmi<=24.9 :
        print ("normal")
    elif bmi<=34.9 :
        print ("obesity class 1")
    elif bmi<=39.9 :
        print ("obesity class 2")
    elif bmi>39.9 :
        print("obesity calss 3")
except ValueError :
    print("no")



