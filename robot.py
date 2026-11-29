import cv2
import numpy as np
DIGIT_GRAY_THRESH = 180 
RED_DIFF_THRESH = 30     
def extract_white_digits_mask(image):
    frame=cv2.resize(image, (762, 600))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced_gray = clahe.apply(gray)
    _,mask = cv2.threshold(enhanced_gray, DIGIT_GRAY_THRESH, 255, cv2.THRESH_BINARY)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)    
    return mask
def extract_red_bars_mask(frame):
    b, g, r = cv2.split(frame)    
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
    def __init__(self,minarea,maxarea,minaspect,maxaspect):
        self.minarea=minarea
        self.maxarea=maxarea
        self.minaspect=minaspect
        self.maxaspect=maxaspect
    def find_contours(self,mask):
        self.vaild_outline=[]
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            area=cv2.contourArea(cnt)
            x,y,w,h=cv2.boundingRect(cnt)
            if self.minarea<area<self.maxarea and w>0 and h>0:
                self.aspect=float(h)/w
                if self.minaspect< self.aspect<self.maxaspect:
                    self.vaild_outline.append({'x':x,'y':y,'w':w,'h':h,'cx':x+w//2,'cy':y+h//2})
valid_combinations=[]
class red_bar(detector):
    def __init__(self,red_mask):
        self.minarea=100
        self.maxarea=5000
        self.minaspect=1.5
        self.maxaspect=10.0
        self.Y_TOLERANCE_PX = 40        
        self.DIMENSION_ERR_RATE = 0.25 
        self.vaild_outline=[]
        self.vaild_combinations=[]
    def findContours(self,red_mask):
        for i in range(len(self.vaild_outline)):
            for j in range(i + 1, len(self.vaild_outline)):
                bar1 = self.vaild_outline[i]
                bar2 = self.vaild_outline[j]            
                if abs(bar1['cy'] - bar2['cy']) > self.Y_TOLERANCE_PX:
                    continue 
                h_diff = abs(bar1['h'] - bar2['h']) / max(bar1['h'], bar2['h'])
                w_diff = abs(bar1['w'] - bar2['w']) / max(bar1['w'], bar2['w'])
                if h_diff > self.DIMENSION_ERR_RATE or w_diff > self.DIMENSION_ERR_RATE:
                    continue           
                left_bar, right_bar = (bar1, bar2) if bar1['cx'] < bar2['cx'] else (bar2, bar1)
                if (left_bar['x'] + left_bar['w']) >= right_bar['x']:
                    continue
                self.vaild_combinations.append((left_bar, right_bar))


class white_digit(detector):
    def __init__(self,digit_mask,red_bar):
        self.digit_mask=digit_mask
        self.red_bar=red_bar
        self.minarea=80
        self.maxarea=8000
        self.minaspect=0.5
        self.maxaspect=2.0
        self.vaild_outline=[]
    def findContours(self,frame,digit_mask):
        result_img=frame.copy()
        valid_combinations = [] 
        for left_bar, right_bar in self.red_bar.vaild_combinations:
            digits_in_middle = []  
        for digit in self.vaild_outline:
            if (left_bar['x'] +left_bar['w'] < digit['cx'] < right_bar['x']):
                    digits_in_middle.append(digit)            
            
            if len(digits_in_middle) != 1:
                continue                
            target_digit = digits_in_middle[0]            
            if target_digit['h'] <= left_bar['h']*0.7 or target_digit['h'] <= right_bar['h']*0.7:
                continue


            draw_x_min = left_bar['x']
            draw_x_max = right_bar['x'] + right_bar['w']           
            draw_y_min = target_digit['y']
            draw_y_max = target_digit['y'] + target_digit['h']
            cv2.rectangle(result_img, (draw_x_min, draw_y_min), (draw_x_max, draw_y_max), (0, 255, 0), 2)          
            cv2.rectangle(result_img, (left_bar['x'], left_bar['y']), (left_bar['x']+left_bar['w'], left_bar['y']+left_bar['h']), (0, 0, 255), 2)   
            cv2.rectangle(result_img, (right_bar['x'],right_bar['y']), (right_bar['x']+right_bar['w'], right_bar['y']+right_bar['h']), (0, 255, 0), 2)
            cv2.rectangle(result_img, (target_digit['x'], target_digit['y']), (target_digit['x']+target_digit['w'], target_digit['y']+target_digit['h'])
            valid_combinations.append((left_bar,right_bar, target_digit))
            
        return result_img, valid_combinations             


if __name__ == '__main__':
    img_path = 'rm1.png' 
    image = cv2.imread(img_path)
    frame=cv2.resize(image, (762, 600))
    red_mask = extract_red_bars_mask(frame)
    digit_mask = extract_white_digits_mask(frame)     
    rb = red_bar(red_mask)
    rb.find_contours(red_mask)      
    rb.findContours(red_mask) 
    wd = white_digit(digit_mask, rb)
    wd.find_contours(digit_mask)    
    result_img, combos = wd.findContours(frame, digit_mask)




    cv2.imshow('Result', result_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


    
