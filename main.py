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
boton_conect= False

ultimo_tiempo = 0
DEBOUNCE_MS = 1000 # 50ms,Tiempo de espera en milisegundos para antirebote de boton fisico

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
    client.publish(security.WIFImanager_topic, mensaje)
    print(f"Publicando {mensaje} en {security.WIFImanager_topic}")
    verde.off()
    time.sleep_ms(50)
    verde.on()
    gc.collect()

#fucion de interrupcion externa
def handle_interrupt(pir):
    global ultimo_tiempo
    tiempo_actual = time.ticks_ms()
    
    # Verifica si ha pasado suficiente tiempo desde la última pulsación válida
    if time.ticks_diff(tiempo_actual, ultimo_tiempo) > DEBOUNCE_MS:
        ultimo_tiempo = tiempo_actual
        print("¡Botón presionado sin rebote!")
        global boton_conect
        boton_conect = not boton_conect
        
        if not boton_conect: # si boton_conect==0, entonces desconectalo
            global client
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

        if boton_conect: # si boton_conect==1, entonces conectalo
        
        # Uso de la función wifi manager para conectarse
            print('red de enlace:',security.WIFImanager_SSID)
            wifi_manager.conectar_wifi(security.WIFImanager_SSID,security.WIFImanager_PASS)
        
            # 2. Configuración MQTT
            mqtt_server = security.WIFImanager_brokermqtt
            client_id =security.WIFImanager_mqttid#hexlify(machine.unique_id()) # Generamos ID único basado en la MAC
            print('client_id:',client_id )
            #topic_pub = security.WIFImanager_topic
        
            def conectar_mqtt():
                try:
                    print(f"Conectando a Broker {mqtt_server}...")
                    global client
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
gauge= False
scr,slider,label,meter,linea=figurasmias.figura_slider(slider_event_cb)
scr0,label1=figurasmias.text_box()

while True:
    try:
        if boton_conect: # si boton_conect==1
            if not gauge:# si el la primera vez 
                
                lv.screen_load(scr)#lv.screen_load(scr)
                gauge= True

            # Simulamos una lectura de sensor
            mensaje = b"....." 
            
            print(f"Publicando {mensaje} en {security.WIFImanager_topic}")
            print("Free RAM:", gc.mem_free())
            # Publicamos el mensaje
            client.publish(security.WIFImanager_topic, mensaje)# publish(topic, message)
            verde.off()
            time.sleep_ms(50)
            verde.on()
            gc.collect()
            
        if not boton_conect:
            gauge= False
            print("Pulsa boton para iniciar conexion")
            
            lv.screen_load(scr0)#lv.screen_load(scr)
            gc.collect()
        time.sleep(10)
        
    except OSError as e:
        print("error al publicar en mqtt!!!")
        time.sleep(10)
        break
        #client = conectar_mqtt()





