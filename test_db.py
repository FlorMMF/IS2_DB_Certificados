from database_operations import (
    agregar_persona,
    agregar_evento,
    registrar_participacion,
    emitir_certificado,
    buscar_persona,
    buscar_evento,
    eliminar_certificado
)


print(agregar_persona("Adrian", "Adrianvo@gmail.com"))
print(agregar_evento("Hackathon 2025", "2025-10-01", "LCC"))
print(buscar_persona(1))
print(buscar_evento(1))
print(registrar_participacion(1, 1, "Asistente"))
print(emitir_certificado(1, "Asistencia", "PDF"))
print(eliminar_certificado(1))
