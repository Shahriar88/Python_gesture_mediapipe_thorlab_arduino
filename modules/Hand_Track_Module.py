# -*- coding: utf-8 -*-

"""
https://www.youtube.com/watch?v=01sAkU_NvOY&list=PL9jZRDZXEdTGOvl9zagpHqbQ1UT-FOKo_&index=20
pip install opencv-python
pip install mediapipe
pip install cv2-tools
@author: Administrator
"""

import cv2
import mediapipe as mp
from time import sleep 
from time import time
import math


class Hand_detector():
    def __init__(self, mode=False, max_hands=2, det_conf=0.5, track_conf=0.5):
        self.mode=mode
        self.max_hands=max_hands
        self.det_conf=det_conf
        self.track_conf=track_conf
        
        # Initialize mediapipe hand and drawing
        self.mpHands=mp.solutions.hands
        self.hands=self.mpHands.Hands(
                static_image_mode=mode,
                max_num_hands=max_hands,
                min_detection_confidence=det_conf,
                min_tracking_confidence=track_conf)
        self.mpDraw=mp.solutions.drawing_utils
        
    def find_hands(self, img, draw=True): # draw=True draw lines
        # COnvert BGR to RGB
        imgRGB=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results=self.hands.process(imgRGB)
        
        #print(results.multi_hand_landmarks)  # Check whether detected any hand
        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                if draw:
                    self.mpDraw.draw_landmarks(img, handLms ,self.mpHands.HAND_CONNECTIONS)
        self.img=img            
        return img
    
    
                
    def find_lm(self, hand=0, draw= True): # Draw circle on Landmark
        #lm_list=Landmark
        lm_list=[]
        
        if self.results.multi_hand_landmarks:
            myhand=self.results.multi_hand_landmarks[hand]
        
            # idd= 0,1,2,3....20
            for idd, lm in enumerate(myhand.landmark):
                #print(idd,lm) # Get all 21 x,y,z
                h,w,c=self.img.shape
                cx,cy=int(lm.x*w), int(lm.y*h)
                #print(idd,cx,cy)
                lm_list.append([idd,cx,cy])
                
                if draw:
                    cv2.circle(self.img,(cx,cy),2,(255,0,255),cv2.FILLED)
        self.lm_list=lm_list
        
        return lm_list
    
    
    def get_angle(self, lm1,lm2,lm3): # Get angle of lm2
        x1,y1=self.lm_list[lm1][1],self.lm_list[lm1][2]
        x2,y2=self.lm_list[lm2][1],self.lm_list[lm2][2]
        x3,y3=self.lm_list[lm3][1],self.lm_list[lm3][2]
        angle=math.degrees((math.atan2(y1-y2, x1-x2)-math.atan2(y3-y2, x3-x2)))
        
        return angle
    
    def get_distance(self,lm1,lm2):
        x1,y1=self.lm_list[lm1][1],self.lm_list[lm1][2]
        x2,y2=self.lm_list[lm2][1],self.lm_list[lm2][2]
        distance=math.hypot(x2-x1,y2-y1)
        return distance
                         


if __name__ == '__main__':
    cap=cv2.VideoCapture(0,cv2.CAP_DSHOW)
    #cap.set(3,640)
    #cap.set(4,480)
    
    
    
    
    detector=Hand_detector(det_conf=0.7, track_conf=0.7)
    loop=1
    jog=0
    while (loop):
        success, img= cap.read()
        img=cv2.flip(img,1)
        img=detector.find_hands(img)
        lm_list=detector.find_lm()
        
        if len(lm_list)!=0:    
            d=detector.get_distance(9,12)
            print(d)
    
        cv2.imshow('Image',img)
        # Quit with Key= Q
        if cv2.waitKey(10) & 0xff == ord('q'):
            loop=0
            cap.release()
            cv2.destroyAllWindows()
            break