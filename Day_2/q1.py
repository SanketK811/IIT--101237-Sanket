import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"

response=requests.get(url)

if response.status_code==200:

    posts=response.json()

    with open("posts.json","w") as f:
        json.dump(posts,f,indent=4)

        print("posts fetched successfully ")
        print("data saved in posts.json ")

else:
    print("error")


