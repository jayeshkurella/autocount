import requests
url = "https://1x4bchiv1a.execute-api.ap-south-1.amazonaws.com/dev/registration/postSignIn/"
r = requests.post(url,{
    "email": "abdulrashidalaskar@gmail.com",
    "password": "1234"
})
print(r.content)
print(r.status_code)