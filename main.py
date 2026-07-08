# ==============================================================================
# Trabajo Final Integrador - Escenario 8: Gestión de Gimnasio
# ==============================================================================

# Variables globales para almacenar datos (simulando una base de datos)
socios = {}  # Formato: {dni: {'nombre': nombre, 'actividad': actividad, 'cuota_al_dia': booleano, 'asistencias': int}}
recaudacion_total = 0.0
total_asistencias = 0

# --- FUNCIONES DE VALIDACIÓN (Manejo de Errores) ---

def pedir_entero(mensaje, mensaje_error="❌ Error: Debe ingresar un número entero válido."):
    """Valida que el usuario ingrese un número entero."""
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print(mensaje_error)

def pedir_cadena(mensaje, mensaje_error="❌ Error: El texto no puede estar vacío."):
    """Valida que el usuario ingrese un texto no vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor.isalpha() or " " in valor: # Permite nombres con espacios
            return valor
        else:
            print(mensaje_error)

# --- FUNCIONES DEL SISTEMA (Modularización) ---

def registrar_socio():
    print("\n--- 📝 REGISTRAR NUEVO SOCIO ---")
    dni = pedir_entero("Ingrese el DNI del socio (sin puntos): ")
    
    if dni in socios:
        print("⚠️ El socio con ese DNI ya está registrado.")
    else:
        nombre = pedir_cadena("Ingrese el nombre completo: ")
        
        print("Actividades disponibles: 1. Musculación | 2. Funcional | 3. Pilates")
        opcion_act = pedir_entero("Seleccione la actividad (1-3): ")
        
        actividad = "Musculación" # Por defecto
        if opcion_act == 2:
            actividad = "Funcional"
        elif opcion_act == 3:
            actividad = "Pilates"
            
        # Guardamos en el diccionario
        socios[dni] = {
            'nombre': nombre,
            'actividad': actividad,
            'cuota_al_dia': False, # Nace con deuda
            'asistencias': 0
        }
        print(f"✅ Socio {nombre} registrado con éxito.")

def cobrar_cuota():
    global recaudacion_total # Acumulador global
    print("\n--- 💰 COBRO DE CUOTA ---")
    dni = pedir_entero("Ingrese el DNI del socio: ")
    
    if dni in socios:
        if socios[dni]['cuota_al_dia']:
            print("ℹ️ El socio ya tiene la cuota al día.")
        else:
            monto = pedir_entero("Ingrese el monto a cobrar ($): ")
            if monto > 0:
                socios[dni]['cuota_al_dia'] = True
                recaudacion_total += monto # Acumulador
                print("✅ Pago registrado correctamente.")
            else:
                print("❌ El monto debe ser mayor a cero.")
    else:
        print("❌ DNI no encontrado en el sistema.")

def registrar_asistencia():
    global total_asistencias # Contador global
    print("\n--- 🏋️ REGISTRO DE ASISTENCIA ---")
    dni = pedir_entero("Ingrese el DNI del socio: ")
    
    if dni in socios:
        if socios[dni]['cuota_al_dia']:
            socios[dni]['asistencias'] += 1
            total_asistencias += 1 # Contador
            print(f"✅ Ingreso permitido. ¡Buen entrenamiento, {socios[dni]['nombre']}!")
        else:
            print("🚫 INGRESO DENEGADO: El socio registra deuda. Debe pasar por recepción.")
    else:
        print("❌ DNI no encontrado. Debe registrarse primero.")

def mostrar_estadisticas():
    print("\n--- 📊 ESTADÍSTICAS DEL GIMNASIO ---")
    total_socios = len(socios)
    
    if total_socios == 0:
        print("No hay datos para mostrar.")
        return
        
    # Contadores específicos por actividad
    cont_musculacion = 0
    cont_funcional = 0
    cont_pilates = 0
    socios_al_dia = 0
    
    # Bucle for para recorrer los registros
    for datos in socios.values():
        if datos['actividad'] == "Musculación":
            cont_musculacion += 1
        elif datos['actividad'] == "Funcional":
            cont_funcional += 1
        else:
            cont_pilates += 1
            
        if datos['cuota_al_dia']:
            socios_al_dia += 1
            
    porcentaje_al_dia = (socios_al_dia * 100) / total_socios
    
    print(f"👥 Total de socios registrados: {total_socios}")
    print(f"💵 Recaudación total del día: ${recaudacion_total}")
    print(f"✅ Porcentaje de socios con cuota al día: {porcentaje_al_dia:.2f}%")
    print(f"📈 Total de ingresos al local hoy: {total_asistencias}")
    print("\nDistribución por actividades:")
    print(f"- Musculación: {cont_musculacion} socios")
    print(f"- Funcional: {cont_funcional} socios")
    print(f"- Pilates: {cont_pilates} socios")

# --- MENÚ PRINCIPAL (Bucle del programa) ---

def main():
    while True:
        print("\n" + "="*35)
        print("   SISTEMA DE GESTIÓN - GIMNASIO")
        print("="*35)
        print("1. Registrar nuevo socio")
        print("2. Cobrar cuota mensual")
        print("3. Registrar asistencia (Control de acceso)")
        print("4. Ver estadísticas")
        print("5. Salir")
        
        opcion = pedir_entero("Seleccione una opción (1-5): ")
        
        # Estructura condicional múltiple
        if opcion == 1:
            registrar_socio()
        elif opcion == 2:
            cobrar_cuota()
        elif opcion == 3:
            registrar_asistencia()
        elif opcion == 4:
            mostrar_estadisticas()
        elif opcion == 5:
            print("Saliendo del sistema... ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida. Intente nuevamente.")

# Punto de entrada del script
if __name__ == "__main__":
    main()