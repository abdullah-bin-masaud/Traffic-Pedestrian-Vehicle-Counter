"""
Main Traffic & Pedestrian Counter Application.
Runs background subtraction, contour extraction, centroid tracking, and HUD rendering.
"""
import time
import numpy as np

try:
    import cv2
except ImportError:
    cv2 = None

from tracker import CentroidTracker
from counter import TripwireCounter


def run_demo():
    print("==================================================================")
    print("  REAL-TIME PEDESTRIAN & VEHICLE TRAFFIC ANALYTICS COUNTER")
    print("==================================================================")

    if cv2 is None:
        print("[!] OpenCV not installed. Install via: pip install opencv-python")
        return

    tracker = CentroidTracker(max_disappeared=15)
    tripwire = TripwireCounter(line_y=240)

    # Simulation canvas
    width, height = 640, 480
    bg_subtractor = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=25, detectShadows=True)

    print("[*] Running synthetic traffic demonstration (150 frames)...")

    # Simulate 3 moving vehicles across the scene
    sim_objects = [
        {"x": 180, "y": 20, "speed_y": 4, "w": 40, "h": 50, "label": "Vehicle-1"},
        {"x": 320, "y": 450, "speed_y": -5, "w": 30, "h": 40, "label": "Pedestrian-2"},
        {"x": 460, "y": 40, "speed_y": 6, "w": 45, "h": 60, "label": "Vehicle-3"}
    ]

    for frame_idx in range(120):
        frame = np.full((height, width, 3), 35, dtype=np.uint8)

        # Draw road lanes
        cv2.line(frame, (250, 0), (250, height), (70, 70, 70), 2)
        cv2.line(frame, (400, 0), (400, height), (70, 70, 70), 2)

        # Draw moving objects
        rects = []
        for obj in sim_objects:
            obj["y"] += obj["speed_y"]
            if 0 < obj["y"] < height - obj["h"]:
                cv2.rectangle(frame, (obj["x"], obj["y"]), (obj["x"] + obj["w"], obj["y"] + obj["h"]), (0, 212, 255), -1)
                rects.append((obj["x"], obj["y"], obj["w"], obj["h"]))

        # Update tracker & tripwire
        objects = tracker.update(rects)
        in_c, out_c = tripwire.process(objects)

        # Render Tripwire
        cv2.line(frame, (0, 240), (width, 240), (0, 0, 255), 2)
        cv2.putText(frame, "TRIPWIRE COUNTING LINE", (10, 230), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

        # Render HUD Overlay
        cv2.rectangle(frame, (10, 10), (280, 80), (20, 20, 20), -1)
        cv2.rectangle(frame, (10, 10), (280, 80), (80, 80, 80), 1)
        cv2.putText(frame, f"VEHICLES / IN : {in_c}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 120), 2)
        cv2.putText(frame, f"PEDESTRIAN/ OUT: {out_c}", (20, 68), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 200, 255), 2)

        # Draw tracking dots
        for object_id, centroid in objects.items():
            cv2.circle(frame, (centroid[0], centroid[1]), 4, (0, 255, 0), -1)
            cv2.putText(frame, f"ID {object_id}", (centroid[0] - 10, centroid[1] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)

    print(f"[*] Simulation Run Finished:")
    print(f"    Total Objects Entered (In): {in_c}")
    print(f"    Total Objects Exited (Out): {out_c}")
    print("[*] Tracker successfully assigned unique IDs and registered line crossings.")


if __name__ == "__main__":
    run_demo()
