import lvgl as lv
import lv_utils
from display_driver import disp, disp_drv, touch

import figurasmias
import machine
import os
import utime,time
import gc

import network
import security
from ubinascii import hexlify
from umqtt.simple import MQTTClient
import wifi_manager

#pines fisicos e interrupcion externa
pir = machine.Pin(0, machine.Pin.IN,machine.Pin.PULL_UP)

#pines fisicos para led
verde=machine.Pin(16, machine.Pin.OUT)

verde.on()
gc.enable()

#interrupt for touch (slider widget)
def slider_event_cb(evt):
    slider = evt.get_target_obj()

    # Refresh the text
    label.set_text(str(slider.get_value()))
    meter.set_line_needle_value(linea,70,(slider.get_value()))#tamaño de linea, valor en el medidor
    #label.set_text(str(lv_slider_get_value(slider)))
    #print("Free RAM:", gc.mem_free())
    gc.collect()
            
    # Publicamos el mensaje
    mensaje=str(slider.get_value())
    client.publish(topic_pub, mensaje)
    print(f"Publicando {mensaje} en {topic_pub}")
    verde.off()
    time.sleep_ms(500)
    verde.on()
    gc.collect()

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

scr,slider,label,meter,linea=figurasmias.figura_slider(slider_event_cb)
lv.screen_load(scr)#lv.screen_load(scr)
gc.collect()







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
        print("Error al conectar mqtt. Reiniciando...")
        machine.reset()

# 3. Programa Principal
client = conectar_mqtt()

pir.irq(trigger=machine.Pin.IRQ_RISING, handler=handle_interrupt)#habilita interrupcion por pin fisico

while True:
    try:
        # Simulamos una lectura de sensor
        mensaje = b"....." 
        
        print(f"Publicando {mensaje} en {topic_pub}")
        print("Free RAM:", gc.mem_free())
        # Publicamos el mensaje
        client.publish(topic_pub, mensaje)
        verde.off()
        time.sleep_ms(500)
        verde.on()
        
        time.sleep(10)
        
    except OSError as e:
        print("DESCONECTADO!!!")
        time.sleep(5)
        break
        #client = conectar_mqtt()

