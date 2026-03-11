

#load model and run detection
from ultralytics import YOLO

model=YOLO("yolov8n.pt")
results=model("fruits.jpeg")

#results.show() #show the image with bounding boxes
results[0].show() #show the first image with bounding boxes, in this case we only have one image, so it will show the same result as results.show()