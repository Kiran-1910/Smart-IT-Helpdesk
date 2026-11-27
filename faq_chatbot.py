faq = {
"password":"Use password reset portal",
"wifi":"Reconnect WiFi",
"software":"Install approved software"
}

question = input()

for key in faq:
    if key in question.lower():
        print(faq[key])