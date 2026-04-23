# 04-utilizacion-conocimiento/interfaz_usuario.py
# Interfaz de consola del sistema experto forense

class InterfazUsuario:
    """
    Gestiona la interaccion entre el sistema experto y el investigador/usuario.
    En una aplicación real sería una UI web o de escritorio;
    aquí implementamos la versión de consola.
    """
    def __init__(self, motor, explicaciones):
        self.motor = motor
        self.exp = explicaciones
        self.sesion_activa = False

    def mostrar_bienvenida(self):
        print("\n" + "═" * 50)
        print("   SISTEMA EXPERTO DE INVESTIGACION FORENSE")
        print("   Version 1.0 - Dominio: Criminalistica")
        print("═" * 50)
        print("  Ingrese evidencias del caso para obtener")
        print("  hipotesis de sospechosos asistidas por reglas.")
        print("─" * 50)

    def solicitar_datos_paciente(self):
        """Recopila datos basicos del caso."""
        print("\n[1/3] DATOS DEL CASO")
        datos = {}

        # En producción usarías input(); aquí simulamos
        campos = [
            ("expediente", "Expediente", "CASO-FORENSE-014"),
            ("victima", "Victima", "Ricardo Nieto"),
            ("escena", "Escena", "Bodega 7"),
        ]
        for key, etiqueta, valor_demo in campos:
            print(f"  {etiqueta}: {valor_demo}  [demo]")
            datos[key] = valor_demo

        return datos

    def solicitar_evidencias(self):
        """Recopila evidencias via teclado o sensores."""
        print("\n[2/3] EVIDENCIAS FISICAS")
        evidencias = {
            "residuo_polvora": True,
            "huellas_escena": True,
            "coartada_solida": False,
            "acceso_arma": True,
            "camara_cerca": True,
        }
        for k, v in evidencias.items():
            print(f"  {k:28s}: {v}  [demo]")

        print("\n[3/3] CONTEXTO DEL HECHO")
        contexto = {
            "ventana_horaria": "22:00-23:00",
            "movil_economico": True,
            "deuda_victima": True,
        }
        for k, v in contexto.items():
            print(f"  {k:28s}: {v}  [demo]")

        return {**evidencias, **contexto}

    def mostrar_resultados(self):
        """Presenta los resultados del motor de inferencia al usuario."""
        conclusiones = self.motor.conclusiones

        print("\n" + "═" * 50)
        print("   RESULTADOS DEL ANÁLISIS")
        print("═" * 50)

        if not conclusiones:
            print("  ⚠ No fue posible establecer una hipotesis clara.")
            print("  Por favor proporcione mas evidencias al sistema.")
            return

        top = sorted(conclusiones, key=lambda x: x["certeza"], reverse=True)

        for i, c in enumerate(top[:3], 1):
            pct = int(c["certeza"] * 100)
            barra = "█" * (pct // 5) + "░" * (20 - pct // 5)
            prioridad = "🔴 ALTA" if pct >= 90 else "🟡 MEDIA" if pct >= 75 else "🟢 BAJA"
            print(f"\n  {i}. {c['conclusion']}")
            print(f"     [{barra}] {pct}%  {prioridad}")

        print("\n" + "─" * 50)

    def menu_explicaciones(self):
        """Menu de opciones de explicacion para el investigador."""
        opciones = [
            "1. Ver explicacion de la hipotesis principal",
            "2. Ver todas las reglas evaluadas",
            "3. Iniciar nuevo analisis",
            "4. Salir",
        ]
        print("\n¿Desea más información?")
        for op in opciones:
            print(f"  {op}")

        # Simulamos selección 1
        print("\n  Selección: 1")
        top = sorted(self.motor.conclusiones, key=lambda x: x["certeza"], reverse=True)
        if top:
            self.exp.por_que(top[0]["conclusion"])

    def ejecutar(self):
        """Flujo completo de una consulta."""
        self.mostrar_bienvenida()
        self.solicitar_datos_paciente()
        evidencias = self.solicitar_evidencias()

        # Cargar hechos en la Base de Hechos
        for k, v in evidencias.items():
            self.motor.bh.agregar_hecho(k, v, "interfaz")

        self.motor.inferir()
        self.mostrar_resultados()
        self.menu_explicaciones()


# ── Demo ──────────────────────────────────────────
if __name__ == "__main__":
    from pathlib import Path
    import sys

    raiz = Path(__file__).resolve().parents[1]
    for subdirectorio in [
        "02-representacion-conocimiento",
        "03-tratamiento-conocimiento",
        "04-utilizacion-conocimiento",
    ]:
        ruta = str(raiz / subdirectorio)
        if ruta not in sys.path:
            sys.path.insert(0, ruta)
    import importlib

    crear_bc_forense = importlib.import_module("base_conocimiento").crear_bc_forense
    BaseHechos = importlib.import_module("base_hechos").BaseHechos
    MotorInferencia = importlib.import_module("motor_inferencia").MotorInferencia
    ModuloExplicaciones = importlib.import_module("modulo_explicaciones").ModuloExplicaciones

    bc = crear_bc_forense()
    bh = BaseHechos("SESION-UI-001")
    motor_demo = MotorInferencia(bc, bh)
    exp = ModuloExplicaciones(motor_demo, bc)
    ui = InterfazUsuario(motor_demo, exp)
    ui.ejecutar()