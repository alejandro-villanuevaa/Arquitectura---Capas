# datos/bd_academica.py
#
# Componente: BDacademica
# Capa: Datos
# Responsabilidad: Almacena y gestiona los datos académicos primarios del sistema
#                  (estudiantes, materias, grupos, calificaciones, matrículas).
# Restricción: Los datos deben residir en servidores dentro del territorio nacional
#              (convenio MEN).
# Usado por: Gestor de matrículas, Gestor de calificaciones, Motor de reglas académicas,
#            Módulo de sincronización offline.


class BDacademica:
    """
    Capa de acceso a datos académicos primarios.

    Centraliza todas las operaciones de lectura y escritura sobre la base de datos
    relacional principal. Ninguna otra capa accede directamente al motor de BD;
    toda consulta pasa por aquí.

    Depende de: ninguno (es la capa más interna del sistema)
    """

    def __init__(self, cadena_conexion: str):
        # Cadena de conexión al motor de base de datos (PostgreSQL recomendado)
        self._cadena_conexion = cadena_conexion
        self._conexion = None  # Se inicializa al llamar conectar()

    def conectar(self) -> bool:
        """
        Establece la conexión con el motor de base de datos.

        Retorna:
            True si la conexión fue exitosa, False en caso contrario.

        Lógica pendiente:
            - Usar el driver psycopg2 (PostgreSQL) o el configurado.
            - Verificar que el servidor sea nacional (validar hostname contra lista blanca MEN).
            - Establecer pool de conexiones para soportar concurrencia en período de matrícula.
        """
        raise NotImplementedError("Por implementar: conectar")

    def obtener_estudiante(self, id_estudiante: str) -> dict:
        """
        Recupera los datos básicos de un estudiante.

        Parámetros:
            id_estudiante: Código único del estudiante.

        Retorna:
            dict con {id, nombre, programa, semestre, sede, estado} o None si no existe.

        Lógica pendiente:
            - Ejecutar SELECT contra la tabla 'estudiantes'.
            - No retornar campos sensibles (salud, situación socioeconómica) en esta consulta
              base; esos campos solo los entrega obtener_historial_tutor().
        """
        raise NotImplementedError("Por implementar: obtener_estudiante")

    def obtener_materias_disponibles(self, id_estudiante: str, semestre: str) -> list:
        """
        Retorna las materias que un estudiante puede cursar en el semestre indicado,
        según su plan de estudios y prerrequisitos aprobados.

        Parámetros:
            id_estudiante: Código del estudiante.
            semestre:      Identificador del período académico (ej. '2026-2').

        Retorna:
            Lista de dicts, cada uno con {id_materia, nombre, creditos, grupos_disponibles}.

        Lógica pendiente:
            - JOIN entre plan_estudios, historial_academico y grupos_activos.
            - Filtrar materias cuyos prerrequisitos ya estén aprobados.
            - Filtrar por semestre activo y cupos disponibles.
        """
        raise NotImplementedError("Por implementar: obtener_materias_disponibles")

    def registrar_matricula(self, id_estudiante: str, id_grupo: str,
                            id_periodo: str) -> dict:
        """
        Registra la matrícula de un estudiante en un grupo específico.

        Parámetros:
            id_estudiante: Código del estudiante.
            id_grupo:      Identificador del grupo-materia.
            id_periodo:    Identificador del período académico.

        Retorna:
            dict con {exito, id_matricula, mensaje}.

        Lógica pendiente:
            - Insertar en la tabla 'matriculas' con transacción atómica.
            - Decrementar el cupo disponible del grupo (operación atómica con SELECT FOR UPDATE
              para evitar condiciones de carrera durante pico de matrícula).
            - Registrar timestamp y sede desde donde se realizó la matrícula.
        """
        raise NotImplementedError("Por implementar: registrar_matricula")

    def obtener_calificaciones(self, id_estudiante: str, semestre: str) -> list:
        """
        Recupera las calificaciones de un estudiante para un semestre.

        Parámetros:
            id_estudiante: Código del estudiante.
            semestre:      Identificador del período académico.

        Retorna:
            Lista de dicts con {materia, nota_definitiva, estado, fecha_registro}.

        Lógica pendiente:
            - SELECT desde 'calificaciones' filtrando por estudiante y período.
            - Incluir estado: 'pendiente', 'registrada', 'apelada', 'cerrada'.
        """
        raise NotImplementedError("Por implementar: obtener_calificaciones")

    def guardar_calificacion(self, id_docente: str, id_estudiante: str,
                             id_materia: str, nota: float,
                             id_periodo: str) -> dict:
        """
        Registra o actualiza la calificación de un estudiante en una materia.

        Parámetros:
            id_docente:    Código del docente que registra la nota.
            id_estudiante: Código del estudiante.
            id_materia:    Identificador de la materia.
            nota:          Calificación numérica (0.0 a 5.0).
            id_periodo:    Identificador del período académico.

        Retorna:
            dict con {exito, timestamp_registro, plazo_vencimiento}.

        Lógica pendiente:
            - Verificar que el período de registro de notas esté abierto (consultar calendario).
            - INSERT o UPDATE en tabla 'calificaciones'.
            - Registrar auditoría: quién registró, cuándo, desde qué IP/sede.
        """
        raise NotImplementedError("Por implementar: guardar_calificacion")

    def obtener_historial_tutor(self, id_tutor: str, id_estudiante: str) -> dict:
        """
        Retorna el historial académico COMPLETO de un tutorado, incluyendo
        datos sensibles. Solo accesible por docentes tutores asignados.

        Parámetros:
            id_tutor:      Código del docente tutor (debe estar asignado al estudiante).
            id_estudiante: Código del estudiante tutorado.

        Retorna:
            dict con {academico, bienestar_salud, situacion_socioeconomica, alertas_desercion}.
            None si el tutor no está asignado a ese estudiante.

        Lógica pendiente:
            - Verificar la asignación tutor-tutorado antes de retornar datos sensibles.
            - Registrar el acceso en auditoría (obligatorio por normativa de privacidad).
            - Cifrar los campos sensibles en tránsito.
        """
        raise NotImplementedError("Por implementar: obtener_historial_tutor")
