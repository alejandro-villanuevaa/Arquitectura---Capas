# negocio/gestor_calificaciones.py
#
# Componente: GestorCalificaciones
# Capa: Negocio
# Responsabilidad: Gestiona el registro de notas dentro de los plazos del calendario;
#                  genera actas de notas con firma digital.
# Usado por: Docente, Registro académico.


from datos.bd_academica import BDacademica
from datos.almacen_documentos import AlmacenDocumentos


class GestorCalificaciones:
    """
    Gestiona el ciclo completo de registro y cierre de calificaciones.

    Las actas generadas tienen valor legal; su generación incluye firma digital
    y queda registrada en el AlmacenDocumentos con hash de integridad.

    El diseño de la interfaz para docentes debe ser simple: Registro de notas es
    la funcionalidad que más resistencia genera entre docentes de mayor antigüedad.

    Depende de: BDacademica, AlmacenDocumentos
    """

    def __init__(self, bd_academica: BDacademica,
                 almacen_documentos: AlmacenDocumentos):
        self._bd = bd_academica                    # BDacademica
        self._almacen = almacen_documentos         # AlmacenDocumentos

    def registrar_nota(self, id_docente: str, id_estudiante: str,
                       id_materia: str, nota: float) -> dict:
        """
        Registra la calificación de un estudiante en una materia.

        Parámetros:
            id_docente:    Código del docente (debe estar asignado a la materia).
            id_estudiante: Código del estudiante (debe estar matriculado en la materia).
            id_materia:    Identificador de la materia.
            nota:          Calificación numérica entre 0.0 y 5.0.

        Retorna:
            dict con {exito: bool, mensaje: str, plazo_modificacion_hasta: str}.

        Lógica pendiente:
            - Verificar que el período de registro de notas esté abierto (consultar calendario).
            - Verificar que el docente esté asignado a esa materia.
            - Verificar que la nota esté en rango válido (0.0 - 5.0).
            - Guardar en BDacademica con registro de auditoría (quién, cuándo, desde dónde).
            - Si la nota ya existía: registrarla como modificación (no sobrescribir el historial).
        """
        raise NotImplementedError("Por implementar: registrar_nota")

    def consultar_listado_grupo(self, id_docente: str, id_grupo: str) -> list:
        """
        Retorna el listado de estudiantes de un grupo con su estado de calificación.

        Parámetros:
            id_docente: Código del docente (debe estar asignado al grupo).
            id_grupo:   Identificador del grupo.

        Retorna:
            Lista de dicts con {id_estudiante, nombre, nota_actual, estado_nota}.
            Estado puede ser: 'sin_registrar', 'registrada', 'cerrada'.

        Lógica pendiente:
            - Verificar que el docente sea el asignado al grupo.
            - Consultar BDacademica y combinar lista de matriculados con notas registradas.
            - Ordenar alfabéticamente por apellido.
        """
        raise NotImplementedError("Por implementar: consultar_listado_grupo")

    def reportar_inasistencia(self, id_docente: str, id_grupo: str,
                              fecha: str, estudiantes_ausentes: list) -> dict:
        """
        Registra las inasistencias de una sesión de clase.

        Parámetros:
            id_docente:          Código del docente.
            id_grupo:            Identificador del grupo.
            fecha:               Fecha de la sesión (ISO 8601).
            estudiantes_ausentes: Lista de id_estudiante que estuvieron ausentes.

        Retorna:
            dict con {registradas: int, estudiantes_con_riesgo_perdida: list}.

        Lógica pendiente:
            - Verificar que la fecha corresponda a una sesión programada del grupo.
            - Registrar las inasistencias en BD.
            - Para cada ausente: calcular el porcentaje de inasistencias acumuladas.
            - Si un estudiante supera el 20% de inasistencias: incluirlo en estudiantes_con_riesgo
              y alertar al docente tutor asignado.
        """
        raise NotImplementedError("Por implementar: reportar_inasistencia")

    def generar_acta_notas(self, id_docente: str, id_grupo: str) -> dict:
        """
        Genera el acta oficial de notas de un grupo con firma digital.
        El acta tiene valor legal una vez firmada; no puede modificarse.

        Parámetros:
            id_docente: Código del docente que firma el acta.
            id_grupo:   Identificador del grupo.

        Retorna:
            dict con {id_documento, hash_integridad, url_descarga, timestamp_firma}.

        Lógica pendiente:
            - Verificar que todas las notas del grupo estén registradas (0 notas pendientes).
            - Generar el PDF del acta con el formato institucional oficial.
            - Aplicar firma digital del docente (certificado institucional).
            - Guardar en AlmacenDocumentos con metadatos completos.
            - Marcar las calificaciones del grupo como 'cerradas' en BD (no modificables).
        """
        raise NotImplementedError("Por implementar: generar_acta_notas")

    def consultar_calificaciones_estudiante(self, id_estudiante: str,
                                             semestre: str) -> list:
        """
        Retorna las calificaciones de un estudiante para un semestre específico.
        Esta operación es llamada desde el Portal web/PWA del estudiante.

        Parámetros:
            id_estudiante: Código del estudiante.
            semestre:      Identificador del período académico.

        Retorna:
            Lista de dicts con {materia, creditos, nota, estado, docente}.
            Solo retorna notas ya registradas; las pendientes no se muestran.

        Lógica pendiente:
            - Consultar BDacademica filtrando por estudiante y semestre.
            - Solo retornar notas en estado 'registrada' o 'cerrada' (no 'sin_registrar').
            - Calcular el promedio semestral al final de la lista.
        """
        raise NotImplementedError("Por implementar: consultar_calificaciones_estudiante")
