"""
Customized code from https://lnkd.in/gKvjJCm
https://opencv-python-tutroals.readthedocs.io/en/latest/py_tutorials/py_imgproc/py_contours/py_contour_features/py_contour_features.html

Shahriar The Great
"""
import cv2
from cv2 import FONT_HERSHEY_SIMPLEX as FONT
import Hand_Track_Module as HTM
from time import sleep


global width,height, x1,y1,x2,y2,x3,y3,x4,y4,x5,y5,x6,y6,xt1,yt1,xt2,yt2,xt3,yt3,xt1_1,x1_1,x2_1
#%%
def get_xy():
    global width,height, x1,y1,x2,y2,x3,y3,x4,y4,x5,y5,x6,y6,xt1,yt1,xt2,yt2,xt3,yt3,xt1_1,x1_1,x2_1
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
    

#%% Frame Design
def frame_work(frame):
    global width,height, x1,y1,x2,y2,x3,y3,x4,y4,x5,y5,x6,y6,xt1,yt1,xt2,yt2,xt3,yt3,xt1_1,x1_1,x2_1
    # show the frame to our screen
    frame_copy = frame.copy()

    #draw box 
    frame_copy = cv2.rectangle(frame_copy,(x1,y1),(x2,y2),(255,0,0),1)
    cv2.putText(frame_copy,'Motor_Clock',(xt1, yt1),FONT,0.5,(255,0,0))

    frame_copy = cv2.rectangle(frame_copy,(x1_1,y1),(width-x2,y2),(255,0,0),1)
    cv2.putText(frame_copy,'Stage_Forw',(xt1_1, yt1),FONT,0.5,(255,0,0))
    #>>>

    frame_copy = cv2.rectangle(frame_copy,(x3,y3),(x4,y4),(0,0,255),1)
    cv2.putText(frame_copy,'Motor_Off',(xt2, yt2),FONT,0.5,(0,0,255))

    frame_copy = cv2.rectangle(frame_copy,(x1_1,y3),(width-x4,y4),(0,0,255),1)
    cv2.putText(frame_copy,'Stage_Off',(xt1_1, yt2),FONT,0.5,(0,0,255))
    #>>>
    
    frame_copy = cv2.rectangle(frame_copy,(x5,y5),(x6,y6),(0,255,0),1)
    cv2.putText(frame_copy,'Motor_Off',(xt3, yt3),FONT,0.5,(0,255,0))

    frame_copy = cv2.rectangle(frame_copy,(x1_1,y5),(width-x6,y6),(0,255,0),1)
    cv2.putText(frame_copy,'Stage_Off',(xt1_1, yt3),FONT,0.5,(0,255,0))    
    #>>>
    #display final frame    
    cv2.imshow("Frame", frame_copy)
    
def func_selection(land_mark):
    global width,height, x1,y1,x2,y2,x3,y3,x4,y4,x5,y5,x6,y6,xt1,yt1,xt2,yt2,xt3,yt3,xt1_1,x1_1,x2_1
    x,y=land_mark[1],land_mark[2]
    if x>=x1 and x<=x2: # Left Function
        if y>=y1 and y<=y2:
            print('Fun1')
        elif y>=y3 and y<=y4:
            print('Fun2')
        elif y>=y5 and y<=y6:
            print('Fun3')
            
    elif x<=x1_1 and x>=x2_1: # Right Function
        if y>=y1 and y<=y2:
            print('Fun4')
        elif y>=y3 and y<=y4:
            print('Fun5')
        elif y>=y5 and y<=y6:
            print('Fun6')
                        
    else:
        print('No Button')
    sleep(0.1)

#%%
height=480; width=640; dim = (width, height)
# Frame Symbol Points...
#Staring the webcam
video = cv2.VideoCapture(0)
# allow the camera or video file to warm up
sleep(2.0)
get_xy()
detector=HTM.Hand_detector(det_conf=0.7, track_conf=0.7)
#%% keep looping
loop=1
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
    if key == ord("q") or key == ord("Q"):
        loop=0
        break
    
video.release()
# close all windows
cv2.destroyAllWindows()
