# 01-adquisicion-conocimiento/sensores.py
# Módulo de lectura de evidencias y bases de datos

import random
import datetime

class SensorForense:
    """
    Simula una unidad de captura que lee evidencia del caso
    y la pone a disposicion del sistema experto.
    """
    def __init__(self, caso_id, modo_demo=False):
        self.caso_id = caso_id
        self.modo_demo = modo_demo
        self.lecturas = []

    def leer_evidencias(self):
        """Simula lectura de evidencias en tiempo real."""
        lectura = {
            "timestamp": datetime.datetime.now().isoformat(),
            "caso_id": self.caso_id,
        }

        if self.modo_demo:
            lectura.update({
                "residuo_polvora": True,
                "huellas_escena": True,
                "coartada_solida": False,
                "acceso_arma": True,
                "camara_cerca": True,
            })
        else:
            lectura.update({
                "residuo_polvora": random.choice([True, False]),
                "huellas_escena": random.choice([True, False]),
                "coartada_solida": random.choice([True, False]),
                "acceso_arma": random.choice([True, False]),
                "camara_cerca": random.choice([True, False]),
            })
        self.lecturas.append(lectura)
        print(
            "[Sensor] Evidencias: "
            f"Polvora={lectura['residuo_polvora']}  "
            f"Huellas={lectura['huellas_escena']}  "
            f"CoartadaSolida={lectura['coartada_solida']}  "
            f"AccesoArma={lectura['acceso_arma']}  "
            f"Camara={lectura['camara_cerca']}"
        )
        return lectura

    # Alias para compatibilidad con codigo previo.
    def leer_signos_vitales(self):
        return self.leer_evidencias()


class BaseDatosForense:
    """
    Simula la base de datos criminalistica con historial de sospechosos.
    """
    def __init__(self):
        # Datos simulados
        self._db = {
            "P001": {
                "sospechoso": "Alex Rivas",
                "edad": 34,
                "sexo": "M",
                "antecedentes": ["porte_ilegal_arma"],
                "relacion_victima": "socio_comercial",
                "coartada_declarada": "Estaba en casa",
            },
            "P002": {
                "sospechoso": "Bruno Salas",
                "edad": 41,
                "sexo": "F",
                "antecedentes": ["hurto", "fraude"],
                "relacion_victima": "vecino",
                "coartada_declarada": "Sin confirmar",
            },
        }

    def obtener_historial(self, caso_id):
        datos = self._db.get(caso_id)
        if datos:
            print(f"[BD] Historial de {datos['sospechoso']} recuperado.")
        else:
            print(f"[BD] Caso {caso_id} no encontrado.")
        return datos


# ── Demo ──────────────────────────────────────────
if __name__ == "__main__":
    sensor = SensorForense("P001")
    bd = BaseDatosForense()

    evidencias = sensor.leer_evidencias()
    historial = bd.obtener_historial("P001")

    print("\n── Evidencias listas para el motor de inferencia ──")
    print(f"Sospechoso: {historial['sospechoso']}, {historial['edad']} anos")
    print(f"Residuo de polvora: {evidencias['residuo_polvora']}")
    print(f"Huellas en escena: {evidencias['huellas_escena']}")
    print(f"Antecedentes: {historial['antecedentes']}")


# Alias de compatibilidad para no romper imports previos.
SensorMedico = SensorForense
BaseDatosPacientes = BaseDatosForense