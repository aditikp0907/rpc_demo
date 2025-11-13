from xmlrpc.server import SimpleXMLRPCServer

def add(x, y): 
    return x + y

def multiply(x, y): 
    return x * y

server = SimpleXMLRPCServer(("0.0.0.0", 8000))
server.register_function(add)
server.register_function(multiply)

print("RPC Server running on port 8000...")
server.serve_forever()
