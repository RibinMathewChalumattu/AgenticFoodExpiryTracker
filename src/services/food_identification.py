import base64
from typing import Optional
from litellm import completion
from PIL import Image
import os


class FoodIdentificationService:
    """Simple service to identify food items using LiteLLM multimodal capabilities."""
    
    def __init__(self, model: str = "gpt-4o-mini"):
        self.model = model
    
    def identify_food(self, image_path: str) -> Optional[str]:
        """Identify food item from image using multimodal LLM."""
        try:
            # Read and encode image
            with open(image_path, "rb") as image_file:
                base64_image = base64.b64encode(image_file.read()).decode('utf-8')
            
            # Call LiteLLM with image
            response = completion(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": "What food item is in this image? Respond with just the name of the food item."
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ]
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"Error identifying food: {e}")
            return None