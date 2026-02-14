# Face Recognition Attendance System

A Python-based attendance tracking system using facial recognition technology built with Tkinter GUI.

## Features

- **Face Registration**: Register new users with their webcam photo
- **Face Recognition Login**: Automatic attendance logging via face recognition
- **Live Webcam Feed**: Real-time video display
- **Attendance Logging**: Automatic CSV logging with timestamps
- **Input Validation**: Security checks to prevent invalid usernames
- **User-Friendly GUI**: Simple and intuitive interface

## Requirements

- Python 3.7+
- Webcam

## Installation

1. Clone or download this repository

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Project Structure

```
attendance_Sys/
│
├── main.py           #Main application with GUI
├── util.py           #Utility functions (face recognition, validation, UI)
├── requirements.txt  #Python dependencies
├── db/              #Database folder (stores user face images)
│   └── {username}.jpg
└── log.csv          #Attendance log file (auto-generated)
```

## Usage

### Run the Application
```bash
python main.py
```

### Register a New User
1. Click the **"register"** button
2. Enter your name (2-50 characters, letters/numbers/spaces only)
3. Click **"Accept"** to save your face
4. Click **"Try again"** to retake the photo

### Login/Mark Attendance
1. Click the **"login"** button
2. The system will recognize your face
3. If recognized, attendance is logged to `log.csv` with timestamp
4. If not recognized, register first

## Dependencies

- `opencv-python` - Computer vision and webcam handling
- `face-recognition` - Face detection and recognition
- `Pillow` - Image processing
- `numpy` - Numerical operations
- `tkinter` - GUI (included with Python)

## Security Features

- Username validation to prevent path traversal attacks
- Safe file handling
- Input sanitization

## Output

Attendance logs are saved in `log.csv` with the format:

## Notes
- Face images are stored in `./db/` directory
- Temporary files are automatically cleaned up
- The system uses a tolerance of 0.6 for face matching (adjustable in `util.py`)

## Troubleshooting

**Webcam not detected:**
- Ensure your webcam is properly connected
- Check webcam permissions

**Face not recognized:**
- Ensure good lighting
- Face the camera directly
- Register again with a clearer photo

**Username validation error:**
- Use only letters, numbers, spaces, hyphens, and underscores
- Username must be 2-50 characters

## Author

TAHIRI Abdelilah 


