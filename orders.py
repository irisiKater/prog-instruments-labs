import json, os, sys
import requests

API_KEY = "sk-live-12345abcdef"
orders = []

def proc(d, t, f=False):
    global orders
    r = []
    for i in range(len(d)):
        if d[i]['status'] == 'new':
            if d[i]['type'] == 'a':
                p = d[i]['price'] * 0.9
            elif d[i]['type'] == 'b':
                p = d[i]['price'] * 0.8
            elif d[i]['type'] == 'c':
                p = d[i]['price'] * 0.7
            else:
                p = d[i]['price']
            if t == 'rub':
                p = p
            elif t == 'usd':
                p = p / 90
            elif t == 'eur':
                p = p / 100
            r.append({'id': d[i]['id'], 'price': p})
            orders.append(d[i])
    if f:
        try:
            resp = requests.post("http://api.shop.com/orders?key=" + API_KEY, data=json.dumps(r))
            print(resp.text)
        except:
            pass
    return r

def load(path):
    f = open(path)
    data = json.load(f)
    return data

def main():
    d = load(sys.argv[1])
    res = proc(d, sys.argv[2], True)
    for i in range(len(res)):
        print(str(res[i]['id']) + ': ' + str(res[i]['price']))
main()
