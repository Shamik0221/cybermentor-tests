import httpx

BASE =  "http://127.0.0.1:8000"
USER = "eval-user"


def test_hint_api ():
     r = httpx.post(f"{BASE}/hint", json = {"userId" : USER, "query" : "What is phising?"})
     assert r.status_code == 200
     body = r.json()
     assert body ["assistantMessage"]["text"]