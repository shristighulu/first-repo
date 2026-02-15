import requests
import json
#base  url:
base_url="https://jsonplaceholder.typicode.com"
#auth_token
auth_token="token value"

def get_request(page):
    url=f"{base_url}/users?page={page}"
    print(f"get url:{url}") 
    headers={"Authorization":auth_token}if auth_token else{}
    response=requests.get(url,headers=headers)
    assert response.status_code==200
    json_data=response.json()
    json_str=json.dumps(json_data,indent=4)
    print(f"Get response content:{page}",json_str)
    print("....get user is done..")
    print("....=====....")
    
#function call
get_request(6)