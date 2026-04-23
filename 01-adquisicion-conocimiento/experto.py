# 01-adquisicion-conocimiento/experto.py
# Simula la captura de conocimiento desde un experto forense

class ExpertoForense:
    """
    Representa al experto humano cuyo conocimiento
    se extrae para construir el sistema experto.
    """
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad
        # Conocimiento que el experto aporta al sistema
        self.reglas_conocidas = []

    def aportar_regla(self, condiciones, conclusion, certeza=1.0):
        """
        El experto define una regla de su conocimiento.
        condiciones : lista de tuplas (variable, operador, valor)
        conclusion  : string con la hipotesis/accion
        certeza     : float 0.0 - 1.0
        """
        regla = {
            "id": f"R{len(self.reglas_conocidas) + 1:03d}",
            "condiciones": condiciones,
            "conclusion": conclusion,
            "certeza": certeza,
            "autor": self.nombre,
        }
        self.reglas_conocidas.append(regla)
        print(f"[Experto] Regla {regla['id']} registrada por {self.nombre}")
        return regla

    def revisar_base(self, base_conocimiento):
        """El experto valida reglas ya capturadas."""
        print(f"\n[{self.nombre}] Revisando base de conocimiento...")
        for regla in base_conocimiento:
            print(f"  Regla {regla['id']}: {regla['conclusion']} — OK")


# ── Demo ──────────────────────────────────────────
if __name__ == "__main__":
    perito = ExpertoForense("Lic. Vega", "Criminalistica")

    perito.aportar_regla(
        condiciones=[
            ("residuo_polvora", "==", True),
            ("acceso_arma", "==", True),
            ("coartada_solida", "==", False),
        ],
        conclusion="Sospechoso Principal: Alex Rivas",
        certeza=0.92,
    )

    perito.aportar_regla(
        condiciones=[
            ("huellas_escena", "==", True),
            ("coartada_solida", "==", False),
        ],
        conclusion="Coincidencia Forense: Bruno Salas",
        certeza=0.95,
    )

    print("\nReglas aportadas por el experto:")
    for regla_demo in perito.reglas_conocidas:
        print(
            f"  {regla_demo['id']}: SI {regla_demo['condiciones']} "
            f"→ {regla_demo['conclusion']} ({regla_demo['certeza']*100:.0f}%)"
        )


# Alias de compatibilidad para no romper imports previos.
ExpertoMedico = ExpertoForense