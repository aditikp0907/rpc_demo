# ✅ **STEP 1 — Paste this README.md into your folder**

Create a new file **README.md** inside your `rpc_demo` folder and paste the content below.

---

# 📌 **README.md (Practical 2 — XML-RPC Math Operations)**

# Remote Procedure Call (RPC) using XML-RPC in Python (Docker Based)

This project demonstrates a simple **Remote Procedure Call (RPC)** system using Python’s built-in `xmlrpc.server` and `xmlrpc.client` modules.

It includes:

* RPC server exposing math functions
* RPC client calling those functions remotely
* Dockerized environment
* Docker Compose for multi-container setup

---

## 🚀 Features

### ✔ `add(x, y)`

Returns the sum of two numbers.

### ✔ `multiply(x, y)`

Returns the product of two numbers.

### ✔ XML-RPC

Uses Python’s built-in XML-RPC protocol (no external libraries).

### ✔ Docker

Server and client run in separate containers.

---

## 📂 Project Structure

```
rpc_demo/
│-- rpc_server.py
│-- rpc_client.py
│-- Dockerfile
│-- docker-compose.yml
│-- README.md
```

---

## 🖥️ RPC Server (`rpc_server.py`)

```python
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
```

---

## 🖥️ RPC Client (`rpc_client.py`)

```python
import time
import xmlrpc.client

time.sleep(2)  # wait for server

proxy = xmlrpc.client.ServerProxy("http://rpc_server:8000/")

print(proxy.add(5, 3))       # 8
print(proxy.multiply(4, 7))  # 28
```

---

## 🐳 Docker Setup

### Dockerfile

```dockerfile
FROM python:3.10

WORKDIR /app
COPY . /app
```

### docker-compose.yml

```yaml
services:
  rpc_server:
    build: .
    command: python rpc_server.py
    ports:
      - "8000:8000"
    volumes:
      - .:/app
    working_dir: /app

  rpc_client:
    build: .
    command: python rpc_client.py
    depends_on:
      - rpc_server
    volumes:
      - .:/app
    working_dir: /app
```

---

## ▶️ Running the Project

Run both server and client using:

```
docker compose up --build
```

### Expected Output

```
8
28
```

---

## 📌 Author

**Aditi (aditikp0907)**
GitHub: [https://github.com/aditikp0907](https://github.com/aditikp0907)


