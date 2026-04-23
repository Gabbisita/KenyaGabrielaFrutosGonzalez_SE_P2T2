# 02-representacion-conocimiento/base_conocimiento.py
# Implementación de la Base de Conocimiento con reglas de producción

class BaseConocimiento:
    """
    Repositorio permanente del conocimiento experto.
    Almacena reglas de producción: SI [cond] ENTONCES [conclusión] (certeza).
    """
    def __init__(self, dominio="General"):
        self.dominio = dominio
        self.reglas = []

    def agregar_regla(self, condiciones, conclusion, certeza=1.0, nombre=None):
        """
        condiciones: lista de tuplas (variable, operador, valor)
                     operadores: '>', '<', '>=', '<=', '==', '!='
        conclusion : string — diagnóstico, acción o recomendación
        certeza    : float 0.0-1.0
        """
        regla = {
            "id": f"R{len(self.reglas) + 1:03d}",
            "nombre": nombre or f"Regla {len(self.reglas) + 1}",
            "condiciones": condiciones,
            "conclusion": conclusion,
            "certeza": certeza,
        }
        self.reglas.append(regla)
        return regla

    def buscar_por_conclusion(self, conclusion):
        return [r for r in self.reglas if conclusion.lower() in r["conclusion"].lower()]

    def listar(self):
        print(f"\n── Base de Conocimiento: {self.dominio} ──")
        print(f"   Total de reglas: {len(self.reglas)}")
        for regla in self.reglas:
            conds = " Y ".join([f"{c[0]} {c[1]} {c[2]}" for c in regla["condiciones"]])
            print(f"   {regla['id']}: SI {conds}")
            print(f"         ENTONCES {regla['conclusion']} (certeza: {regla['certeza']*100:.0f}%)")


# ── Construccion de una BC forense completa ─────────
def crear_bc_forense():
    bc = BaseConocimiento("Investigacion Forense")

    bc.agregar_regla(
        [("residuo_polvora", "==", True), ("acceso_arma", "==", True), ("coartada_solida", "==", False)],
        "Sospechoso Principal: Alex Rivas", certeza=0.97, nombre="Evidencia balistica + acceso"
    )
    bc.agregar_regla(
        [("huellas_escena", "==", True), ("coartada_solida", "==", False)],
        "Coincidencia Forense: Bruno Salas", certeza=0.93, nombre="Huellas + coartada debil"
    )
    bc.agregar_regla(
        [("camara_cerca", "==", True), ("ventana_horaria", "==", "22:00-23:00")],
        "Presencia en Escena: Carla Mendez", certeza=0.91, nombre="Video vigilancia"
    )
    bc.agregar_regla(
        [("movil_economico", "==", True), ("deuda_victima", "==", True)],
        "Motivo Economico Confirmado", certeza=0.89, nombre="Analisis de movil"
    )
    bc.agregar_regla(
        [("residuo_polvora", "==", True), ("huellas_escena", "==", True), ("coartada_solida", "==", False)],
        "Alta Probabilidad de Participacion Directa",
        certeza=0.99, nombre="Convergencia de evidencia"
    )
    return bc


# Alias de compatibilidad para demos o imports previos.
crear_bc_medica = crear_bc_forense


if __name__ == "__main__":
    bc_demo = crear_bc_forense()
    bc_demo.listar()

    print("\n── Busqueda de reglas sobre sospechoso ──")
    resultados = bc_demo.buscar_por_conclusion("Sospechoso")
    for regla_demo in resultados:
        print(f"   Encontrada: {regla_demo['id']} — {regla_demo['nombre']}")