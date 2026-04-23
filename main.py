# main.py — Sistema Experto Forense Completo
# Integra las 4 fases y todos sus módulos.

from pathlib import Path
import importlib
import sys


def _configurar_rutas_importacion():
    """Permite ejecutar el proyecto desde la carpeta raíz sin errores de importación."""
    raiz = Path(__file__).resolve().parent
    subdirectorios = [
        "01-adquisicion-conocimiento",
        "02-representacion-conocimiento",
        "03-tratamiento-conocimiento",
        "04-utilizacion-conocimiento",
    ]
    for subdirectorio in subdirectorios:
        ruta = str(raiz / subdirectorio)
        if ruta not in sys.path:
            sys.path.insert(0, ruta)


_configurar_rutas_importacion()

ExpertoForense = importlib.import_module("experto").ExpertoForense
SensorForense = importlib.import_module("sensores").SensorForense
BaseDatosForense = importlib.import_module("sensores").BaseDatosForense
ModuloAdquisicion = importlib.import_module("modulo_adquisicion").ModuloAdquisicion
BaseConocimiento = importlib.import_module("base_conocimiento").BaseConocimiento
BaseHechos = importlib.import_module("base_hechos").BaseHechos
MotorInferencia = importlib.import_module("motor_inferencia").MotorInferencia
ModuloExplicaciones = importlib.import_module("modulo_explicaciones").ModuloExplicaciones
InterfazUsuario = importlib.import_module("interfaz_usuario").InterfazUsuario


def construir_base_conocimiento():
    """Fase 1+2: Adquirir y representar el conocimiento."""
    print("\n📥 FASE 1: Adquisición del Conocimiento")
    print("─" * 45)

    # Experto aporta reglas
    experto = ExpertoForense("Lic. Vega", "Criminalistica")
    experto.aportar_regla(
        [("residuo_polvora", "==", True), ("acceso_arma", "==", True),
         ("coartada_solida", "==", False)],
        "Sospechoso Principal: Alex Rivas", certeza=0.97
    )
    experto.aportar_regla(
        [("huellas_escena", "==", True), ("coartada_solida", "==", False)],
        "Coincidencia Forense: Bruno Salas", certeza=0.93
    )
    experto.aportar_regla(
        [("camara_cerca", "==", True), ("ventana_horaria", "==", "22:00-23:00")],
        "Presencia en Escena: Carla Mendez", certeza=0.91
    )
    experto.aportar_regla(
        [("movil_economico", "==", True), ("deuda_victima", "==", True)],
        "Motivo Economico Confirmado", certeza=0.89
    )
    experto.aportar_regla(
        [("residuo_polvora", "==", True), ("huellas_escena", "==", True),
         ("coartada_solida", "==", False)],
        "Alta Probabilidad de Participacion Directa", certeza=0.99
    )

    # Módulo de adquisición valida e integra
    print("\n🔍 Módulo de Adquisición validando reglas...")
    bc_lista = []
    modulo_adq = ModuloAdquisicion(bc_lista)
    for regla in experto.reglas_conocidas:
        modulo_adq.integrar_regla(regla)

    # Construir Base de Conocimiento oficial
    print("\n🧠 FASE 2: Representación del Conocimiento")
    print("─" * 45)
    bc = BaseConocimiento("Investigacion Forense")
    for regla in bc_lista:
        bc.reglas.append(regla)
    print(f"  Base de Conocimiento: {len(bc.reglas)} reglas cargadas.")

    return bc


def adquirir_datos_caso(caso_id):
    """Fase 1: Recopilar datos del caso actual."""
    sensor = SensorForense(caso_id, modo_demo=True)
    bd = BaseDatosForense()

    evidencias = sensor.leer_evidencias()
    historial = bd.obtener_historial(caso_id)

    # Hechos adicionales del caso
    hechos_extra = {
        "ventana_horaria": "22:00-23:00",
        "movil_economico": True,
        "deuda_victima": True,
    }
    return {**evidencias, **hechos_extra, **(historial or {})}


def main():
    print("╔══════════════════════════════════════════════╗")
    print("║   SISTEMA EXPERTO FORENSE — Arranque         ║")
    print("╚══════════════════════════════════════════════╝")

    # ── FASE 1 + 2: Adquisición y Representación ──
    bc = construir_base_conocimiento()

    # ── FASE 1: Recopilar datos del caso ──
    print("\n📡 Adquiriendo datos del caso P001...")
    datos_caso = adquirir_datos_caso("P001")

    # ── FASE 2: Base de Hechos ──
    bh = BaseHechos("CASO-2024-001")
    print("\n📋 FASE 2: Cargando Base de Hechos...")
    for k, v in datos_caso.items():
        if isinstance(v, (int, float, str, bool)):
            bh.agregar_hecho(k, v, "sistema")

    # ── FASE 3: Tratamiento del Conocimiento ──
    print("\n⚙️  FASE 3: Tratamiento del Conocimiento")
    print("─" * 45)
    motor = MotorInferencia(bc, bh)
    motor.inferir()

    exp = ModuloExplicaciones(motor, bc)
    exp.que_para_que_como()
    exp.resumen_para_usuario()

    # ── FASE 4: Utilización del Conocimiento ──
    print("\n🖥️  FASE 4: Utilización del Conocimiento")
    print("─" * 45)
    ui = InterfazUsuario(motor, exp)
    ui.mostrar_resultados()
    ui.menu_explicaciones()

    # Explicación detallada
    top = sorted(motor.conclusiones, key=lambda x: x["certeza"], reverse=True)
    if top:
        exp.por_que(top[0]["conclusion"])
    exp.como_funcione()

    # Limpieza de memoria de trabajo
    bh.limpiar()
    print("\n✓ Sesión finalizada correctamente.\n")


if __name__ == "__main__":
    main()