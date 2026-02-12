"""
Customized code from https://lnkd.in/gKvjJCm
https://opencv-python-tutroals.readthedocs.io/en/latest/py_tutorials/py_imgproc/py_contours/py_contour_features/py_contour_features.html

Shahriar The Great
"""
import cv2
#from cv2 import FONT_HERSHEY_SIMPLEX as FONT
from cv2 import FONT_HERSHEY_DUPLEX as FONT
import modules.Hand_Track_Module as HTM
import modules.TKinter_Thorlab_LTS_150 as THORLAB
from time import sleep
import serial


global width,height, p1,p2,p3,p4,p5,p6,p7,p9,p10,p11,p12,box1,box2,box3,box4
global thor_device1,arduino_01,arduino_01_state, func,port_thor,port_arduino,frame_copy
port_thor='COM3'
port_arduino='COM8'
#%%
def get_xy():
    global width,height, p1,p2,p3,p4,p5,p6,p7,p9,p10,p11,p12,box1,box2,box3,box4
    #draw box 
    x1=width//12  # x1=x3=x5 
    y1=height//6 # x2=x4=x6
    #x2=width//12*3
    y2=height//4
    
    mx,my=width//2, y1
    #mx2,my2=mx,height-my
    
    p1=(mx-x1,my) # same y=height
    p2=(mx,my) # same y=height
    p3=(mx+x1,my) # same y=height
    
    p4=(p1[0],y2) # same y=height
    p5=(mx,y2) # same y=height
    p6=(mx+x1,y2) # same y=height
    
    p10=(p1[0],height-y1)
    #p8
    p12=(mx+x1,p10[1])
    
    
    p7=(p1[0], p10[1]-(y2-y1))
    #p11=()
    p9=(p3[0],p7[1] )
    
    
    box1=(mx-x1+8,(y1+y2)//2)
    box2=(mx+10,(y1+y2)//2)
    box3=(mx-x1+10,y2+100)
    box4=(p7[0]+10,p7[1]+30)
 

#%% Frame Design
def frame_work(frame):
    global width,height, p1,p2,p3,p4,p5,p6,p7,p9,p10,p11,p12,box1,box2,box3,box4
    global func,frame_copy
    # show the frame to our screen
    print(func)
    frame_copy = frame.copy()
    #draw box 
    
    font_size=0.5
    
    frame_copy = cv2.rectangle(frame_copy,p1,p5,(255,0,0),func[1])
    cv2.putText(frame_copy,'Motor',box1,FONT,font_size,(51,255,67))

    frame_copy = cv2.rectangle(frame_copy,p2,p6,(255,0,0),func[3])
    cv2.putText(frame_copy,'Rail',box2,FONT,font_size,(51,255,67))
    #>>>

    frame_copy = cv2.rectangle(frame_copy,p4,p9,(0,0,255),func[5])
    cv2.putText(frame_copy,'No Action',box3,FONT,font_size,(51,255,67))

    frame_copy = cv2.rectangle(frame_copy,p7,p12,(0,0,255),func[6])
    cv2.putText(frame_copy,'Stop',box4,FONT,font_size,(51,255,67))    

    #display final frame    
    cv2.imshow("Frame", frame_copy)
    
    
    
    
def func_selection(land_mark):
    global width,height, p1,p2,p3,p4,p5,p6,p7,p9,p10,p11,p12,box1,box2,box3,box4
    global thor_device1,arduino_01,arduino_01_state,func
    x,y=land_mark[1],land_mark[2]
   
    if x>=p1[0] and x<p2[0] and y>=p1[1] and y<=p4[1]: # Box1 Motor
        if func[1]!=-1:
            func[3]=0
            func[6]=0
            func[1]=-1
        print('Box1')
    elif x>=p2[0] and x<=p3[0] and y>=p1[1] and y<=p4[1]: # Box2 Rail
        if func[2]!=-1:
            func[1]=0
            func[6]=0
            func[3]=-1

            
        print('Box2')
    elif x>=p1[0] and x<=p3[0] and y>p4[1] and y<=p7[1]: # Box3 Neutral            
        print('Box3')
    elif x>=p7[0] and x<=p9[0] and y>p7[1] and y<=p10[1]: # Box4 Stop
        if func[4]!=-1:
            func[1]=0
            func[3]=0
            func[6]=-1
            if func[2]!=0:
                try:
                    func[2]=0
                    arduino_01.write(bytes('0', 'utf-8')) # Stop Clock
                    sleep(0.1)
                except:
                    print('Failed Motor off')
        print('Box4')
    
    
    
    elif func[1]==-1: # Motor Function
        if x<p1[0] and func[2]!=1:
            try:
                arduino_01.write(bytes('0', 'utf-8')) #'stop'
                sleep(1)
                arduino_01.write(bytes('2', 'utf-8')) #'aclock'
                func[2]=1
                print('Motor Anti Clockwise')
                sleep(0.1)
            except:
                print('Motor Failed Anti Clockwise')
                
        elif x>p3[0] and func[2]!=2:
            try:
                arduino_01.write(bytes('0', 'utf-8')) #'stop'
                sleep(1)
                arduino_01.write(bytes('1', 'utf-8')) #'aclock'
                func[2]=2
                print('Motor Clockwise')
                sleep(0.1)
            except:
                print('Motor Failed Clockwise')
    
    
    elif func[3]==-1: # THorlab Function
        if x<p1[0]:
            try:
                thor_device1.work_jog_f()
                print('Rail Forward')
            except:
                print('Rail Forward Failed')
        elif x>p3[0]:
            try:
                thor_device1.work_jog_r()
                print('Rail Backward')
            except:
                print('Rail Backward Failed')
        
    #             thor_device1.work_jog_f()
     #           thor_device1.stop_soft()
      #          thor_device1.work_jog_r()
       #         thor_device1.work_home()
                         
    else:
        print('No Box')
    sleep(0.1)

def thor_lab():
    global thor_device1,port_thor
    try:        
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
    try:
        arduino_01 = serial.Serial(port_arduino, baud)
        print('Arduino_01 Connected')
    except:
        print('Arduino_01 not connected')
    arduino_01_state=0
    sleep(2)

#%% Initialize everything
#height=480; width=640; dim = (width, height)
height=960; width=1280; dim = (width, height)
height=720; width=960; dim = (width, height)

# Frame Symbol Points...
#Staring the webcam
video = cv2.VideoCapture(1)
# allow the camera or video file to warm up
sleep(2.0)
thor_lab()
arduino_init()
get_xy()
detector=HTM.Hand_detector(det_conf=0.7, track_conf=0.7)
arduino_01_state=0
func=[0]*7
#%% keep looping
loop=1
pic=1
while loop:
    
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
        name=str(pic)+'.jpg'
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


