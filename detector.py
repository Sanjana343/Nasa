import cv2
from ultralytics import YOLO
import pandas as pd
import time

# Load YOLO model
model = YOLO('yolov8n.pt')

# Map YOLO classes to your waste types
CLASS_TO_WASTE = {
    'bottle': 'unwasted',
    'cup': 'trash',
    'book': 'Paper',
    'vase': 'Glass',
    # Add more mappings as needed
}

# CSV file to log detected waste
CSV_FILE = 'waste_data.csv'

# Open webcam
cap = cv2.VideoCapture(0)

print("♻️ Starting Waste Detection... Press 'q' to stop.")
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO detection
    results = model(frame, verbose=False)[0]

    for box in results.boxes:
        cls_id = int(box.cls[0])
        cls_name = results.names[cls_id]

        if cls_name in CLASS_TO_WASTE:
            waste_type = CLASS_TO_WASTE[cls_name]
            print(f"Detected: {waste_type}")

            # Log data to CSV with dummy weight, water, energy values
            new_row = {
                'WasteType': waste_type,
                'Weight(kg)': 1,              # For now, assume 1kg per detection
                'WaterUsed(L)': 0.5,
                'EnergyUsed(kWh)': 0.2,
                'CrewHours': 0.1,
                'RecycledOutput(kg)': 0.8,
                'UnusableOutput(kg)': 0.2
            }

            df = pd.DataFrame([new_row])
            df.to_csv(CSV_FILE, mode='a', header=not pd.io.common.file_exists(CSV_FILE), index=False)

    # Show webcam preview
    cv2.imshow('Waste Detection', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
