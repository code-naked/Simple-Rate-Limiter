import time

requests = {}

def allow(ip):
    now = time.time()
    requests.setdefault(ip, [])
    # keep only requests in the last 1 seccond this part
    requests[ip] = [t for t in requests[ip] if now - t < 1]

    #allow max 5 requests per seccond
    if len(requests[ip]) <5:
        requests[ip].append(now)
        return True
    return False


#TESTING PART

for i in range(6):
    print(allow("1.1.1.1"))
    time.sleep(0.1)