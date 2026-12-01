with open('auth_logs.txt', 'r') as f:
    logs = f.read()

# splits the list to be ip vs status
parts = logs.split()
# 01, 23, 45, 67, 89; never repeating.
x = []
IPs = parts[::2]
Status = parts[1::2]
Failed_IPs = []
SUSFailed = []
my_dict = dict(zip(IPs, Status))

for ip, status in zip(IPs, Status):
    if status == "FAILED":
        Failed_IPs.append(ip)



counts = {}
for ip, status in zip(IPs, Status):
    if status == "FAILED":
        if ip in counts:
            counts[ip] += 1
        else:
            counts[ip] = 1

for ip, count in counts.items():
    if count > 3:
        SUSFailed.append(ip)

FailedList = [f"IP: {ip} -- FAILED-COUNT : {count}" for ip, count in counts.items()]

print("========== SECURITY REPORT ==========")
print("\n".join(FailedList))
print("\n============== SUSPICIOUS IPS ==============")
for ip, count in counts.items():
    if count > 3:
        print(f"IP: {ip} -- FAILED-ATTEMPTS : {count}")
print("===========================================")
