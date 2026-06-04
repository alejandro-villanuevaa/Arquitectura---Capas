# datos/almacen_documentos.py
#
# Componente: AlmacenDocumentos
# Capa: Datos
# Responsabilidad: Gestiona el almacenamiento y recuperación de documentos oficiales
#                  (actas de notas, diplomas PDF) con trazabilidad de cada emisión.
# Usado por: Gestor de calificaciones, Gestor de grados.


class AlmacenDocumentos:
    """
    Repositorio de documentos con efectos jurídicos.

    Cada documento almacenado queda registrado con su hash SHA-256 para garantizar
    integridad. Los diplomas y actas no se pueden modificar una vez firmados digitalmente;
    solo se pueden anular y reemplazar por un nuevo documento con trazabilidad completa.

    Depende de: ninguno
    """

    def __init__(self, ruta_almacenamiento: str):
        # Ruta al sistema de archivos donde se guardan los documentos
        # Debe apuntar a almacenamiento en servidores nacionales (convenio MEN)
        self._ruta = ruta_almacenamiento

    def guardar_documento(self, tipo: str, contenido_bytes: bytes,
                          metadatos: dict) -> dict:
        """
        Persiste un documento oficial en el almacenamiento.

        Parámetros:
            tipo:           Tipo de documento ('acta_notas', 'diploma', 'certificado').
            contenido_bytes: Contenido del documento en bytes (PDF generado).
            metadatos:       dict con {id_relacionado, generado_por, semestre, timestamp}.

        Retorna:
            dict con {id_documento, hash_sha256, ruta_almacenamiento, timestamp}.

        Lógica pendiente:
            - Calcular hash SHA-256 del contenido para garantizar integridad.
            - Guardar el archivo en la ruta configurada con nombre único.
            - Registrar en la tabla 'documentos_oficiales' con hash y metadatos.
            - Para diplomas: registrar también en el registro de graduados.
        """
        raise NotImplementedError("Por implementar: guardar_documento")

    def recuperar_documento(self, id_documento: str) -> dict:
        """
        Recupera un documento almacenado verificando su integridad.

        Parámetros:
            id_documento: Identificador único del documento.

        Retorna:
            dict con {contenido_bytes, metadatos, integridad_verificada}.
            None si el documento no existe.

        Lógica pendiente:
            - Localizar el archivo en el almacenamiento.
            - Recalcular el hash SHA-256 y comparar con el almacenado.
            - Si el hash no coincide: marcar como 'comprometido' y alertar a sistemas.
            - Registrar el acceso en auditoría.
        """
        raise NotImplementedError("Por implementar: recuperar_documento")

    def listar_documentos(self, filtros: dict) -> list:
        """
        Lista documentos según criterios de filtrado.

        Parámetros:
            filtros: dict con campos opcionales {tipo, id_relacionado, semestre,
                     desde_fecha, hasta_fecha}.

        Retorna:
            Lista de dicts con {id_documento, tipo, timestamp, metadatos_basicos}.
            Sin incluir el contenido binario (usar recuperar_documento para eso).

        Lógica pendiente:
            - Consultar tabla 'documentos_oficiales' con los filtros indicados.
            - Ordenar por timestamp descendente.
        """
        raise NotImplementedError("Por implementar: listar_documentos")

    def anular_documento(self, id_documento: str, motivo: str,
                         autorizado_por: str) -> dict:
        """
        Anula un documento oficial (no lo elimina; lo marca como inválido).
        Solo disponible para documentos con errores documentados.

        Parámetros:
            id_documento:  Identificador del documento a anular.
            motivo:        Descripción del motivo de anulación.
            autorizado_por: Código del funcionario de Registro Académico que autoriza.

        Retorna:
            dict con {exito, id_documento_anulado, timestamp_anulacion}.

        Lógica pendiente:
            - Marcar el documento como 'anulado' en BD (NUNCA eliminar físicamente).
            - Registrar motivo y responsable en auditoría.
            - Generar notificación interna al área de Registro Académico.
        """
        raise NotImplementedError("Por implementar: anular_documento")
