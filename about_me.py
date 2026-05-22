name=str(input("Enter your name:"))
age=int(input("Enter your age:"))
father=str(input("Enter your father's name:"))
mother=str(input("Enter your mother's name:"))
school=str(input("Enter which school are you studying:"))
std=int(input("Enter which standard you are studying:"))
sec=str(input("Enter which section you are studying:"))
name=name.capitalize()
father=father.capitalize()
mother=mother.capitalize()
school=school.capitalize()
sec=sec.capitalize()
print(f"""Your name is {name}.
Your age is {age}.
Your father's name is {father}.
Your mother's name is {mother}.
Your studying in {school} school.
Your studying in {std}th standard.
Your studying in {sec} section.""")