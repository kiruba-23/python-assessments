try:
    name=["kirubashini","Madhumitha","Gayathri","Uma","suban"]
    indexnum=int(input("Enter your index number"))
    # print(name[indexnum])

except Exception as e:
    print("Error occured in your code",e)
else:
    print("Your code run sucessfully")
finally:
    print("Your code ends here")

with open("student1.txt","a") as file:
    Name=input("Enter your name: ")
    Age=int(input("Enter your age:"))
    course=input("Enter your course:")
    file.write(f"Name:{Name}\nAge:{Age}\ncourse:{course}")

with open("student1.txt","r") as files:
    fileshown=files.readlines()
    print(fileshown)

with open("notes.txt","a") as notes:
    for i in range(5):
        line=input("Enter line: ")
        notes.write(f"{line}\n")



with open("notes.txt","r") as lin:
    lines=lin.readlines()
    print(lines)
    count=0
    for liness in lines:
        count+=1
    print(count)






