#Students Marks Analyzer
print("*"*40)
print("           Students Marks Analyzer:              ")
print("*"*40)

student={}
def add_std():
    name=input("Enter Student name: ")
    marks=float(input("Enter Marks: "))
    student[name]=marks
    print("Student added Sucessfully\n")
def display_std():
    if not student:
        print("No student Record Found!")   
        return
    print("Students Record Here ::\n")
    for name,marks in student.items():
        print("{} got {} marks.".format(name,marks),end="\n")
def avg_marks():
    if not student:
        print("No student Record Found!")   
        return
    avg=sum(student.values())/len(student)
    print("Avg Marks:: {}".format(avg))

def topper():
    if not student:
        print("No student Record Found!")   
        return
    top_std=max(student,key=student.get)
    print("Topper:: {}".format(top_std))
    print("Marks: {}".format({student[top_std]}))

def highest_lowest():
     if not student:
        print("No student Record Found!")   
        return
     highest=max(student.values())
     lowest=min(student.values())
     print("Highest : {} \n Lowest: {}".format(highest,lowest))
#Calling Functions::
while True:
  print("1. Add Students")
  print("2. Display Students")
  print("3. Average Marks")
  print("4. Find Topper")
  print("5. Highest & lowest Marks")
  print("6. Exit()")
  choice=input("Enter choice :")
  if choice=="1":
    add_std()   
  elif choice=="2":  
    display_std()
  elif choice=="3":  
    avg_marks()
  elif choice=="4": 
    topper()
  elif choice=="5":  
    highest_lowest()
  elif choice=="6":
    print("Goodbye!")
    break
  else:
     print("Invalid Choice")
