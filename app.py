from flask import Flask, render_template, Response
from VideoCapture import VideoCapture
from appFunctions import gen

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    return Response(
        gen(VideoCapture("static/videos/snow.mp4")), mimetype="multipart/x-mixed-replace; boundary=frame"
    )
    # return Response(
    #     gen(VideoCapture()), mimetype="multipart/x-mixed-replace; boundary=frame"
    # )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port="3000", debug=True)
