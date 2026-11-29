import json

courses = '{"name" : "Ratnesh Singh", "age": 35, "gender": ["Male","Female"]}'

dict_courses = json.loads(courses)
print(type(dict_courses))
print(dict_courses["name"])
gender = dict_courses["gender"]
print(gender[0])

with open("//home//ratnesh//Automation//file.json") as f:
    data = json.load(f)
    print(type(data))
    employee = data["employees"]
    print(employee)
    emp1 = employee[0]
    print(emp1["id"])
    print(emp1["skills"])
    skill = emp1["skills"]
    print(skill[0])

    emp1_skill = data["employees"][0]["skills"][3]
    print(emp1_skill)

    for employee in data["employees"]:
        if employee["designation"] == "Python Developer":
            print(employee["skills"])
            for skill in employee["skills"]:
                if skill == "Python":
                    print(skill)




with open("//home//ratnesh//Automation//file2.json") as f2:
    data2 = json.load(f2)
    #print(data == data2)
    assert data == data2

