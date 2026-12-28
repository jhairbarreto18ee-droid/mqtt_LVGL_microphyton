# MQTT_LVGL_microphyton
An application on CYD target  based on esp32- wroom, where  LVGL library v9.3   is used to control LCD touch screen and MQTT library is applied  to manage mqtt connection, all these characteristics is programmed in microphyton v1.24  
 
<table><tr><td><img width="1600" height="1200" src="https://github.com/user-attachments/assets/222145ad-2adf-43cc-9e11-aa1aeec8caed"></td><td><img width="1600" height="1200" src="https://github.com/user-attachments/assets/32990f0f-845c-49f9-8ed4-5ed07d0a2de7"></td></tr></table>
ESP32 Cheap Yellow Display (CYD)

The main idea is sending data over internet protocol MQTT , using the ESP32 internal Wi-Fi module as hardware. To select the data to send, the touchscreen included on the CYD board, is used as an interface.

the next image shows this interface: through a slider the user is able to modify the variable to send, also this variation is showed in a gauge widget
<img width="1365" height="999" alt="3 esp32" src="https://github.com/user-attachments/assets/c616dc2a-9838-449f-bc94-286ad1a12df5" />
