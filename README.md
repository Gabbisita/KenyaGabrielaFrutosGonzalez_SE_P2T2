# Sistema Experto Forense

Proyecto academico de Sistema Experto orientado a investigacion criminal y analisis de sospechosos.

## Que es
Es una aplicacion en Python que implementa un sistema experto basado en reglas de produccion para el dominio forense.

## Para que sirve
Sirve para apoyar la toma de decisiones en una investigacion:
- procesa evidencias fisicas y contexto del caso,
- aplica reglas de conocimiento pericial,
- entrega hipotesis con nivel de certeza,
- explica por que y como llego a cada conclusion.

## Como funciona
1. Adquisicion de conocimiento: se capturan reglas desde un perito experto.
2. Representacion del conocimiento: reglas y hechos se estructuran en memoria.
3. Tratamiento del conocimiento: el motor de inferencia evalua reglas con forward chaining.
4. Utilizacion del conocimiento: la interfaz de consola muestra resultados y explicaciones.

## Estructura del proyecto
- 01-adquisicion-conocimiento: captura y validacion de reglas
- 02-representacion-conocimiento: base de conocimiento y base de hechos
- 03-tratamiento-conocimiento: inferencia y explicaciones
- 04-utilizacion-conocimiento: interfaz de usuario
- main.py: ejecucion integrada del sistema

## Ejecucion
Desde la raiz del proyecto:

```powershell
& "d:/Practicas SE/sistema-experto/.venv/Scripts/python.exe" "d:/Practicas SE/sistema-experto/main.py"
```

## Nota
El sistema corre en modo demostracion con datos simulados para mostrar el flujo completo de trabajo.
