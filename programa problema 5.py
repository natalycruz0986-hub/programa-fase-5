
# ------------------------------------------------------------------ 

def procesar_empleado(datos_fila): 

    # El primer elemento es el nombre, el resto son las horas 

    nombre = datos_fila[0] 
    horas_diarias = datos_fila[1:] 

     
    # PROCESO: Suma total de horas semanales 

    total_semanal = sum(horas_diarias) 

     
    # PROCESO: Lógica de negocio (Clasificación) 

    if total_semanal > 40: 

        clasificacion = "Sobretiempo"
    else: 

        clasificacion = "Horario Estándar" 
     
    return nombre, total_semanal, clasificacion 
#  Matriz con empleados y horas trabajadas   

print('''                                      

===================================================== 

|           Matriz horas trabajadas                 | 

|                                                   | 

| Juan            | 43           |  sobretiempo     | 

| luis            | 40           |  Horario Estándar| 

| óscar           | 47           |  Sobretiempo     | 

| María           | 37           |  Horario Estándar| 

==================================================== 

==================================================== 

|Nombre          |Total Horas   |   Clasificación  |  

====================================================''')

# Según requerimientos: [Nombre, Lun, Mar, Mie, Jue, Vie] 

matriz_recursos = [ 

    ["Juan", 8, 8, 10, 9, 8],     # 43  

    ["María", 7, 7, 8, 7, 8],     # 37  

    ["Óscar", 9, 10, 9, 10, 9],   # 47  

    ["Luis", 8, 8, 8, 8, 8]       # 40  

] 

# SALIDA: Generación del informe solicitado 

print(f"{'Nombre':<10} | {'TOTAL HORAS':<12} | {'CLASIFICACIÓN'}") 

print("-" * 45) 

# Bucle para recorrer la matriz y procesar cada recurso 

for recurso in matriz_recursos: 

    nom, total, tipo = procesar_empleado(recurso) 

    print(f"{nom:<10} | {total:<12} | {tipo}")u