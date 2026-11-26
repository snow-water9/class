import cv2
import numpy as np
DIGIT_GRAY_THRESH = 180 
RED_DIFF_THRESH = 30     

def extract_white_digits_mask(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced_gray = clahe.apply(gray)
    _,mask = cv2.threshold(enhanced_gray, DIGIT_GRAY_THRESH, 255, cv2.THRESH_BINARY)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)    
    return mask
def extract_red_bars_mask(image):
    b, g, r = cv2.split(image)    
    r_int = r.astype(np.int16)
    g_int = g.astype(np.int16)
    b_int = b.astype(np.int16)    
    max_gb = np.maximum(g_int, b_int)
    diff = r_int - max_gb   
    diff = np.clip(diff, 0, 255).astype(np.uint8)    
    _, mask = cv2.threshold(diff, RED_DIFF_THRESH, 255, cv2.THRESH_BINARY)    
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (13, 13))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)   
    return mask

class detector:
    def __int__(self,contours,minarea,maxarea,minaspect,maxaspect):
        self.contours=contours
        self.minarea=minarea
        self.maxarea=maxarea
        self.minaspect=minaspect
        self.maxaspect=maxaspect

    def find_contours(self,image):
        vaid_list=[]
        for cnt in self.contours:
            area=cv2.contourArea(cnt)
            x,y,w,h=cv2.boundingRect(cnt)
            if self.minarea<area<self.maxarea and w>0 and h>0:
                aspect=float(h)/w
                if self.minaspect<self.maxaspect:
                    vaid_list.append({'x':x,'y':y,'w':w,'h':h,'cx':x+w//2,'cy':y+h//2})

valid_combinations = []
class red_bar(detector):
    def __int__(self):
        self.minarea=100
        self.maxarea=5000
        self.minaspect=1.5
        self.maxaspect=10.0
    def findcontours(self,image,red_mask):
        result_img = image.copy()
        self.contours, _ = cv2.findContours(red_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        return 0
class white_dight(detector):
    def __int__(self):
        self.minarea=80
        self.maxarea=8000
        self.minaspect=0.5
        self.maxaspect=2.0
    def findContours(self,image,digit_mask):
        result_img = image.copy()        
        self.contours, _ = cv2.findContours(digit_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        return 0