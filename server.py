import grpc
from concurrent import futures
import sistema_pb2
import sistema_pb2_grpc


# Simulación de base de datos
estudiantes = {
    "Valeria": {"promedio": 4.5, "grupo": "Grupo 1"},
    "Perez": {"promedio": 3.8, "grupo": "Grupo 2"}
}

evaluaciones = ["Quiz1", "Taller1"]


class SistemaService(sistema_pb2_grpc.SistemaServicer):

    def Notas(self, request, context):
        nombre = request.estudiante

        if nombre in estudiantes:
            promedio = estudiantes[nombre]["promedio"]
        else:
            promedio = 0

        return sistema_pb2.NotasResponse(promedio=promedio)

    def Grupo(self, request, context):
        apellido = request.apellido

        if apellido in estudiantes:
            grupo = estudiantes[apellido]["grupo"]
        else:
            grupo = "No encontrado"

        return sistema_pb2.GrupoResponse(grupo_trabajo=grupo)

    def Evaluaciones(self, request, context):
        return sistema_pb2.EvaluacionesResponse(
            evaluaciones=evaluaciones
        )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    sistema_pb2_grpc.add_SistemaServicer_to_server(
        SistemaService(), server
    )

    server.add_insecure_port("[::]:50051")
    server.start()

    print("Servidor corriendo en puerto 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()