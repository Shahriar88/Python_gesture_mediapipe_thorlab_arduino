"""
Customized code from https://lnkd.in/gKvjJCm
https://opencv-python-tutroals.readthedocs.io/en/latest/py_tutorials/py_imgproc/py_contours/py_contour_features/py_contour_features.html

Shahriar The Great
"""
import cv2
from cv2 import FONT_HERSHEY_SIMPLEX as FONT
import modules.Hand_Track_Module as HTM
import modules.TKinter_Thorlab_LTS_150 as THORLAB
from time import sleep
import serial


global width,height, x1,y1,x2,y2,x3,y3,x4,y4,x5,y5,x6,y6,xt1,yt1,xt2,yt2,xt3,yt3,xt1_1,x1_1,x2_1
global thor_device1,arduino_01,arduino_01_state, func,port_thor,port_arduino,frame_copy

cam=1
port_thor='COM3'
port_arduino='COM4'
#%%
def get_xy():
    global width,height, x1,y1,x2,y2,x3,y3,x4,y4,x5,y5,x6,y6,xt1,yt1,xt2,yt2,xt3,yt3,xt1_1,x1_1,x2_1, x7,y7,x8,y8,yt4
    #draw box 
    x1=width//12  # x1=x3=x5 
    y1=height//6 # x2=x4=x6
    x2=width//12*3
    y2=height//4
    
    xt1=(x1+x2)//4+5 # text x  xt1=xt2=xt3
    yt1=(y1+y2)//2  # text y
    
   # dx1=x2-x1
    dy1=y2-y1
    
    #dx2=x3-x1
    dy2=yt1-y1
    #>>>
    
    
    x3=x1
    y3=y2+dy1
    x4=x2
    y4=y3+dy1
    
    xt2=xt1
    yt2=y3+dy2
    
    #>>>
    x5=x1
    y5=y4+dy1
    x6=x2
    y6=y5+dy1
    
    xt3=xt1
    yt3=y5+dy2
    
    xt1_1=width-3*xt1+18
    x1_1=width-x1
    x2_1=width-x2
    
    
    #>>>
    x7=x1
    y7=y6+dy1
    x8=x2
    y8=y7+dy1
    yt4=y7+dy2
    
    
    

