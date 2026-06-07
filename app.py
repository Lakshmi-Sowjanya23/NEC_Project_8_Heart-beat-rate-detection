from flask import Flask, render_template, Response, jsonify
import cv2

from utils.camera import get_camera
from utils.face_detector import detect_faces
from utils.eye_detector import detect_eyes

from utils.signal_processor import (
    extract_green_signal,
    update_signal_buffer
)

from utils.bpm_estimator import (
    estimate_bpm,
    smooth_bpm
)

from utils.confidence_calculator import (
    calculate_accuracy
)

from utils import data_store


app = Flask(__name__)

camera = get_camera()


def generate_frames():

    while True:

        success, frame = camera.read()

        if not success:
            break

        faces = detect_faces(frame)

        for (x, y, w, h) in faces:

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            face_roi = frame[y:y+h, x:x+w]

            eyes = detect_eyes(face_roi)

            for (ex, ey, ew, eh) in eyes:

                cv2.rectangle(
                    face_roi,
                    (ex, ey),
                    (ex + ew, ey + eh),
                    (255, 0, 0),
                    2
                )

                eye_roi = face_roi[
                    ey:ey+eh,
                    ex:ex+ew
                ]

                green_value = extract_green_signal(
                    eye_roi
                )

                if green_value is not None:

                    signal = update_signal_buffer(
                        green_value
                    )

                    raw_bpm, frequency = estimate_bpm(signal)

                    bpm = smooth_bpm(raw_bpm)

                    accuracy = calculate_accuracy(bpm)

                    if bpm == 0:
                        status = "Calculating"

                    elif bpm < 60:
                        status = "LOW"

                    elif bpm <= 100:
                        status = "NORMAL"

                    else:
                        status = "HIGH"

                    data_store.bpm = bpm
                    data_store.frequency = frequency
                    data_store.accuracy = accuracy
                    data_store.status = status

                    if bpm > 0:

                        data_store.bpm_history.append(
                            bpm
                        )

                        if len(data_store.bpm_history) > data_store.MAX_HISTORY:
                            data_store.bpm_history.pop(0)

        _, buffer = cv2.imencode(
            '.jpg',
            frame
        )

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )


@app.route('/')
def index():
    return render_template(
        'index.html'
    )


@app.route('/video_feed')
def video_feed():

    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


@app.route('/data')
def data():

    return jsonify(
        {
            "bpm": data_store.bpm,
            "frequency": data_store.frequency,
            "accuracy": data_store.accuracy,
            "status": data_store.status,
            "history": data_store.bpm_history
        }
    )


if __name__ == '__main__':

    app.run(
        debug=True
    )