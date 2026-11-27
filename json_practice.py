import json

ticket = {
"employee":"Rahul",
"department":"HR",
"issue":"Password Reset"
}

print(
json.dumps(ticket,indent=4)
)
