import network
import time
import security
import machine
from ubinascii import hexlify
from umqtt.simple import MQTTClient
import wifi_manager


#pines fisicos e interrupcion externa
pir = machine.Pin(0, machine.Pin.IN,machine.Pin.PULL_UP)

#pines fisicos para leds
verde=machine.Pin(16, machine.Pin.OUT)

verde.on()

#fucion de interrupcion externa
def handle_interrupt(pir):
    try:
    # Envía el paquete DISCONNECT al broker
        client.disconnect() 
        print("MQTT: Desconectado con éxito.")
    except Exception as e:
        print("MQTT: Error al desconectar:", e)
        
    wlan = network.WLAN(network.STA_IF)    
    if wlan.isconnected():
    # Rompe la conexión con el router
        wlan.disconnect() 
    # Apaga el chip de radio Wi-Fi
        wlan.active(False) 
        print("Wi-Fi: Interfaz apagada correctamente.")


# Uso de la función wifi manager para conectarse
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
        #machine.reset()

# 3. Programa Principal
client = conectar_mqtt()

pir.irq(trigger=machine.Pin.IRQ_RISING, handler=handle_interrupt)#habilita interrupcion por pin fisico

while True:
    try:
        # Simulamos una lectura de sensor
        mensaje = b"25.4" 
        
        print(f"Publicando {mensaje} en {topic_pub}")
        
        # Publicamos el mensaje
        client.publish(topic_pub, mensaje)
        verde.off()
        time.sleep_ms(500)
        verde.on()
        
        time.sleep(5)
        
    except OSError as e:
        print("DESCONECTADO!!!")
        time.sleep(5)
        break
        #client = conectar_mqtt()
