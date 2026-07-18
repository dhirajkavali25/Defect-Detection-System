"""
Integration helper for your YOLO crack detection script.
Add this to your detection script to send data to the dashboard.
"""

import requests
import logging

# Dashboard URL - change if running on different host/port
DASHBOARD_URL = "http://localhost:5000"

def send_to_dashboard(image_name, timestamp, per_image_detections):
    """
    Send detection data to the dashboard.
    
    Args:
        image_name: Name of the processed image
        timestamp: ISO format timestamp string
        per_image_detections: List of detection dicts with:
            - class_name: str
            - confidence: float
            - severity: str (Minor/Moderate/Severe)
            - severity_score: float
            - bbox: dict (optional)
            - recommended_action: str (optional)
    """
    payload = {
        "image_name": image_name,
        "timestamp": timestamp,
        "detections": [
            {
                "class_name": d.get("class_name", "Unknown"),
                "confidence": d.get("confidence", 0.0),
                "severity": d.get("severity", "Unknown"),
                "severity_score": d.get("severity_score", 0.0),
                "bbox": d.get("bbox", {}),
                "recommended_action": d.get("recommended_action", "")
            }
            for d in per_image_detections
        ],
    }
    
    try:
        response = requests.post(
            f"{DASHBOARD_URL}/api/add_detection",
            json=payload,
            timeout=3
        )
        if response.status_code == 200:
            logging.info(f"✓ Detection sent to dashboard: {image_name}")
        else:
            logging.warning(f"Dashboard response: {response.status_code}")
    except requests.exceptions.ConnectionError:
        logging.warning("Dashboard not available - skipping dashboard update")
    except Exception as e:
        logging.warning(f"Failed to send to dashboard: {e}")

if len(per_image_detections) > 0:
    try:
        send_to_dashboard(p.name, timestamp, per_image_detections)
    except Exception as e:
        LOGGER.warning(f"Dashboard integration error: {e}")