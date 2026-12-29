# MQTT_LVGL_microphyton
An application on CYD target  based on esp32- wroom, where  LVGL library v9.3   is used to control LCD touch screen and MQTT library is applied  to manage mqtt connection, all these characteristics is programmed in microphyton v1.24  
 
<table><tr><td><img width="1600" height="1200"  src="https://github.com/user-attachments/assets/222145ad-2adf-43cc-9e11-aa1aeec8caed"></td><td><img width="1600" height="1200" src="https://github.com/user-attachments/assets/32990f0f-845c-49f9-8ed4-5ed07d0a2de7"></td></tr></table> <em>Figure 1: Cheap yellow Display "CYD".</em>


The main idea is sending data over internet protocol MQTT , using the ESP32 internal Wi-Fi module as hardware. To select the data to send, the touchscreen included on the CYD board, is used as an interface. 

This project has been modified to solve several programming challenges along its delevopment, These include: implementation of the LVGL v9.3 library; implementation of the MQTT library; development of custom .py modules for managing Wi-Fi connections; integration of a physical button for a "connect/disconnect" function; configuration of an on-board LED to blink whenever data is sent; resolution of a RAM memory issue by reducing the screen-rendering buffer; and the implementation of a digital time-based filter to prevent false interrupts from the button.

the next image (figure 2) shows this interface: through a slider the user is able to modify the variable to send, also this variation is showed in a gauge widget
<img width="1365" height="999" alt="3 esp32" src="https://github.com/user-attachments/assets/c616dc2a-9838-449f-bc94-286ad1a12df5" /> <em>Figure 2: interface for modifying the variable.</em>

At the beginning of program it shows, in the touch screen,the instructions for starting the internet connection, to initiate it you must press the physical button located behind on the board (figure 3)
<img width="1600" height="1200" alt="WhatsApp Image 2026-12-29 at 12 13 31 AM" src="https://github.com/user-attachments/assets/50d5dd19-079b-4e04-8d7f-ecbb7b8c1609" /> <em>Figure 3: first screen with the instructions to connect.</em>

Once you pushed the button the esp32 send data to serial port to show the conection status. First, check whether the external interrupt is due to a push-button bounce; then, initiate a connection request to the local Wi-Fi network, allowing 10 seconds to receive a response from the router. If the connection fails, the program is set to restart automatically. Once connected to the local Wi-Fi network, the system proceeds to request a connection to the HiveMQ MQTT broker. This entire process is described within the red box in Figure 4. The same image shows the actions that take place once the connection has been established (within the yellow box): the system sends a message "..." to the MQTT broker every 10 seconds to keep the connection open, and if the user modifies the slider variable, the system sends that value to the broker.
<img width="1112" height="1030" alt="serial port" src="https://github.com/user-attachments/assets/aef7a7e1-c72d-4149-ab06-f0c53641eab5" /> <em>Figure 4: serial port messages.</em>

To disconnect the system from the mqtt broker, you must press the same button and the touch screen change again to the figure 3.

To verify whether a real internet connection exists, it uses an MQTT terminal on Android, which connects to a mobile network different from the Wi-Fi network used by the ESP32 board. Figure 5 is a screenshot of this Android MQTT terminal, showing the communications between the ESP32 and the MQTT broker.
<img width="1501" height="654" alt="WhatsApp Image 2026-12-29 at 1 41 16 AM" src="https://github.com/user-attachments/assets/3a40830a-3fd5-40c1-a325-b47a876d3aff" />
<img width="1541" height="970" alt="WhatsApp Image 2026-12-29 at 1 41 28 AM" src="https://github.com/user-attachments/assets/fb0030b1-ceb8-4a18-94d5-64e663aceb01" /> <em>Figure 5: messages sended via mqtt broker.</em>



```mermaid
flowchart LR
    subgraph Hardware [ESP32 CYD - 2.8" Touch]
        UI[Interfaz Gráfica LVGL] <--> Logic[Lógica MicroPython]
        Logic <--> WiFi[Cliente Wi-Fi / MQTT]
    end

    WiFi <-->|Publica / Suscribe<br/>Topics JSON| Broker((Broker MQTT))
    Broker <--> App[Dashboard / Cliente Remoto]
```



