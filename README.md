# Real-Time Person Counter using YOLO

## Project Description

This project uses YOLO11 and OpenCV to detect and count people in real-time from a webcam feed.

The system:
- Captures video from a webcam
- Detects objects using YOLO11
- Counts the number of persons detected
- Displays bounding boxes and labels
- Logs person count with timestamps into a CSV file

## Technologies Used

- Python
- OpenCV
- Ultralytics YOLO11
- NumPy
- PyTorch

## Features

- Real-time object detection
- Person counting
- Webcam integration
- CSV data logging
- Timestamp recording

## How to Run

### Install Dependencies

pip install ultralytics opencv-python numpy torch torchvision

### Run the Program

python webcam_test.py

### Exit

Press ESC to stop the webcam.

## Project Structure

Person-Counter/
│
├── webcam_test.py
├── person_log.csv
├── requirements.txt
├── README.md
└── screenshots/

## Output Example

The program detects people in real-time and displays:

Persons: 3

It also stores the data in:

person_log.csv

Example:

Time,Persons
2026-06-17 15:45:20,5
2026-06-17 15:46:10,3

## Author

Naveen