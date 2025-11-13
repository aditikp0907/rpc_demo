import time
import xmlrpc.client

# Retry until server is ready
time.sleep(2)

proxy = xmlrpc.client.ServerProxy("http://rpc_server:8000/")

print(proxy.add(5, 3))       # 8
print(proxy.multiply(4, 7))  # 28
