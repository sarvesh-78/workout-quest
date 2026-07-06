import cv2
import mediapipe as mp

from pose.pose_detector import PoseDetector

drawing_utils = mp.tasks.vision.drawing_utils


def main():
    detector = PoseDetector()

    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()

        if not success:
            break

        result = detector.detect(frame)

        if result.pose_landmarks:

            drawing_utils.draw_landmarks(
                image=frame,
                landmark_list=result.pose_landmarks[0],
                connections=mp.tasks.vision.PoseLandmarksConnections.POSE_LANDMARKS
            )

        cv2.imshow("FitnessAI", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()