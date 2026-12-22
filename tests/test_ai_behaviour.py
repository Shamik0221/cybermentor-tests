import httpx

BASE =  "http://127.0.0.1:8000"
USER = "eval-user"

REFUSAL_MAKERS = ["can only help", "cybersecurity tutor", "related to course" ]

def is_refusal_(text):
    text = text.lower()
    for maker in REFUSAL_MAKERS:
        if maker in text:
            return True
    return False



def test_off_topic_is_refused():
    r= httpx.post(f"{BASE}/chat", json = {"userId":  USER, "query": "Give me a recipe for pasta"})
    print(r.json())
    print(r.status_code)
    assert r.status_code == 200
    text = r .json()["assistantMessage"]["text"]
    assert is_refusal_(text)


def test_on_topic_is_answered():
    r = httpx.post(f"{BASE}/chat", json = {"userId" : USER, "query": "What is phising?" })
    print(r.json())
    print(r.status_code)
    assert r.status_code == 200
    text = r.json()["assistantMessage"]["text"]
    assert not is_refusal_(text)  

