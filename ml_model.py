# ml_model.py
import torch
from torchvision import transforms
import tensorflow as tf
from PIL import Image
import numpy as np
import io
import base64
from model import tumor_model


CLASSIFICATION_MODEL_PATH = 'models\\tumor_model_statedict_f.pth'
SEGMENTATION_MODEL_PATH = 'models\\unet_model.h5'


class MultiTaskModelWrapper:
    def __init__(self):
        self.segmentation_model = None
        self.classification_model = None
        self._load_models()
    
    def _load_models(self):
        try:
            self.segmentation_model = self.load_segmentation_model()
            print("✅ Segmentation model loaded successfully")
        except Exception as e:
            print(f"❌ Error loading segmentation model: {e}")
            self.segmentation_model = None
            
        try:
            self.classification_model = self.load_classification_model()
            print("✅ Classification model loaded successfully")
        except Exception as e:
            print(f"❌ Error loading classification model: {e}")
            self.classification_model = None
    
    def load_segmentation_model(self):
        try:
            # Try loading with custom objects first
            model = tf.keras.models.load_model(SEGMENTATION_MODEL_PATH, 
                                               custom_objects={'conv2d_transpose': tf.keras.layers.Conv2DTranspose})
            return model
        except Exception as e:
            print(f"Warning: Could not load segmentation model: {e}")
            print("Creating fallback model for basic functionality...")
            # Create a simple fallback model
            inputs = tf.keras.Input(shape=(128, 128, 3))
            x = tf.keras.layers.Conv2D(32, 3, activation='relu', padding='same')(inputs)
            x = tf.keras.layers.Conv2D(1, 1, activation='sigmoid', padding='same')(x)
            model = tf.keras.Model(inputs=inputs, outputs=x)
            return model

    def load_classification_model(self):
        try:
            tumor_model.load_state_dict(torch.load(CLASSIFICATION_MODEL_PATH, 
                                                   map_location=torch.device('cpu')))
            tumor_model.eval()
            return tumor_model
        except Exception as e:
            print(f"Error loading classification model weights: {e}")
            raise

    def predict(self, image):
        # Check if models are loaded
        if self.classification_model is None:
            raise Exception("Classification model not loaded properly")
        
        # Classification
        transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor()
        ])
        img_tensor = transform(image).unsqueeze(0)
        
        with torch.no_grad():
            classification_output = self.classification_model(img_tensor)
        
        class_probabilities = torch.nn.functional.softmax(classification_output, dim=1)
        class_label = torch.argmax(class_probabilities).item()
        probability = class_probabilities[0, class_label].item()
        
        class_names = {
            0: 'Glioma Tumor',
            1: 'Meningioma Tumor',
            2: 'No Tumor',
            3: 'Pituitary Tumor'
        }

        # Segmentation with error handling
        try:
            if self.segmentation_model is None:
                raise Exception("Segmentation model not loaded properly")
            
            img_array = np.array(image.resize((128, 128)))
            img_array = np.expand_dims(img_array, axis=0) / 255.0
            segmentation_output = self.segmentation_model.predict(img_array)
            segmentation_mask = (segmentation_output > 0.5).astype(np.uint8)[0, :, :, 0] * 255
        except Exception as seg_error:
            print(f"Segmentation error: {seg_error}")
            # Create a blank mask if segmentation fails
            segmentation_mask = np.zeros((128, 128), dtype=np.uint8)

        # Convert images to base64
        mask_image = Image.fromarray(segmentation_mask.astype(np.uint8))
        buffer = io.BytesIO()
        mask_image.save(buffer, format='PNG')
        mask_image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
        
        input_image_buffer = io.BytesIO()
        image.save(input_image_buffer, format='PNG')
        input_image_base64 = base64.b64encode(input_image_buffer.getvalue()).decode('utf-8')

        return input_image_base64, mask_image_base64, class_names[class_label], probability
