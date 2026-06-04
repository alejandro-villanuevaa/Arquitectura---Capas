# main.py
#
# SIRU — Sistema de Información de Registro Universitario
# Universidad Pedagógica y Tecnológica de Colombia — Seccional Sogamoso
# Ingeniería de Software II, 2026
#
# Punto de entrada del proyecto esqueleto.
# Este archivo instancia todos los componentes y verifica que las dependencias
# entre capas están correctamente declaradas.
#
# ARQUITECTURA: Capas (Layered)
#   Presentación → Negocio → Datos
#                ↕
#           Infraestructura (transversal)
#                ↕
#           Integración (conectores externos)


# ─── Capa de Datos ───────────────────────────────────────────────────────────
from datos.bd_academica import BDacademica
from datos.bd_analitica import BDanalitica
from datos.almacen_documentos import AlmacenDocumentos

# ─── Capa de Infraestructura ──────────────────────────────────────────────────
from backend.infraestructura.control_acceso import ControlAcceso
from backend.infraestructura.sincronizacion_offline import SincronizacionOffline

# ─── Capa de Integración ──────────────────────────────────────────────────────
from backend.integracion.conector_pagos import ConectorPagos
from backend.integracion.conector_men import ConectorMEN

# ─── Capa de Negocio ─────────────────────────────────────────────────────────
from backend.negocio.motor_reglas_academicas import MotorReglasAcademicas
from backend.negocio.gestor_matriculas import GestorMatriculas
from backend.negocio.gestor_calificaciones import GestorCalificaciones
from backend.negocio.gestor_grados import GestorGrados
from backend.negocio.modulo_reportes import ModuloReportes

# ─── Capa de Presentación ─────────────────────────────────────────────────────
from backend.presentacion.portal_estudiante import PortalEstudiante
from backend.presentacion.portal_docente import PortalDocente
from backend.presentacion.panel_administrativo import PanelAdministrativo


def construir_sistema() -> dict:
    """
    Construye e inyecta todas las dependencias del sistema SIRU.

    Retorna un diccionario con los puntos de entrada de cada capa de presentación,
    listos para ser expuestos por el servidor web (Flask, FastAPI, etc.).

    En producción, los parámetros de configuración (cadenas de conexión, API keys)
    se leen desde variables de entorno o un archivo de configuración seguro.
    """

    # ── Capa de datos ──────────────────────────────────────────────────────
    bd_academica = BDacademica(
        cadena_conexion="postgresql://siru_user:***@localhost:5432/siru_academico"
        # NOTA: Servidor debe estar en territorio nacional (convenio MEN)
    )
    bd_analitica = BDanalitica(
        cadena_conexion="postgresql://siru_user:***@localhost:5432/siru_analitica"
    )
    almacen_documentos = AlmacenDocumentos(
        ruta_almacenamiento="/datos/siru/documentos_oficiales"
        # Almacenamiento en servidor nacional; backups diarios requeridos
    )

    # ── Capa de infraestructura ────────────────────────────────────────────
    control_acceso = ControlAcceso()
    sincronizacion = SincronizacionOffline(bd_academica=bd_academica)

    # ── Capa de integración ───────────────────────────────────────────────
    conector_pagos = ConectorPagos(
        url_api="https://pasarela.ejemplo.com/api/v2",
        api_key="***",  # Leer desde variable de entorno en producción
        timeout_segundos=30
    )
    conector_men = ConectorMEN(
        url_api_men="https://api.mineducacion.gov.co/snies/v1",
        credenciales={"certificado": "***", "institucion_id": "UPTC-SOG"}
    )

    # ── Capa de negocio ───────────────────────────────────────────────────
    motor_reglas = MotorReglasAcademicas(bd_academica=bd_academica)

    gestor_matriculas = GestorMatriculas(
        bd_academica=bd_academica,
        motor_reglas=motor_reglas,
        conector_pagos=conector_pagos
    )
    gestor_calificaciones = GestorCalificaciones(
        bd_academica=bd_academica,
        almacen_documentos=almacen_documentos
    )
    gestor_grados = GestorGrados(
        bd_academica=bd_academica,
        almacen_documentos=almacen_documentos,
        conector_men=conector_men
    )
    modulo_reportes = ModuloReportes(bd_analitica=bd_analitica)

    # ── Capa de presentación ──────────────────────────────────────────────
    portal_estudiante = PortalEstudiante(
        gestor_matriculas=gestor_matriculas,
        gestor_calificaciones=gestor_calificaciones,
        motor_reglas=motor_reglas,
        control_acceso=control_acceso,
        sincronizacion=sincronizacion
    )
    portal_docente = PortalDocente(
        gestor_calificaciones=gestor_calificaciones,
        bd_academica=bd_academica,
        control_acceso=control_acceso
    )
    panel_administrativo = PanelAdministrativo(
        gestor_matriculas=gestor_matriculas,
        gestor_grados=gestor_grados,
        modulo_reportes=modulo_reportes,
        control_acceso=control_acceso
    )

    return {
        "portal_estudiante": portal_estudiante,
        "portal_docente": portal_docente,
        "panel_administrativo": panel_administrativo,
    }


if __name__ == "__main__":
    print("=" * 60)
    print("  SIRU — Sistema de Información de Registro Universitario")
    print("  UPTC Sogamoso — Ingeniería de Software II, 2026")
    print("=" * 60)

    try:
        sistema = construir_sistema()
        print("\n✓ Todos los componentes instanciados correctamente.")
        print("\nComponentes de presentación listos:")
        for nombre, componente in sistema.items():
            print(f"  • {nombre}: {type(componente).__name__}")

        print("\nEsqueleto del proyecto compilado sin errores.")
        print("Las operaciones lanzarán NotImplementedError hasta ser implementadas.")
        print("\nEstructura de capas:")
        print("  [Presentación]  PortalEstudiante | PortalDocente | PanelAdministrativo")
        print("  [Negocio]       GestorMatriculas | GestorCalificaciones | GestorGrados")
        print("                  MotorReglasAcademicas | ModuloReportes")
        print("  [Integración]   ConectorPagos | ConectorMEN")
        print("  [Datos]         BDacademica | BDanalitica | AlmacenDocumentos")
        print("  [Infraestr.]    ControlAcceso | SincronizacionOffline")

    except Exception as e:
        print(f"\n✗ Error al construir el sistema: {e}")
        raise
