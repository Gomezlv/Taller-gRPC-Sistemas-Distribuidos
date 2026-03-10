# USO:
- gRPC
- Python

PROTO: Define que operaciones remotas existen
Deinfe:
- qué métodos existen
- qué datos se envían
- qué datos se reciben

- A partir de este con el comando 'python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. sistema.proto' que genera:


### sistema_pb2.py

- clases de los mensajes

### sistema_pb2_grpc.py
Infraestructura RPC

- stub del cliente

- clases del cliente
- clases base del servidor

---
# Correrlo

python3 -m venv venv

source venv/bin/activate

pip install --upgrade pip

python -m pip install grpcio grpcio-tools