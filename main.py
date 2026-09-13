import lvgl as lv
"""import lv_utils
from display_driver import disp, disp_drv, touch"""

import machine
import os
import utime,time
import gc
import figurasmias



#interrupt for touch (slider widget)
def slider_event_cb(evt):
    slider = evt.get_target_obj()

    # Refresh the text
    label.set_text(str(slider.get_value()))
    meter.set_line_needle_value(linea,70,(slider.get_value()))#tamaño de linea, valor en el medidor
    #label.set_text(str(lv_slider_get_value(slider)))
    #print("Free RAM:", gc.mem_free())
    gc.collect()




scr,slider,label,meter,linea=figurasmias.figura_slider(slider_event_cb)
lv.screen_load(scr)#lv.screen_load(scr)




    









