#Set up dependencies
import pyautogui
import cv2
import numpy as np
import glob
import time
import mediapipe as mp
from enum import Enum
camera = cv2.VideoCapture(0)
fps = int(camera.get(cv2.CAP_PROP_FPS))
width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
screenW, screenH = pyautogui.size()
currMX, currMY = pyautogui.position()
pyautogui.FAILSAFE = True
mphands = mp.solutions.hands
hands = mphands.Hands(False)
mpDraw = mp.solutions.drawing_utils


print("setup complete")
pts = [(0,0)]*21
rpts = [(0,0)]*21
while(True):
	print("in loop")
	ret, image = camera.read()
	image= cv2.flip(image, 1)
	imgRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
	results = hands.process(imgRGB)
	
	if results.multi_hand_landmarks:
		for handLms in results.multi_hand_landmarks:
			for id, lm in enumerate(handLms.landmark):
				h, w, c = image.shape
				cx, cy = int(lm.x * w), int(lm.y * h)
				pts[id] = (cx, cy)
				rpts[id] = (lm.x*screenW, lm.y*screenH)
				print(id, cx, cy)
					
				if id == 0:
					x0,y0 = cx, cy
					cv2.circle(image, (cx, cy), 10, (255, 0, 255), cv2.FILLED)					
		
			if pts[4][1] < pts[2][1] and pts[8][1] < pts[5][1] and pts[12][1] < pts[10][1] and pts[16][1] < pts[14][1] and pts[20][1] < pts[18][1]:
				cv2.putText(image, "Upright palm out", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 0), 3)
				currGest = 0
				pyautogui.hotkey('esc') 
			if pts[4][1] > pts[10][1] and pts[8][1] < pts[6][1] and pts[12][1] > pts[10][1] and pts[16][1] > pts[14][1] and pts[20][1] > pts[18][1]:
				cv2.putText(image, "Index up", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 0), 3)
				currGest = 1
				pyautogui.moveTo(rpts[8][0], rpts[8][1])
			elif pts[4][1] > pts[10][1] and pts[8][1] > pts[6][1] and pts[12][1] < pts[10][1] and pts[16][1] > pts[14][1] and pts[20][1] > pts[18][1]:
				cv2.putText(image, "Middle up", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 0), 3)
				currGest = 2
				pyautogui.click(x=rpts[12][0],y=rpts[12][1], button='left')	
			elif pts[4][1] > pts[10][1] and pts[8][1] > pts[6][1] and pts[12][1] > pts[10][1] and pts[16][1] < pts[14][1] and pts[20][1] > pts[18][1]:
				cv2.putText(image, "Ring Up", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 0), 3)
				currGest = 3
			elif pts[4][1] > pts[10][1] and pts[8][1] > pts[6][1] and pts[12][1] > pts[10][1] and pts[16][1] > pts[14][1] and pts[20][1] < pts[18][1]:
				cv2.putText(image, "Pinky Up", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255,255,0),3)
				currGest = 4
				pyautogui.hotkey('ctrl','up')
			#elif pts[4][1] > pts[10][1] and pts[4][0] < pts[10][0] and pts[8][1] > pts[6][1] and pts[12][1] > pts[10][1] and pts[16][1] > pts[14][1] and pts[20][1] > pts[18][1]:
			#	cv2.putText(image, "BACK FIST", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255,255,0),3) 				
			#	currGest = 5
				
			elif pts[4][1] > pts[10][1] and pts[4][0] > pts[10][0] and pts[8][1] > pts[6][1] and pts[12][1] > pts[10][1] and pts[16][1] > pts[14][1] and pts[20][1] > pts[18][1]:
				cv2.putText(image, "FRONT FIST", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255,255,0),3)
				currGest = 6
				 
			elif  (pts[4][0] < pts[10][0] or pts[4][0] > pts[10][0] ) and (abs(pts[4][0]-pts[8][0])<75 and abs(pts[4][1]-pts[8][1])<75) and pts[12][1] > pts[10][1] and pts[16][1] > pts[14][1] and pts[20][1] > pts[18][1] and pts[4][1] < pts[12][1] and pts[8][1]<pts[12][1]:
				cv2.putText(image, "PINCH", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255,255,0),3)
				pyautogui.click()
			elif  (pts[4][0] < pts[10][0] or pts[4][0] > pts[10][0] ) and (abs(pts[4][0]-pts[8][0])<75 and abs(pts[4][1]-pts[8][1])<75) and  (abs(pts[8][0]-pts[12][0])<75 and abs(pts[8][1]-pts[12][1])<75)and pts[16][1] > pts[14][1] and pts[20][1] > pts[18][1] and pts[4][1] < pts[16][1] and pts[8][1]<pts[16][1]:
				cv2.putText(image, "2 FINGER PINCH", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255,255,0),3)
				pyautogui.dragTo(rpts[10][0],rpts[10][1], button='left')
			
			elif (pts[8][1] < pts[16][1]) and (pts[12][1] < pts[16][1]) and (pts[0][1] > pts[16][1]) and abs(pts[8][0]-pts[12][0])< 80 and (pts[16][1]< pts[0][1]):
				cv2.putText(image, "SCROLL UP", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255,255,0),3)
				pyautogui.scroll(10)  
			elif (pts[8][1] > pts[16][1]) and (pts[12][1] > pts[16][1]) and (abs(pts[8][0]-pts[12][0])<80) and ((pts[0][1] < pts[16][1]) or (pts[0][1] > pts[16][1])):
				cv2.putText(image, "SCROLL DOWN", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255,255,0),3)
				pyautogui.scroll(-10)

			else:
				cv2.putText(image, "NO GESTURE", (0, 25), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 0), 3)
				currGest = 420
			#cv2.rectangle(image,(pts[4][0], pts[4][1]),(pts[8][0],pts[8][1]),(255,0,255),cv2.FILLED)
						
				
			mpDraw.draw_landmarks(image, handLms, mphands.HAND_CONNECTIONS)
	#Show pic
	cv2.imshow("Viewport",image)
	
	if cv2.waitKey(33) == ord('q'):
		break
	
camera.release()
cv2.destroyAllWindows()
