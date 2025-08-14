from src.services.food_identification import FoodIdentificationService
import os


def test_food_identification():
    """Simple test to verify LiteLLM integration works."""
    service = FoodIdentificationService()
    
    # Test with a dummy image path (you'll need to add actual image)
    image_path = "data/images/apple.jpg"
    
    if os.path.exists(image_path):
        result = service.identify_food(image_path)
        print(f"Identified food: {result}")
    else:
        print(f"Image not found at {image_path}")
        print("Please add a test image to test the LLM integration")


if __name__ == "__main__":
    test_food_identification()