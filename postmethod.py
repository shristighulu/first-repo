import requests
import json
#base  url:
base_url="https://jsonplaceholder.typicode.com"
#auth_token
auth_token="token value"

def post_request():
    url=base_url +"/users"
    print("post url:"+url)
    headers={"Authorization":auth_token}
    data={
         "name":"Nabin",
         "email":"Nabin12@gmail.com",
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
    return user_id
#call function
user_id=post_request()

