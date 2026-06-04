# negocio/motor_reglas_academicas.py
#
# Componente: MotorReglasAcademicas
# Capa: Negocio
# Responsabilidad: Valida qué materias puede cursar un estudiante según su historial,
#                  pre-requisitos y plan de estudios.
# Usado por: GestorMatriculas.


from datos.bd_academica import BDacademica


class MotorReglasAcademicas:
    """
    Motor que encapsula todas las reglas académicas institucionales.

    Centraliza la lógica de validación para que las reglas se definan en un solo
    lugar y cualquier cambio en el reglamento académico se aplique automáticamente
    en todo el sistema.

    Reglas implementadas (por implementar en el futuro):
        - Prerrequisitos: la materia A requiere haber aprobado B.
        - Correquisitos: las materias C y D deben cursarse simultáneamente.
        - Créditos máximos por semestre según promedio acumulado.
        - Restricciones por estado de matrícula financiera.
        - Cupos máximos por grupo.

    Depende de: BDacademica
    """

    def __init__(self, bd_academica: BDacademica):
        self._bd = bd_academica  # BDacademica

    def validar_elegibilidad_materia(self, id_estudiante: str,
                                     id_materia: str) -> dict:
        """
        Verifica si un estudiante puede matricularse en una materia específica.

        Parámetros:
            id_estudiante: Código del estudiante.
            id_materia:    Identificador de la materia a validar.

        Retorna:
            dict con {elegible: bool, motivo: str, prerrequisitos_faltantes: list}.

        Lógica pendiente:
            - Obtener el plan de estudios del programa del estudiante.
            - Verificar que cada prerrequisito de la materia esté aprobado en el historial.
            - Verificar que la materia no esté ya cursada y aprobada.
            - Verificar que el estudiante no supere el límite de créditos del semestre.
        """
        raise NotImplementedError("Por implementar: validar_elegibilidad_materia")

    def calcular_creditos_disponibles(self, id_estudiante: str) -> int:
        """
        Calcula cuántos créditos adicionales puede matricular el estudiante
        en el semestre actual, según su promedio acumulado y reglamento.

        Parámetros:
            id_estudiante: Código del estudiante.

        Retorna:
            Número entero con los créditos disponibles para matricular.

        Lógica pendiente:
            - Consultar el promedio acumulado del estudiante en BD.
            - Aplicar la tabla de créditos máximos según rango de promedio
              (ej. promedio >= 3.5 → hasta 22 créditos; promedio < 3.0 → hasta 16).
            - Restar los créditos ya matriculados en el período actual.
        """
        raise NotImplementedError("Por implementar: calcular_creditos_disponibles")

    def verificar_estado_financiero(self, id_estudiante: str) -> dict:
        """
        Verifica si el estudiante tiene habilitada la matrícula académica
        (debe haber completado o iniciado el pago de la matrícula financiera).

        Parámetros:
            id_estudiante: Código del estudiante.

        Retorna:
            dict con {habilitado: bool, estado_pago: str, deuda_pendiente: float}.

        Lógica pendiente:
            - Consultar el estado de pago del período actual en BD.
            - Retornar habilitado=True si el estado es 'pagado' o 'acuerdo_pago'.
            - Retornar habilitado=False si hay deudas de períodos anteriores sin acuerdo.
        """
        raise NotImplementedError("Por implementar: verificar_estado_financiero")

    def obtener_plan_estudios(self, id_programa: str) -> dict:
        """
        Retorna el plan de estudios vigente de un programa académico.

        Parámetros:
            id_programa: Identificador del programa.

        Retorna:
            dict con {programa, semestres: [{numero, materias: [{id, nombre, creditos,
                      prerrequisitos}]}]}.

        Lógica pendiente:
            - Consultar el plan de estudios activo (puede haber varios históricos).
            - Incluir la red de prerrequisitos para visualización del estudiante.
        """
        raise NotImplementedError("Por implementar: obtener_plan_estudios")
