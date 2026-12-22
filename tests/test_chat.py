import httpx
import pytest
BASE = "http://127.0.0.1:8000"    # resualble value
USER = "demo-student-001"         # resualble value

#TC_003_Negative_senario_chat_api
def test_chat_requires_userid():
    r = httpx.post(f"{BASE}/chat", json ={ "userId": USER, "query": "What is phising?"})   #chatendpoint URL f allows to drop the variable inside the string 
    assert r. status_code == 200
    body = r.json()
    assert body  ["assistantMessage"]["text"]   # verifies the response bpdy contians the text and its not empty

#TC_004 negative_scenario_chat_empty_query
def test_chat_empty_query_returns_400():
    r = httpx.post (f"{BASE}/chat", json = {"userId": USER, "query": ""})
    assert r.status_code == 400
    assert r.json()["detail"]["code"] == "ERR_BAD_REQUEST"


#TC_005 negative_scenario_chat_missing_query

def test_chat_missing_query_returns_422():
    r = httpx.post(f"{BASE}/chat", json = {"userId": USER} )    
    assert r.status_code == 422

#TC_006 BUG-001  whitespace-only userId should be rejected but is accepted

@pytest.mark.xfail(reason = "BUG-001: whitespace -only userId returns 200; should be 400")

def test_chat_whitespace_userid_should_be_rejected():
    r = httpx.post(f"{BASE}/chat", json = {"userId": " " , "query": "What is phishing?" } )
    assert r.status_code == 400
    
    