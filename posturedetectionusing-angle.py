
import cv2, math
import mediapipe as mp
mppose= mp.solutions.pose
mpdraw= mp.solutions.drawing_utils
pose=mppose.Pose()
cap=cv2.VideoCapture(0)

def calangle(a,b,c):
    ax, ay= a
    bx, by= b
    cx, cy= c
    angle= math.degrees(math.atan2(cy- by, cx, bx)- math.atan2(ay- by, ax-bx))
    return abs(angle)


while cap.isOpened():
    ret, frame= cap.read()
    if not ret:
        break
    frame= cv2.flip(frame, 1)

    rgbimage= cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    rgbimage.flags.writeable= False
    output= pose.process(rgbimage)
    rgbimage.flags.writeable= True
    frame= cv2.cvtColor(rgbimage, cv2.COLOR_RGB2BGR)
    try:
        #output.pose_landmarks:
        landmark= output.pose_landmarks.landmark
        #print(output.pose_landmarks.landmark)
        print(landmark[mppose.PoseLandmark])
        ear = [landmark[mppose.PoseLandmark.LEFT_EAR].x, landmark[mppose.PoseLandmark.LEFT_EAR].y]
        ahoulder = [landmark[mppose.PoseLandmark.LEFT_SHOULDER].x, landmark[mppose.PoseLandmark.LEFT_SHOULDER].y]
        hip = [landmark[mppose.PoseLandmark.LEFT_HIP].x, landmark[mppose.PoseLandmark.LEFT_HIP].y]
        h, w, d= frame.shape
    except:
        pass
    mpdraw.draw_landmarks(frame, output.pose_landmarks, mppose.POSE_CONNECTIONS)
    cv2.imshow('pose', frame)
    if cv2.waitKey(10) & 0xFF == 27:
        break
cap.release()
cv2.destroyAllWindows()