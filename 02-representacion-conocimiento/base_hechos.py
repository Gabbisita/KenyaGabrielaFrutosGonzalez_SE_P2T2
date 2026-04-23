
# 02-representacion-conocimiento/base_hechos.py
# Memoria de trabajo del sistema experto (efímera por sesión)

class BaseHechos:
    """
    Almacén TEMPORAL de datos del caso en proceso.
    Se crea al inicio de cada consulta y se destruye al terminar.
    Diferencia clave: la Base de Conocimiento es permanente;
    la Base de Hechos es específica de cada caso.
    """
    def __init__(self, caso_id):
        self.caso_id = caso_id
        self.hechos = {}
        self.historial_cambios = []

    def agregar_hecho(self, variable, valor, fuente="usuario"):
        """Registra un dato del caso actual."""
        anterior = self.hechos.get(variable)
        self.hechos[variable] = valor
        self.historial_cambios.append({
            "variable": variable,
            "valor_anterior": anterior,
            "valor_nuevo": valor,
            "fuente": fuente,
        })
        print(f"  [Hecho] {variable} = {valor}  (fuente: {fuente})")

    def obtener(self, variable):
        return self.hechos.get(variable)

    def evaluar_condicion(self, condicion):
        """
        Evalúa una condición de regla contra los hechos actuales.
        condicion: (variable, operador, valor_umbral)
        """
        variable, operador, umbral = condicion
        valor_actual = self.hechos.get(variable)

        if valor_actual is None:
            return None  # Hecho desconocido

        ops = {
            ">": lambda a, b: a > b,
            "<": lambda a, b: a < b,
            ">=": lambda a, b: a >= b,
            "<=": lambda a, b: a <= b,
            "==": lambda a, b: a == b,
            "!=": lambda a, b: a != b,
        }
        fn = ops.get(operador)
        if not fn:
            return False

        try:
            return fn(valor_actual, umbral)
        except TypeError:
            # Evita romper la inferencia cuando hay tipos incompatibles.
            return False

    def limpiar(self):
        """Limpia la memoria al finalizar la sesión."""
        print(f"  [Base de Hechos] Sesión {self.caso_id} cerrada. Memoria limpiada.")
        self.hechos.clear()

    def resumen(self):
        print(f"\n── Caso {self.caso_id} — Hechos registrados ──")
        for k, v in self.hechos.items():
            print(f"   {k:30s} = {v}")


# ── Demo ──────────────────────────────────────────
if __name__ == "__main__":
    # Caso del paciente Juan Pérez en consulta
    caso = BaseHechos("CASO-2024-001")

    print("Registrando signos vitales del paciente:")
    caso.agregar_hecho("nombre", "Juan Pérez", fuente="registro")
    caso.agregar_hecho("edad", 45, fuente="registro")
    caso.agregar_hecho("temperatura", 39.2, fuente="sensor")
    caso.agregar_hecho("frecuencia_cardiaca", 115, fuente="sensor")
    caso.agregar_hecho("presion_sistolica", 145, fuente="sensor")
    caso.agregar_hecho("presion_diastolica", 95, fuente="sensor")
    caso.agregar_hecho("saturacion_o2", 94, fuente="sensor")
    caso.agregar_hecho("tos", "productiva", fuente="usuario")
    caso.agregar_hecho("infiltrado_pulmonar", True, fuente="radiografia")
    caso.agregar_hecho("onda_p", "presente", fuente="ecg")
    caso.agregar_hecho("ritmo", "regular", fuente="ecg")

    caso.resumen()

    # Evaluación de condiciones
    print("\nEvaluando condiciones de reglas:")
    conds = [
        ("temperatura", ">", 38.5),
        ("frecuencia_cardiaca", ">", 100),
        ("infiltrado_pulmonar", "==", True),
    ]
    for c in conds:
        resultado = caso.evaluar_condicion(c)
        estado = "✓ VERDADERA" if resultado else "✗ FALSA"
        print(f"  {c[0]} {c[1]} {c[2]:>6} → {estado}")

    caso.limpiar()