import threading
import time
import random

# --- VARIABLES GLOBALES ---
# (6) El programa empieza con 8 camisas ya dobladas (4 de cada color)
azules = [1, 2, 3, 4]
negras = [5, 6, 7, 8]
contador_camisas = 8  # Lleva el número correlativo global de camisas

# Contadores de empaque (usamos los nombres exactos del ejemplo de la imagen)
dobladas_azules = 0
docenas_azules = 0
dobladas_negras = 0
docenas_negras = 0

# Un Lock sirve para evitar que los textos de ambos hilos se mezclen en la consola
candado = threading.Lock()

# --- PROCESO 1: DOBLAR CAMISAS ---
def doblar():
    global contador_camisas
    while True:
        time.sleep(0.5)  # (5) El que dobla lo hace cada 0.5 segundos
        
        with candado:    # Bloqueamos para que nadie modifique los datos al mismo tiempo
            contador_camisas += 1
            color = random.choice(["AZUL", "NEGRA"])  # Elige un color al azar
            
            # Agregar al final de la lista correspondiente
            if color == "AZUL":
                azules.append(contador_camisas)
            else:
                negras.append(contador_camisas)
            
            # Mostrar en pantalla según el formato solicitado
            print(f"------- CAMISA # {contador_camisas} - {color} Doblada -------")
            print(f"AZULES = {azules}")
            print(f"NEGRAS = {negras}")
            print()  # Línea en blanco para separar

# --- PROCESO 2: EMPACAR CAMISAS ---
def empacar():
    global dobladas_azules, docenas_azules
    global dobladas_negras, docenas_negras
    
    while True:
        time.sleep(0.75)  # (5) El que empaca lo hace cada 0.75 segundos
        
        with candado:
            # Si ambas colas están vacías, esperamos al siguiente ciclo
            if len(azules) == 0 and len(negras) == 0:
                continue
            
            # (4) Decidir de qué fila sacar la camisa
            # Si la fila azul es más larga o son iguales, saca azul. Si no, saca negra.
            if len(azules) >= len(negras):
                camisa = azules.pop(0)  # Saca la primera camisa de la lista
                color = "AZUL"
                
                # Control de unidades y docenas
                dobladas_azules += 1
                if dobladas_azules == 12:
                    dobladas_azules = 0
                    docenas_azules += 1
            else:
                camisa = negras.pop(0)  # Saca la primera camisa de la lista
                color = "NEGRA"
                
                # Control de unidades y docenas
                dobladas_negras += 1
                if dobladas_negras == 12:
                    dobladas_negras = 0
                    docenas_negras += 1
            
            # Mostrar resultados en pantalla
            print(f"------- CAMISA # {camisa} - {color} Empacada -------")
            print(f"AZULES = {azules}")
            print(f"NEGRAS = {negras}")
            print(f"Dobladas azules: {dobladas_azules}")
            print(f"Docenas azules: {docenas_azules}")
            print(f"Dobladas negras: {dobladas_negras}")
            print(f"Docenas negras: {docenas_negras}")
            print()  # Línea en blanco para separar

# --- INICIO DEL PROGRAMA ---
# Creamos los dos hilos en paralelo
hilo_doblar = threading.Thread(target=doblar)
hilo_empacar = threading.Thread(target=empacar)

# Hilos en modo 'daemon' para que terminen inmediatamente al cerrar el programa
hilo_doblar.daemon = True
hilo_empacar.daemon = True

# Arrancamos la ejecución de ambos hilos
hilo_doblar.start()
hilo_empacar.start()

# (7) Mantener el programa principal corriendo indefinidamente hasta presionar Ctrl+C
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nSimulación detenida por el usuario.")
