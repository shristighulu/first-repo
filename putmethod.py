import requests
import json
import random
import string

#base  url:
base_url="https://jsonplaceholder.typicode.com"
#auth_token
auth_token="token value"

#def the email function as:
def generate_random_email():
    domain="automation.com"
    email_length=5
    random_string=''.join(random.choice(string.ascii_lowercase)for _ in range(email_length))
    email=random_string +  "@"+domain
    return email


#put request
def put_request(user_id):
    url=base_url +f"/users/{user_id}"
    print("put url:"+url)
    headers={"Authorization":auth_token}
    data={
        "name":"Nabin",
        "email":generate_random_email(),
        "phone":"984130",
        "job":"QA"
    }
    response=requests.put(url,json=data,headers=headers)
    json_data=response.json()
    json_str=json.dumps(json_data,indent=4)
    print("json put request:",json_str)
    #user_id=json_data["id"]
    #print("user id===>",user_id)
    assert response.status_code==200
    #assert "name" in json_data
    return user_id
#call function
put_request(5)