#%% Frame Design
def frame_work(frame):
    global width,height, x1,y1,x2,y2,x3,y3,x4,y4,x5,y5,x6,y6,xt1,yt1,xt2,yt2,xt3,yt3,xt1_1,x1_1,x2_1, x7,y7,x8,y8,yt4
    global func,frame_copy
    # show the frame to our screen
    frame_copy = frame.copy()

    #draw box 
    frame_copy = cv2.rectangle(frame_copy,(x1,y1),(x2,y2),(255,0,0),func[0])
    cv2.putText(frame_copy,'Motor_Clock',(xt1, yt1),FONT,0.5,(0,255,0))

    frame_copy = cv2.rectangle(frame_copy,(x1_1,y1),(width-x2,y2),(255,0,0),func[3])
    cv2.putText(frame_copy,'Stage_Forw',(xt1_1, yt1),FONT,0.5,(0,255,0))
    #>>>

    frame_copy = cv2.rectangle(frame_copy,(x3,y3),(x4,y4),(0,0,255),func[1])
    cv2.putText(frame_copy,'Motor_Off',(xt2, yt2),FONT,0.5,(255,0,0))

    frame_copy = cv2.rectangle(frame_copy,(x1_1,y3),(width-x4,y4),(0,0,255),func[4])
    cv2.putText(frame_copy,'Stage_Off',(xt1_1, yt2),FONT,0.5,(255,0,0))
    #>>>
    
    frame_copy = cv2.rectangle(frame_copy,(x5,y5),(x6,y6),(0,255,0),func[2])
    cv2.putText(frame_copy,'Motor_AntiCl',(xt3, yt3),FONT,0.5,(0,0,255))

    frame_copy = cv2.rectangle(frame_copy,(x1_1,y5),(width-x6,y6),(0,255,0),func[5])
    cv2.putText(frame_copy,'Stage_Rev',(xt1_1, yt3),FONT,0.5,(0,0,255)) 
    
    frame_copy = cv2.rectangle(frame_copy,(x1_1,y7),(width-x6,y8),(165,180,165),func[6])
    cv2.putText(frame_copy,'Stage_Home',(xt1_1, yt4),FONT,0.5,(0,0,0)) 
    #>>>
    
    cv2.putText(frame_copy,'Use tip of index finger',(width//3, height//2),FONT,0.5,(255,255,0))    
    
    #display final frame    
    cv2.imshow("Frame", frame_copy)
    
    
    
def func_selection(land_mark):
    global width,height, x1,y1,x2,y2,x3,y3,x4,y4,x5,y5,x6,y6,xt1,yt1,xt2,yt2,xt3,yt3,xt1_1,x1_1,x2_1
    global thor_device1,arduino_01,arduino_01_state,func
    x,y=land_mark[1],land_mark[2]
   
    if x>=x1 and x<=x2: # Left Function
        if y>=y1 and y<=y2 and arduino_01_state!=1:
            try:
                arduino_01.write(bytes('1', 'utf-8')) #'clock'
                arduino_01_state=1
            except Exception as e:
                print(e)
            sleep(0.1)
            func[0]=-1
            print('Fun1')
        elif y>=y3 and y<=y4 and arduino_01_state!=2:
            try:
                arduino_01.write(bytes('0', 'utf-8')) #'stop'
                arduino_01_state=2
            except Exception as e:
                print(e)
            sleep(0.1)
            print('Fun2')
            func[1]=-1
            
        elif y>=y5 and y<=y6 and arduino_01_state!=3:
            try:
                arduino_01.write(bytes('2', 'utf-8')) #'aclock'
                arduino_01_state=3
            except Exception as e:
                print(e)
            sleep(0.1)
            print('Fun3')
            func[2]=-1
    elif x<=x1_1 and x>=x2_1: # Right Function thorlab
        if y>=y1 and y<=y2:
            try:
                thor_device1.work_jog_f()
            except:
                pass
            print('Fun4')
            func[3]=-1
            
        elif y>=y3 and y<=y4:
            try:
                thor_device1.stop_soft()
            except:
                pass
            print('Fun5')
            func[4]=-1
        elif y>=y5 and y<=y6:
            try:
                thor_device1.work_jog_r()
            except:
                pass
            print('Fun6')
            func[5]=-1
        
        elif y>=y7 and y<=y8:
            try:
                thor_device1.work_home()
            except:
                pass
            print('Fun7')
            func[6]=-1
        
                        
    else:
        print('No Button')
    sleep(0.1)

def thor_lab():
    global thor_device1,port_thor
    try:        
        port_thor='COM5'
        baud=115200
        dest=1
        source=80
        chan_ident=1
        
        thor_device1=THORLAB.thorlab_lin_stage_LTS_150(portn=port_thor, baud=baud, dest=dest, source=source, chan_ident=chan_ident)
        thor_device1.initialize()
        thor_device1.update()
        sleep(2)
    except:
        print('Thorlab linear stage not connected')
        
def arduino_init():
    global arduino_01,arduino_01_state,port_arduino
    baud=9600
    port_arduino='COM4'
    try:
        arduino_01 = serial.Serial(port_arduino, baud)
        print('Arduino_01 Connected')
    except:
        print('Arduino_01 not connected')
    arduino_01_state=0
    sleep(2)

#%% Initialize everything
#height=480; width=640; dim = (width, height)
height=720; width=960; dim = (width, height)
# Frame Symbol Points...
#Staring the webcam
video = cv2.VideoCapture(cam)
# allow the camera or video file to warm up
sleep(2.0)
thor_lab()
arduino_init()
get_xy()
detector=HTM.Hand_detector(det_conf=0.7, track_conf=0.7)
arduino_01_state=0

pic=1
#%% keep looping
loop=1
while loop:
    func=[1]*7
    # grab the current frame
    _,frame = video.read()
    #video frame was flipped horizontally.
    frame = cv2.flip(frame,1);
    frame = cv2.resize(frame, dim, interpolation = cv2.INTER_AREA) # Optional
    
    img=detector.find_hands(frame)
    lm_list=detector.find_lm()
    try:
        print('Tip of index:', lm_list[8])
        func_selection(lm_list[8])
    except:
        print('No Index')
    
    
    frame_work(img)
    
    
    
    key = cv2.waitKey(10) & 0xFF  # Using only Single Byte
    # if the 'q' key is pressed, stop the loop
    if key == ord("p") or key == ord("P"):
        name=str(pic)+'t1.jpg'
        cv2.imwrite(name, frame_copy)
        pic+=1
        
    key = cv2.waitKey(10) & 0xFF  # Using only Single Byte
    # if the 'q' key is pressed, stop the loop
    if key == ord("q") or key == ord("Q"):
        loop=0
        break
    
video.release()
# close all windows
cv2.destroyAllWindows()
try:
    arduino_01.close()
    print('Arduino Disconnected')
except:
    print('Arduino Disconnect Failed')
    

try:
    thor_device1.disconnect()
    print('Rail Disconnected')
except:
    print('Rail Disconnect Failed') 

