import threading
import time
import os

class ProcesadorImagenesHilos:
    def __init__(self):
        self.imagenes_procesadas = 0  # Variable global simple (no es seguro sin Lock, pero aquí se usa un Lock)
        self.lock = threading.Lock() # Lock para proteger el contador compartido
     
    def procesar_imagen(self, nombre_imagen, resultados_dict):
        """Simula el procesamiento de una imagen"""
        # Hilos comparten el mismo PID del proceso principal
        print(f"Procesando {nombre_imagen} en hilo {threading.get_ident()} (PID {os.getpid()})")
         
        # Simular trabajo intensivo
        tiempo_procesamiento = len(nombre_imagen) * 0.2
        time.sleep(tiempo_procesamiento) # Esto libera el GIL, por lo que los hilos pueden solaparse aquí
         
        # Resultado del procesamiento (simulado)
        tamaño_resultante = len(nombre_imagen) * 100
        
        # Almacenar resultado directamente en el diccionario compartido
        resultados_dict[nombre_imagen] = tamaño_resultante
         
        # Contador compartido entre hilos (DEBE PROTEGERSE con un Lock)
        with self.lock:
            self.imagenes_procesadas += 1
         
        print(f"{nombre_imagen} procesada. Tamaño: {tamaño_resultante}KB")

def main_hilos():
    procesador = ProcesadorImagenesHilos()
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",  
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]
     
    hilos = []
    resultados_dict = {} # Un diccionario se comparte fácilmente entre hilos
     
    print("Iniciando procesamiento con hilos...")
    inicio = time.time()
     
    # Crear hilos para cada imagen
    for imagen in imagenes:
        hilo = threading.Thread(
            target=procesador.procesar_imagen,  
            args=(imagen, resultados_dict)
        )
        hilos.append(hilo)
        hilo.start()
     
    # Esperar a que todos terminen
    for hilo in hilos:
        hilo.join()
     
    tiempo_total = time.time() - inicio
     
    # Recopilar resultados
    print(f"\nRESUMEN FINAL (Hilos):")
    print(f"Imágenes procesadas: {procesador.imagenes_procesadas}")
    print(f"Tiempo total: {tiempo_total:.2f} segundos")
    print(f"Tiempo secuencial estimado: {sum(len(img) for img in imagenes) * 0.2:.2f} segundos")
     
    # Mostrar resultados individuales
    for imagen in imagenes:
        print(f"  {imagen}: {resultados_dict[imagen]}KB")

if __name__ == '__main__':
    # main_hilos()
    pass # Descomentar para ejecutar

# -----------------------------------------------------------
# REFLEXIONES SOBRE MULTIHILOS (Threading)
# -----------------------------------------------------------

# 1. ¿Por qué todos los hilos tienen el mismo PID?
# Los hilos comparten el mismo espacio de memoria y el mismo PID del proceso 
# principal. Esto permite que todos los hilos puedan acceder a las mismas variables 
# globales o estructuras de datos compartidas.

# 2. ¿Cómo se comparten los resultados entre hilos?
# Los resultados se comparten directamente usando estructuras de datos comunes, 
# como diccionarios o listas. Sin embargo, se deben usar Locks para evitar 
# condiciones de carrera cuando varios hilos modifican la misma variable simultáneamente.

# 3. ¿Qué pasaría si no usáramos Lock al actualizar variables compartidas?
# Sin un Lock, podrían ocurrir condiciones de carrera: dos hilos podrían leer, 
# modificar y escribir una variable al mismo tiempo, provocando resultados incorrectos.
# Por ejemplo, el contador 'imagenes_procesadas' podría terminar con un valor menor 
# al número real de imágenes procesadas.
