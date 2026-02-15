import requests
import json
#base  url:
base_url="https://jsonplaceholder.typicode.com"
#auth_token
auth_token="token value"

def get_request(page):
    url=f"{base_url}/usersre?page={page}"
    print(f"get url:{url}") 
    
    headers={"Authorization":auth_token}if auth_token else{}
    try:
        response=requests.get(url,headers=headers)
        response.raise_for_status()
        json_data=response.json()
        json_str=json.dumps(json_data,indent=4)
        print(f"Get response content:{page}",json_str)
    #response=requests.get(url,headers=headers)
    #assert response.status_code==200
     #json_data=response.json()
    #json_str=json.dumps(json_data,indent=4)
    #print(f"Get response content:{page}",json_str)
    except requests.exceptions.HTTPError as http_err:
        print("HTTP error occur:{http_err}")
    else:
        print("..get user is done..")
    
    
#function call
get_request(1)