## Portada

**Materia:** Sistemas Expertos  
**Tema:** Desglose de la Arquitectura de un Sistema Experto Forense  
**Estudiante:** Kenya Gabriela Frutos Gonzalez  
**Fecha:** 23 de abril de 2026

---

# Desglose de la Arquitectura del Sistema Experto Forense

## Introduccion
La arquitectura del sistema experto se organiza en cuatro fases principales:

1. Adquisicion de conocimiento
2. Representacion del conocimiento
3. Tratamiento del conocimiento
4. Utilizacion del conocimiento

Cada fase tiene componentes con una funcion especifica. A continuacion se explica cada elemento con el formato solicitado:
- Que es
- Para que sirve
- Como funciona

Tambien se incluyen ejemplos practicos orientados al proyecto forense implementado.

---

## 1) Adquisicion de conocimiento

### 1.1 Experto forense
Que es:
Es la persona especialista del dominio (por ejemplo, un perito criminalista) que aporta conocimiento tecnico.

Para que sirve:
Sirve para transformar conocimiento humano en reglas formales que el sistema pueda usar.

Como funciona:
El experto define reglas del tipo:
SI condicion(es) ENTONCES conclusion con cierta certeza.

Ejemplo:
SI residuo_polvora == True Y acceso_arma == True Y coartada_solida == False
ENTONCES Sospechoso Principal: Alex Rivas (certeza 0.97)

---

### 1.2 Cognimatic
Que es:
Es una herramienta de elicitacion de conocimiento. En el proyecto, se simula como modulo que ayuda a estructurar reglas.

Para que sirve:
Sirve para guiar al experto en la captura ordenada y consistente de reglas.

Como funciona:
Presenta una estructura para registrar:
- variable
- operador
- valor
- conclusion
- certeza
Con esto genera reglas listas para integrar en la base de conocimiento.

Ejemplo:
Variable: residuo_polvora
Operador: ==
Valor: True
Conclusion: Participacion directa en el disparo
Certeza: 0.98

---

### 1.3 Sensores/Fuentes de evidencia
Que es:
Son fuentes automaticas de datos de la investigacion (simulados en el proyecto).

Para que sirve:
Sirven para alimentar la base de hechos con evidencia del caso.

Como funciona:
Capturan o registran variables como residuo de polvora, huellas, camaras, etc.

Ejemplo:
- residuo_polvora: True
- huellas_escena: True
- camara_cerca: True

---

### 1.4 Base de datos forense
Que es:
Es la fuente historica de informacion de sospechosos y relacion con la victima.

Para que sirve:
Sirve para complementar las evidencias con contexto previo del caso.

Como funciona:
Se consulta por ID de caso para recuperar antecedentes, relacion con la victima y coartada declarada.

Ejemplo:
Caso P001:
- sospechoso: Alex Rivas
- relacion_victima: socio_comercial
- antecedente: porte_ilegal_arma

---

### 1.5 Modulo de adquisicion de conocimiento
Que es:
Es el filtro de calidad entre el conocimiento nuevo y el conocimiento existente.

Para que sirve:
Sirve para validar reglas antes de incorporarlas:
- evita duplicados
- detecta conflictos
- registra trazabilidad de aceptacion/rechazo

Como funciona:
Compara cada nueva regla con las ya registradas.
Si hay mismas condiciones y distinta conclusion, marca conflicto.

Ejemplo:
Regla existente:
SI huellas_escena == True ENTONCES Coincidencia Forense: Bruno Salas
Regla nueva conflictiva:
SI huellas_escena == True ENTONCES Descartar a Bruno Salas
Resultado: conflicto y rechazo.

---

## 2) Representacion del conocimiento

### 2.1 Base de conocimiento
Que es:
Es el repositorio permanente de reglas del sistema experto.

Para que sirve:
Sirve para almacenar conocimiento forense de forma estable y reutilizable.

Como funciona:
Guarda reglas estructuradas con:
- id
- condiciones
- conclusion
- certeza
Estas reglas son consumidas por el motor de inferencia.

Ejemplo:
R004:
SI movil_economico == True Y deuda_victima == True
ENTONCES Motivo Economico Confirmado (0.89)

---

### 2.2 Base de hechos
Que es:
Es la memoria temporal de la investigacion actual.

Para que sirve:
Sirve para almacenar el estado del caso en tiempo real y compararlo con las reglas.

Como funciona:
Registra hechos como pares variable-valor y permite evaluar condiciones.
Se limpia al terminar la sesion.

Ejemplo:
Hechos del caso actual:
- residuo_polvora = True
- huellas_escena = True
- coartada_solida = False

---

## 3) Tratamiento del conocimiento

### 3.1 Motor de inferencia
Que es:
Es el nucleo logico del sistema experto.

Para que sirve:
Sirve para derivar hipotesis a partir de:
- reglas (base de conocimiento)
- hechos (base de hechos)

Como funciona:
Usa encadenamiento hacia adelante (forward chaining):
1. toma los hechos conocidos
2. evalua cada regla
3. dispara reglas cuyas condiciones se cumplen
4. genera conclusiones con su certeza

Ejemplo:
Si los hechos contienen:
- residuo_polvora True
- acceso_arma True
- coartada_solida False
Se dispara la regla de Sospechoso Principal.

---

### 3.2 Modulo de explicaciones
Que es:
Es el componente que traduce el razonamiento tecnico a lenguaje comprensible.

Para que sirve:
Sirve para justificar resultados y generar confianza en el analisis.

Como funciona:
Muestra:
- por que se llego a una conclusion
- que evidencias se usaron
- que reglas se activaron o no

Ejemplo:
Conclusion: Alta Probabilidad de Participacion Directa
Explicacion: residuo_polvora, huellas_escena y ausencia de coartada se cumplieron.

---

## 4) Utilizacion del conocimiento

### 4.1 Interfaz de usuario
Que es:
Es la capa de interaccion entre el sistema experto y la persona investigadora.

Para que sirve:
Sirve para presentar resultados y permitir consultar explicaciones.

Como funciona:
Recibe evidencias, muestra hipotesis priorizadas por certeza y despliega explicaciones detalladas.

Ejemplo:
Top de resultados:
1. Alta Probabilidad de Participacion Directa - 99%
2. Sospechoso Principal: Alex Rivas - 97%
3. Coincidencia Forense: Bruno Salas - 93%

---

### 4.2 Usuario
Que es:
Es quien consulta y consume la salida del sistema (investigador o perito).

Para que sirve:
Su funcion es tomar decisiones informadas usando el apoyo del sistema, sin reemplazar criterio profesional.

Como funciona:
Interpreta conclusiones, revisa explicaciones y decide siguientes acciones de investigacion.

Ejemplo:
El investigador prioriza entrevistar al sospechoso con mayor certeza y ordenar pruebas adicionales.

---

## Flujo integrado de extremo a extremo
1. El experto aporta reglas.
2. Cognimatic ayuda a formalizarlas.
3. El modulo de adquisicion valida e integra reglas.
4. La base de conocimiento las almacena.
5. Sensores/fuentes y base de datos llenan la base de hechos del caso.
6. El motor de inferencia evalua reglas con forward chaining.
7. El modulo de explicaciones justifica resultados.
8. La interfaz muestra conclusiones al usuario.
9. El usuario toma decisiones con apoyo del sistema.

---
