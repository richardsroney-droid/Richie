"""
Example usage of the Richie Betika Aviator Predictor
"""

import logging
from richie import AviatorPredictor
from richie.data_handler import DataHandler

# Setup logging
logging.basicConfig(level=logging.INFO)

def main():
    """Demonstrate predictor usage."""
    
    # Initialize predictor
    predictor = AviatorPredictor()
    data_handler = DataHandler()
    
    # Example: Add some historical game data
    # In real usage, this would come from Betika API
    example_history = [
        2.15, 3.42, 1.88, 4.10, 2.50,
        2.75, 3.15, 2.05, 3.80, 2.20,
        2.90, 3.25, 2.35, 3.60, 2.85,
        3.05, 2.45, 3.40, 2.70, 2.95,
        3.20, 2.80, 3.10, 2.60, 2.75,
    ]
    
    print("=" * 60)
    print("Richie - Betika Aviator Predictor")
    print("=" * 60)
    
    # Add history to predictor
    print("\nAdding historical game data...")
    predictor.add_batch_history(example_history)
    print(f"✓ Added {len(example_history)} game records")
    
    # Generate a prediction
    print("\nGenerating prediction...")
    prediction = predictor.predict()
    
    print("\n" + "-" * 60)
    print("PREDICTION RESULT")
    print("-" * 60)
    print(f"Predicted Multiplier: {prediction['multiplier']}x")
    print(f"Confidence Level:     {prediction['confidence']*100:.2f}%")
    print(f"Current Trend:        {prediction['trend']}")
    print("\nAnalysis:")
    for key, value in prediction['analysis'].items():
        print(f"  {key}: {value}")
    print("-" * 60)
    
    # Cache the prediction
    print("\nCaching prediction...")
    cache_path = data_handler.cache_prediction(prediction)
    print(f"✓ Prediction cached at: {cache_path}")
    
    # Get multiple predictions
    print("\n" + "=" * 60)
    print("Generating multiple predictions...")
    print("=" * 60)
    
    for i in range(3):
        pred = predictor.predict()
        print(f"\nPrediction #{i+1}:")
        print(f"  Multiplier: {pred['multiplier']}x")
        print(f"  Confidence: {pred['confidence']*100:.2f}%")
        print(f"  Trend: {pred['trend']}")
    
    # Display prediction history
    print("\n" + "=" * 60)
    print("Prediction History")
    print("=" * 60)
    history = predictor.get_prediction_history()
    for idx, pred in enumerate(history, 1):
        print(f"{idx}. {pred['multiplier']}x @ {pred['confidence']*100:.1f}% confidence ({pred['trend']})")
    
    print("\n✓ Demo completed successfully!")

if __name__ == "__main__":
    main()
