import cv2

eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_eye.xml"
)


def detect_eyes(face_roi):

    gray = cv2.cvtColor(
        face_roi,
        cv2.COLOR_BGR2GRAY
    )

    # Only search in upper half of face
    upper_face = gray[
        0:int(face_roi.shape[0] * 0.5),
        :
    ]

    eyes = eye_cascade.detectMultiScale(
        upper_face,
        scaleFactor=1.1,
        minNeighbors=8,
        minSize=(20, 20)
    )

    # Convert to list and sort left to right
    eyes = sorted(
        eyes,
        key=lambda eye: eye[0]
    )

    # Keep only two eyes
    eyes = eyes[:2]

    return eyes