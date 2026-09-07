# Real-Time Pedestrian & Vehicle Traffic Analytics Counter

A computer vision application for automated object tracking, entry/exit counting, and traffic flow analytics from live video feeds using OpenCV and centroid tracking algorithms.

## Architecture
```
[ Video Stream (Webcam / File) ]
               |
               v
  [ MOG2 Background Subtractor ]
               |
               v
   [ Contour Filter & Bounding Box ]
               |
               v
   [ Centroid Euclidean Tracker ]
               |
               v
[ Virtual Tripwire Crossing Logic ] ----> [ Live HUD Entry / Exit Counts ]
```

## Features
- **Centroid Association:** Robust object tracking minimizing Euclidean distance across consecutive frames.
- **Bi-Directional Counting:** Configurable tripwire detects upward and downward direction transitions.
- **ID Persistence & Deregistration:** Gracefully handles temporary occlusions with frame hysteresis counters.
- **Real-Time HUD Overlay:** Displays live count tallies, tracking IDs, and bounding trajectories.

## Quickstart
```bash
pip install -r requirements.txt
python main.py
```
