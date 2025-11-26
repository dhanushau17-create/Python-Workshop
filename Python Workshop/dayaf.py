student1="suvas"

student2="darshan"
student3="dhanu"
student4="buvan"
student5="pravin"
student6="pavan"


student_names=["darshan","dhanu","buvan","pravin","pavan"];
print(student_names[1])

student_names[3]="Hruthik"
print(student_names)

student_names.append("punith")
print(student_names)

student_names.remove("darshan")
print(student_names)

student_names.insert(1,'om')
print(student_names)

student_names.pop(3)
print(student_names)
print(f"length of list :{len(student_names)}")
print(student_names.reverse())
