import json
data={
    "name":"dahiofb",
    "rollno":69,
    "cgpa":7.5,
    "phone":"795626462"
}
json_str=json.dumps(data,indent=4)
with open("sample.json","w") as file:
    file.write(json_str)