import httpx   # httpx is a library (a tool for sending the web reuest) importing the tool.
#TC_001#Negative_senario_history_api
def test_history_requires_userid():  # testing the history API end point so to get the history the ruired field is userid
    r = httpx.get("http://127.0.0.1:8000/history")  #This is the GEt requests in the URL and the response is storedin the r.    
    assert r.status_code == 422     # the reply's status must be 422, because userId is missing

#TC_002#postive_senario_hisotry_api
def test_history_with_userid_returns_200():
        r = httpx.get("http://127.0.0.1:8000/history", params = { "userId": "demo-student-001", "limit" : 5} )
        print(r.status_code)
        print (r.json())
        assert r.status_code == 200 

      