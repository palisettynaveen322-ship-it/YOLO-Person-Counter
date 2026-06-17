from ultralytics import YOLO
import cv2
from datetime import datetime

# Load YOLO model
model = YOLO("yolo11n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

# Create CSV file with header
with open("person_log.csv", "w") as f:
    f.write("Time,Persons\n")

# Store previous count
last_count = -1

while True:

    # Read frame from webcam
    ret, frame = cap.read()

    # Stop if camera fails
    if not ret:
        break

    # Run YOLO detection
    results = model(frame)

    # Count persons
    person_count = 0

    for box in results[0].boxes:

        class_id = int(box.cls.item())

        if class_id == 0:
            person_count += 1

    # Draw YOLO boxes
    annotated_frame = results[0].plot()

    # Display person count on screen
    cv2.putText(
        annotated_frame,
        f"Persons: {person_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Save only when count changes
    if person_count != last_count:

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("person_log.csv", "a") as f:
            f.write(f"{now},{person_count}\n")

        last_count = person_count

    # Show webcam window
    cv2.imshow("YOLO Person Counter", annotated_frame)

    # Exit on ESC key
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
