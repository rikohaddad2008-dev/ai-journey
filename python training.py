#name= is used to link name and the input in the pc mind
#input is basically the response you get from the terminal for the question
#remove unnecessary white space from str(string) by strip
# capitalize to  capitalize  the first word of input only
# title makes 1st letter of  all input capital
name=input("What is your name?").strip().title()
#split user name into first and last name
first=name.split(" ")[0]
print(f"Hello {name}")
# sep is for what you put between the arguments u put and since i put it empty it means i dont want a seperation
#use def to link smth like happy birth day in this case to printing smth so u dont have to do it manually all the time

# def hello():
#    print("hello world")
# so when you call hello() it will print the message with the name you put in the input without you having to write the print statement every time
def hello():
    print(f"hello, {name}")
hello()
#------------------------------------------------
name=input("What is ur name?")
age=input("age? ")
match name :
    case "harry":
        print("Griffindor")
    case "draco":
        print("slitherin")
    case _:
        print("who")
