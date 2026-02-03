from machine import Pin, I2C
from lib.ssd1306 import SSD1306_I2C
import framebuf
import time
import re
import random

WIDTH = 128
HEIGHT = 64

display = None
btn_next = None

animations_list = []
animation_frames = []
animation_frames_order = []
animation_frame_delay = 0

def setup():
    global display, btn_next

    # initialize display and buttons
    i2c = I2C(1, scl = Pin(27), sda = Pin(26), freq=400000)
    display = SSD1306_I2C(WIDTH, HEIGHT, i2c)
    btn_next = Pin(8, Pin.IN, Pin.PULL_UP)

    # button event handlers
    # btn_next.when_released = set_next_animation
    btn_next.irq(trigger=Pin.IRQ_FALLING, handler=set_next_animation)

  
def parse_manifest():
    global animations_list
    
    # Input text (you can also load it from a file)
    with open("manifest.txt", "r", encoding="utf-8") as f:
      data = f.read()

    # Use regex to extract all "Name:" fields
    for line in data.split('\n'):
      m = re.match(r'Name:\s*(.+)', line)
      if m:
          # Remove \r and add /rootdir/ prefix
          clean_name = m.group(1).strip('\r\n')  # removes \r and \n safely
          animations_list.append('/dolphin_selected_min/' + clean_name)

def parse_meta(animation_dir):
    global animation_frames_order, animation_frame_delay
    animation_frames_order = []
    animation_frame_delay = 0
    
    
    with open(animation_dir+"/meta.txt", "r", encoding="utf-8") as f:
        file_data = f.read()

    for line in file_data.split('\n'):
        frame_order = re.match(r'Frames order:\s*(.+)', line)
        frame_rate = re.match(r'Frame rate:\s*(.+)', line)
        if frame_order:
            clean_data = frame_order.group(1).strip('\r\n')
            animation_frames_order = [int(x) for x in clean_data.split()]
        if frame_rate:
            clean_data = frame_rate.group(1).strip('\r\n') 
            animation_frame_delay = 1000/float(clean_data)

def load_frames(animation_name):
    global animation_frames, animation_frames_order
    animation_frames = []
    
    for n in range(len(animation_frames_order)):
        frame_index = animation_frames_order[n]
        with open(animation_name + '/frame_%s.pbm' % frame_index, 'rb') as f:  #open folder and image
            f.readline() # Magic number
            f.readline() # Dimensions
            data = bytearray(f.read())
        
        for i in range(len(data)):
            data[i] ^= 0xFF 
        fbuf = framebuf.FrameBuffer(data, 128, 64, framebuf.MONO_HLSB) #adjust accordingly the width and height
        animation_frames.append(fbuf)

def load_animation(animation_name):
    parse_meta(animation_name)
    load_frames(animation_name)

def set_next_animation(pin):
    global animations_list
  
    rand = random.randint(0, len(animations_list)-1)
    load_animation(animations_list[rand])

def animation_loop():
    global animation_frames, animation_frame_delay, animation_frames_order
    while True: 
        for frame_index in animation_frames_order:
            try:
                frame = animation_frames[frame_index]
                display.blit(frame, 0, 0)
                display.show()
                time.sleep(animation_frame_delay/1000.0)
            except IndexError:
                continue
    
    
setup()
parse_manifest()
load_animation(animations_list[0])
animation_loop()




