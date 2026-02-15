import requests
import json
#base  url:
base_url="https://jsonplaceholder.typicode.com"
#auth_token
auth_token="token value"

def post_request(user_names):
    url=base_url +"/users"
    print("post url:"+url)
    headers={"Authorization":auth_token}
    user_ids=[]
    
    for name in user_names:
        data={
            "name":name,
            "job":"QA",
            "department":"IT"
        }
        response=requests.post(url,json=data,headers=headers)
        json_data=response.json()
        json_str=json.dumps(json_data,indent=4)
        print("json post request:", name,":",json_str)
        user_id=json_data.get("id")
        
        if user_id:
            user_ids.append(user_id)
        assert response.status_code==201
        assert "name" in json_data
        print("......post user succeed",name,"......\n")
        return user_ids
    #user name example as:
    user_names=["Sree shrestha","suvika manandhar"]
    user_ids=post_request(user_names)
    print("created user ids:",user_ids)