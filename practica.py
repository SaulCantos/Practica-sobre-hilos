import threading
import time
import random


class Banco:
    def __init__(self, saldo_inicial, usar_lock):
        self.saldo = saldo_inicial
        self.usar_lock = usar_lock
        self.lock = threading.Lock()

    def retirar(self, cantidad, cliente_id):
        print(f"Cliente {cliente_id} intenta retirar ${cantidad}")

        if self.usar_lock:
            print(f" Cliente {cliente_id} intentando obtener el lock...")
            with self.lock:
                print(f"Cliente {cliente_id} obtuvo el lock")
                self._realizar_retiro(cantidad, cliente_id)
        else: 
            self._realizar_retiro(cantidad, cliente_id)
            
    def _realizar_retiro(self, cantidad, cliente_id):
        if self.saldo >= cantidad:
            time.sleep(0.1)
            self.saldo -= cantidad
            print(f"cliente {cliente_id} retiro ${cantidad}, saldo restante: ${self.saldo}")
        else: 
            print(f"cliente {cliente_id} fondos insuficientes")


def cliente(banco, cliente_id, retiros):
    for _ in range(retiros):
        cantidad = random.randint(50, 200)
        banco.retirar(cantidad, cliente_id)
        time.sleep(random.uniform(0.1, 0.3))

saldo_inicial = 1000
num_clientes = 5
retiros_por_cliente = 4
usar_lock = True

banco = Banco(saldo_inicial, usar_lock=usar_lock)
hilos = []

modo = "CON LOCK" if usar_lock else "SIN LOCK"
print(f"\nSimulación {modo}")
print(f"Saldo inicial: ${saldo_inicial}\n")

for i in range(num_clientes):
    hilo = threading.Thread(target=cliente, args=(banco, i, retiros_por_cliente))
    hilos.append(hilo)
    hilo.start()

for hilo in hilos:
    hilo.join()

print(f"\nSaldo final real: ${banco.saldo}")
saldo_teorico = saldo_inicial - (num_clientes * retiros_por_cliente * 125)
print(f"Saldo teórico esperado (promedio): ${saldo_teorico}")

# -----------------------------------------------------------
# REFLEXIONES SOBRE LA SIMULACIÓN DEL BANCO
# -----------------------------------------------------------

# 1. ¿Por qué el saldo final es diferente al teórico sin locks?
# Cuando usamos 'usar_lock=False', varios hilos pueden ejecutar la función 
# '_realizar_retiro' al mismo tiempo. Esto provoca condiciones de carrera: 
# dos hilos pueden leer el mismo saldo antes de que cualquiera haya hecho la resta,
# y ambos actualizarán el saldo de manera independiente, produciendo un resultado 
# final incorrecto. Por eso, sin locks, el saldo final casi nunca coincide con 
# el saldo teórico esperado.

# 2. ¿Qué pasa si removemos el time.sleep(0.1) en '_realizar_retiro'?
# El time.sleep(0.1) simula una operación que tarda tiempo y aumenta la probabilidad 
# de que ocurra una condición de carrera. Si lo quitamos, los retiros se ejecutan 
# casi instantáneamente, lo que reduce la probabilidad de conflicto entre hilos. 
# Sin embargo, el problema de concurrencia no desaparece; los errores dependen ahora 
# del orden en que el sistema operativo planifica los hilos. El saldo aún podría 
# ser incorrecto en algunos casos.

# 3. ¿Cómo afecta el lock al rendimiento?
# Usar un lock asegura que solo un hilo pueda modificar el saldo a la vez, 
# eliminando las condiciones de carrera y garantizando que el saldo final sea correcto.
# La desventaja es que introduce espera: si varios hilos quieren retirar dinero, 
# unos deben esperar a que el hilo que tiene el lock termine. Esto puede reducir 
# ligeramente el rendimiento total, especialmente si la sección crítica (el retiro) 
# es lenta, como cuando incluimos time.sleep.
