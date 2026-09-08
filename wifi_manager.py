import network
import time

def conectar_wifi(ssid, password):
    # Creamos el objeto de interfaz de estación
    wlan = network.WLAN(network.WLAN.IF_STA)
    wlan.active(False)
    # Si ya estamos conectados, no hacemos nada
    if not wlan.isconnected():
        print('Conectando a la red...')
        
        # Activamos la interfaz
        wlan.active(True)
        
        # Iniciamos la conexión
        wlan.connect(ssid, password)
        
        # Esperamos hasta que conecte o pasen 10 segundos
        max_wait = 10
        while not wlan.isconnected() and max_wait > 0:
            print(f"Esperando conexión... {max_wait}")
            time.sleep(1)
            max_wait -= 1
            
    # Comprobación final
    if wlan.isconnected():
        print('¡Conexión establecida!')
        print('Datos de red (IP, máscara, gateway, DNS):', wlan.ifconfig())
    else:
        print('Fallo al conectar. Revisa contraseña o alcance.')