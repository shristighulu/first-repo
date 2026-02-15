import requests
import json
import random
import string
#base  url:
base_url="https://jsonplaceholder.typicode.com"
#auth_token
auth_token="token value"

def generate_random_email():
    domain="automation.com"
    email_length=5
    random_string=''.join(random.choice(string.ascii_lowercase)for _ in range(email_length))
    email=random_string +  "@"+domain
    return email
 
#post request:
def post_request():
    url=base_url +"/users"
    print("post url:"+url)
    headers={"Authorization":auth_token}
    data={
         "name":"QA automation",
         "email":generate_random_email(),
         "job":"QA"
    }
    response=requests.post(url,json=data,headers=headers)
    json_data=response.json()
    json_str=json.dumps(json_data,indent=4)
    print("json post request:",json_str)
    user_id=json_data["id"]
    print("user id===>",user_id)
    assert response.status_code==201
    assert "name" in json_data
    return user_id\
        
#call function for multiple times
for _ in range(10):
    user_id=post_request()

