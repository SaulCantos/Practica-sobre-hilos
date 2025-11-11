import multiprocessing
import time
import os

# La clase ProcesadorImagenes se simplifica para usar Pool
class ProcesadorImagenesPool:
    def __init__(self):
        # No se necesita Value ni Lock aquí, ya que Pool gestiona la distribución 
        # y la recolección de resultados de forma limpia.
        pass
     
    def procesar_imagen(self, nombre_imagen):
        """Simula el procesamiento de una imagen (Función para el Pool)"""
        print(f"Procesando {nombre_imagen} en proceso {os.getpid()}")
         
        # Simular trabajo intensivo
        tiempo_procesamiento = len(nombre_imagen) * 0.2
        time.sleep(tiempo_procesamiento)
         
        # Resultado del procesamiento (simulado)
        tamaño_resultante = len(nombre_imagen) * 100
         
        print(f"{nombre_imagen} procesada. Tamaño: {tamaño_resultante}KB")
        # El resultado se devuelve explícitamente, Pool lo recolecta
        return (nombre_imagen, tamaño_resultante) 

def main_pool():
    procesador = ProcesadorImagenesPool()
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",  
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]
     
    print("Iniciando procesamiento distribuido de imágenes con Pool...")
    inicio = time.time()
     
    # Usar un Pool con el número de CPUs disponibles (por defecto)
    with multiprocessing.Pool() as pool:
        # map aplica la función procesar_imagen a cada elemento de la lista 'imagenes'
        # y espera a que todos terminen, devolviendo una lista de resultados.
        resultados_finales = pool.map(procesador.procesar_imagen, imagenes)
     
    tiempo_total = time.time() - inicio
     
    # Recopilar resultados
    print(f"\nRESUMEN FINAL (Pool):")
    print(f"Imágenes procesadas: {len(resultados_finales)}")
    print(f"Tiempo total: {tiempo_total:.2f} segundos")
    print(f"Tiempo secuencial estimado: {sum(len(img) for img in imagenes) * 0.2:.2f} segundos")
     
    # Mostrar resultados individuales
    for imagen, resultado in resultados_finales:
        print(f"  {imagen}: {resultado}KB")

if __name__ == '__main__':
    # main_pool()
    pass # Descomentar para ejecutar


# -----------------------------------------------------------
# REFLEXIONES SOBRE MULTIPROCESAMIENTO (Pool)
# -----------------------------------------------------------

# 1. ¿Por qué cada proceso tiene un PID diferente?
# Cada proceso creado con multiprocessing es independiente, con su propio 
# espacio de memoria y PID. Esto permite ejecutar tareas en paralelo 
# sin que interfieran directamente unas con otras.

# 2. ¿Cómo se comparten los resultados entre procesos?
# Los resultados se comparten explícitamente: cada proceso devuelve su resultado 
# y Pool se encarga de recolectarlos y combinarlos en el proceso principal. 
# No se pueden usar variables globales para compartir datos directamente.

# 3. ¿Qué pasaría si usáramos variables globales en lugar de multiprocessing.Value?
# No funcionaría como se espera. Cada proceso tiene su propia copia de las variables 
# globales, así que los cambios en un proceso no afectan a los demás. 
# Por eso se usan objetos especiales de multiprocessing o los retornos de función 
# para compartir información de manera segura.
