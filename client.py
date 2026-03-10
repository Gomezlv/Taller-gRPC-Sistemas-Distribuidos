import grpc
import sistema_pb2
import sistema_pb2_grpc


def run():

    channel = grpc.insecure_channel("localhost:50051")

    stub = sistema_pb2_grpc.SistemaStub(channel)

    # --- consultar notas ---
    request_notas = sistema_pb2.NotasRequest(estudiante="Valeria")
    response_notas = stub.Notas(request_notas)

    print("Promedio:", response_notas.promedio)

    # --- consultar grupo ---
    request_grupo = sistema_pb2.GrupoRequest(apellido="Perez")
    response_grupo = stub.Grupo(request_grupo)

    print("Grupo:", response_grupo.grupo_trabajo)

    # --- consultar evaluaciones ---
    request_eval = sistema_pb2.EvaluacionesRequest()
    response_eval = stub.Evaluaciones(request_eval)

    print("Evaluaciones realizadas:")

    for e in response_eval.evaluaciones:
        print("-", e)


if __name__ == "__main__":
    run()