import cv2
import mediapipe as mp


class EyeTracker:

    def __init__(self):

        self.mp_face = mp.solutions.face_mesh

        self.face_mesh = self.mp_face.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

        self.cap = cv2.VideoCapture(0)

        self.frame = None
        self.iris = None
        self.frame_size = (640,480)

    def update(self):

        success, frame = self.cap.read()

        if not success:
            return None

        frame = cv2.flip(frame,1)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        result = self.face_mesh.process(rgb)

        self.iris = None

        if result.multi_face_landmarks:

            face = result.multi_face_landmarks[0]

            h,w,_ = frame.shape
            self.frame_size = (w,h)

            left = face.landmark[468]
            right = face.landmark[473]

            lx = int(left.x*w)
            ly = int(left.y*h)

            rx = int(right.x*w)
            ry = int(right.y*h)

            self.iris = (
                (lx+rx)//2,
                (ly+ry)//2
            )

            cv2.circle(frame,(lx,ly),4,(0,255,255),-1)
            cv2.circle(frame,(rx,ry),4,(0,255,255),-1)

        self.frame = frame

        return frame

    def release(self):

        self.cap.release()
