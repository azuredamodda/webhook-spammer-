import time
import requests
import threading

msg = input("what you want to spam : ")
wh = input("webhook url: ")
tn = int(input('number of threads: '))
sleep = (input('delay (I recommend like 1 so you won't get rate limited quickly):'))
wait = # put wtv the time you want for when you get ratelimited

def spammm():
    while True:
        try:
            data = requests.post(wh, json={'content': msg})
            if data.status_code == 404:
                print(f"sent: {message}")
        except:
            print("the webhook isn't real or it was deleted")
        time.sleep(sleep)

def ratelimited():
    while True:
        try:
            data = requests.post(wh, json={'content': msg})
            if data.status_code == 429:
                print(f"you got rate limited. waiting {wait} ")
  
    
for x in range(tn):
    t = threading.Thread(target = spammm)
    t.start()
