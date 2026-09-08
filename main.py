import network
import time
import security
import machine 
from ubinascii import hexlify
from umqtt.simple import MQTTClient
import wifi_manager  


# Uso de la función wifi manager
print('red de enlace:',security.WIFImanager_SSID)
wifi_manager.conectar_wifi(security.WIFImanager_SSID,security.WIFImanager_PASS)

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
        print("¡MQTT Conectado!")
        return client
    except OSError as e:
        print("Error al conectar. Reiniciando...")
        time.sleep(5)
        #machine.reset()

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
