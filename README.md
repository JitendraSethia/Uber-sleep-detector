# Drowsiness Detector

A real-time drowsiness detection system that monitors eye closure and triggers an alarm to prevent accidents.

## Features

- Real-time eye tracking using Haar Cascade classifiers
- Detects when eyes are closed for extended periods
- Loud alarm sound when drowsiness is detected
- Visual feedback with eye detection rectangles and alerts
- No complex dependencies - works out of the box

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the detector:
```bash
python drowsiness_detector.py
```

## How It Works

- Uses OpenCV's Haar Cascade to detect faces and eyes
- Monitors if both eyes are visible in the frame
- If eyes are not detected (closed) for consecutive frames, triggers alarm
- Plays loud beep sound repeatedly to alert the driver

## Controls

- Press 'q' to quit the application

## Adjustable Parameters

- `EYE_AR_THRESH`: Eye detection sensitivity (default: 0.21)
- `EYE_AR_CONSEC_FRAMES`: Number of consecutive frames before alarm (default: 15)
- `ALARM_DURATION`: How long the alarm plays (default: 3 seconds)

## Tips

- Ensure good lighting for better detection
- Position your face clearly in front of the camera
- Adjust thresholds if false alarms occur
