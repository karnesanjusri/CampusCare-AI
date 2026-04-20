import cv2
import numpy as np
from deepface import DeepFace

def detect_emotion(image_bytes):
    """
    Analyzes the raw byte buffer from Streamlit camera input
    using DeepFace to extract the dominant facial emotion.
    """
    try:
        # Convert raw bytes to a numpy array, then decode into a BGR image CV2 expects
        img_array = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
        
        if img is None:
            return None

        # Optimization: Resize for faster analysis (DeepFace works well with 224x224 or 320x320)
        img = cv2.resize(img, (320, 320))

        # Analyze using DeepFace specifying only 'emotion' action to keep it lightweight
        # Use 'opencv' backend as it is much faster than retinaface or mtcnn
        results = DeepFace.analyze(img, actions=['emotion'], 
                                   enforce_detection=False, 
                                   detector_backend='opencv',
                                   silent=True)
        
        if isinstance(results, list):
            results = results[0]
            
        dominant_emotion = results.get('dominant_emotion', 'neutral')
        return dominant_emotion
        
    except Exception as e:
        print(f"Vision Engine Error: {e}")
        return None
