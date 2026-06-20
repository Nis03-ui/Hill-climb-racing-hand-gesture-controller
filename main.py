import cv2
import mediapipe as mp
import time
from directkeys import right_pressed,left_pressed
from directkeys import PressKey, ReleaseKey                 



break_key_pressed=left_pressed
accelerato_key_pressed=right_pressed

keyPressed = False
break_pressed=False
accelerator_pressed=False
key_count=0
key_pressed=0

time.sleep(2.0)
current_key_pressed = set()


# Initialize MediaPipe Hands
mp_draw = mp.solutions.drawing_utils
mp_hand = mp.solutions.hands
tipIds=[4,8,12,16,20]

# Initialize Webcam
video = cv2.VideoCapture(0)

# Set up the Hands model context
with mp_hand.Hands(min_detection_confidence=0.5, 
                   min_tracking_confidence=0.5) as hands:
    
    while True:
        ret, image = video.read()
        if not ret:
            print("Ignoring empty camera frame.")
            break

        # Flip the image horizontally for a later selfie-view display
        image = cv2.flip(image, 1)

        # Convert the BGR image to RGB
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # To improve performance, optionally mark the image as not writeable to
        # pass by reference.
        image.flags.writeable = False
        results = hands.process(image)

        # Draw the hand annotations on the image.
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        lmList=[]

        if results.multi_hand_landmarks:
            for hand_landmark in results.multi_hand_landmarks:
                
              
                for id,lm in enumerate(hand_landmark.landmark):
                     h,w,c=image.shape
                     cx,cy=int(lm.x*w),int(lm.y*h)
                     lmList.append([id,cx,cy])
                mp_draw.draw_landmarks(image,hand_landmark,mp_hand.HAND_CONNECTIONS)

                mp_draw.draw_landmarks(
                    image, 
                    hand_landmark, 
                    mp_hand.HAND_CONNECTIONS
                )
        fingers=[]
        if len(lmList) != 0:
         # Thumb
           if lmList[tipIds[0]][1] > lmList[tipIds[0]-1][1]:
              fingers.append(1)
           else:
              fingers.append(0)

           for id in range(1, 5):  # Index, Middle, Ring, Pinky
        # fingertip y < joint y means finger is up
            if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]:
             fingers.append(1)
            else:
             fingers.append(0)
            total=fingers.count(1)
            if total==0:
                    cv2.rectangle(image, (20, 300), (270, 425), (0, 255, 0), cv2.FILLED)
                    cv2.putText(image, "BRAKE", (45, 375), cv2.FONT_HERSHEY_SIMPLEX,
                    2, (255, 0, 0), 5)
                    PressKey(break_key_pressed)
                    break_pressed=True
                    current_key_pressed.add(break_key_pressed)
                    key_pressed=break_key_pressed
                    keyPressed = True
                    key_count=key_count+1

            elif total==5:
                cv2.rectangle(image, (20, 300), (270, 425), (0, 255, 0), cv2.FILLED)
                cv2.putText(image, "  GAS", (45, 375), cv2.FONT_HERSHEY_SIMPLEX,
                    2, (255, 0, 0), 5)
                PressKey(accelerato_key_pressed)
                key_pressed=accelerato_key_pressed
                accelerator_pressed=Trueecho "# Hill-climb-racing-hand-gesture-controller" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Nis03-ui/Hill-climb-racing-hand-gesture-controller.git
git push -u origin mainecho "# Hill-climb-racing-hand-gesture-controller" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Nis03-ui/Hill-climb-racing-hand-gesture-controller.git
git push -u origin main
                keyPressed = True
                current_key_pressed.add(accelerato_key_pressed)
                key_count=key_count+1

            # if lmList[8][2]<lmList[6][2]:
            #     print("Open")
            # else:
            #     print('Close')


        # Display the resulting frame
        cv2.imshow("Frame", image)

        # Exit when 'q' is pressed
        k = cv2.waitKey(1)
        if k == ord('q'):
            break

# Release resources
video.release()
cv2.destroyAllWindows()
