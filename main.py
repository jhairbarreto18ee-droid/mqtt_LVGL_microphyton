import network
import time
import security
import machine 
from ubinascii import hexlify
from umqtt.simple import MQTTClient
#from wifi_manager  import conectar_wifi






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

# Uso de la función
print('red de enlace:',security.WIFImanager_SSID)
conectar_wifi(security.WIFImanager_SSID,security.WIFImanager_PASS)

# 2. Configuración MQTT
mqtt_server = security.WIFImanager_brokermqtt
client_id =security.WIFImanager_mqttid#hexlify(machine.unique_id()) # Generamos ID único basado en la MAC
print('client_id:',client_id )
topic_pub = security.WIFImanager_topic

def conectar_mqtt():
    try:
        print(f"Conectando a Broker {mqtt_server}...")
        client = MQTTClient(client_id,mqtt_server)
        client.connect()
        print("¡Conectado!")
        return client
    except OSError as e:
        print("Error al conectar. Reiniciando...")
        time.sleep(5)
        machine.reset()

# 3. Programa Principal
client = conectar_mqtt()

while True:
    try:
        # Simulamos una lectura de sensor
        mensaje = b"25.4" 
        
        print(f"Publicando {mensaje} en {topic_pub}")
        
        # Publicamos el mensaje
        client.publish(topic_pub, mensaje)
        
        time.sleep(5)
        
    except OSError as e:
        print("Error en el bucle, intentando reconectar...")
        client = conectar_mqtt()
