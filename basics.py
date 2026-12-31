#Python Dictionary example
student = {
    "name": "Suraj",
    "skills": ["Python", "AI", "FastAPI"]
}

print(student["name"])
print(student["skills"])
print(student["skills"][0])
print(student["skills"][1])
print(student["skills"][2])

#Python Function with Parameters and Return Statement
def greeting(name):
    return f"Hey {name}, Good Evening"
print(greeting("Suraj"))


def introduce(student: dict) -> str:
    return f"{student['name']} knows {', '.join(student['skills'])}"
print(introduce(student))



import json
student = {"name": "Suraj", "age": 25}
text = json.dumps(student, indent=4)
print(text)
print(type(text))

print(student['city'])
#Python raises a KeyError because the "city" key is not present.

try:
    student['city']
except KeyError:
    print("The key 'city' does not excist in the dictionary.")   

     