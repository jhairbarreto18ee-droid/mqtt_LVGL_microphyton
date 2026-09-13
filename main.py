import lvgl as lv
import lv_utils
from display_driver import disp, disp_drv, touch
import machine
# import sys
# import asyncio
import os
import utime,time
import gc



#interrupt for touch (slider widget)
def slider_event_cb(evt):
    slider = evt.get_target_obj()

    # Refresh the text
    label.set_text(str(slider.get_value()))
    meter.set_line_needle_value(linea,70,(slider.get_value()))#tamaño de linea, valor en el medidor
    #label.set_text(str(lv_slider_get_value(slider)))
    #print("Free RAM:", gc.mem_free())
    gc.collect()



#screeen 1 config
scr = lv.obj()
#scr.add_state(lv.STATE.DISABLED) # Bloquea el touch en este objeto
scr.remove_flag(lv.obj.FLAG.CLICKABLE) #desactivar touch de este widget 
scr.set_style_bg_color(lv.palette_main(lv.PALETTE.GREEN),0)
scr.set_style_border_width(2, 0)
scr.set_style_border_color(lv.palette_main(lv.PALETTE.RED),0)




#meter config
meter=lv.scale(scr)
meter.remove_flag(lv.obj.FLAG.CLICKABLE)#desactivar touch de este widget 
meter.set_size(200, 200)
meter.set_mode(8) #round inner  0:BOTTON HORIZONTAL; 1:TOP HORIZONTAL; 2: VERTICAL RIGHT; 3 ROUND; 4:VERICAL LEFT:8:inner round
meter.set_style_bg_opa(0, 0)#,LV_OPA_COVER
meter.set_style_bg_color(lv.palette_main(lv.PALETTE.BLUE), 0)
meter.set_style_radius(0, 0)
meter.align(lv.ALIGN.CENTER, 0, 0)
#Set the texts' and major ticks' style (make the texts rotated)
meter.set_style_transform_rotation(100,2)#,LV_PART_INDICATOR
meter.set_style_translate_x(10, 2)
meter.set_style_length(30,2)
meter.set_style_radial_offset(30,2)
#Set the style of the minor ticks
meter.set_style_length(10,5)
meter.set_style_radial_offset(5,5)#5=LV_PART_ITEM
meter.set_style_line_opa(50,5)
#set ranges
meter.set_label_show(True)
meter.set_total_tick_count( 31)
meter.set_major_tick_every( 5)
meter.set_range( 10, 40)
meter.set_angle_range(270)
meter.set_rotation(135)
#selector
linea = lv.line(meter)
linea.set_style_line_width(4, 0)
linea.set_style_line_rounded(True, 0)#,LV_PART_MAIN=0
linea.set_style_line_color(lv.palette_main(lv.PALETTE.BLUE),0)
meter.set_line_needle_value(linea,70,0)#tamaño de linea, valor en el medidor.



#slider config
# Create a slider in the center of the display
slider = lv.slider(scr)
slider.set_width(200)                                              # Set the width
slider.align(lv.ALIGN.BOTTOM_MID, 0, -20)                           # Align to (LV_ALIGN_BOTTOM_MID,offset x, ofsset y).
slider.set_range(10,40)
slider.add_event_cb(slider_event_cb, lv.EVENT.VALUE_CHANGED, None) # Assign an event function
# Create a label below the slider
label = lv.label(scr)
label.remove_flag(lv.obj.FLAG.CLICKABLE) #desactivar touch de este widget 
label.set_text("0")
label.align_to(slider, lv.ALIGN.OUT_BOTTOM_MID, -150, -150)               # Align below the slider


lv.screen_load(scr)




    









