from datetime import date, datetime
from decimal import Decimal
from typing import Dict, Any


class SuperMemoAlgorithm:
    """
    Implementation of SuperMemo SM-2 algorithm for spaced repetition
    """
    
    def __init__(self):
        self.min_ease_factor = Decimal("1.3")
        self.max_ease_factor = Decimal("5.0")  # Allow ease factor to increase above 2.5
    
    def calculate_next_review(
        self, 
        quality: int, 
        ease_factor: Decimal, 
        interval: int, 
        repetitions: int
    ) -> Dict[str, Any]:
        """
        Calculate next review interval using SuperMemo SM-2 algorithm
        
        Args:
            quality (int): User's response quality (0-5)
            ease_factor (Decimal): Current ease factor
            interval (int): Current interval in days
            repetitions (int): Number of successful repetitions
        
        Returns:
            dict: Updated parameters for next review
        """
        # Ensure ease_factor is Decimal
        ease_factor = Decimal(str(ease_factor))
        
        if quality < 3:
            # Failed - reset to 1 day
            return {
                'interval': 1,
                'repetitions': 0,
                'ease_factor': max(self.min_ease_factor, ease_factor - Decimal("0.2"))
            }
        
        # Calculate new ease factor
        new_ease_factor = ease_factor + (Decimal("0.1") - (5 - quality) * (Decimal("0.08") + (5 - quality) * Decimal("0.02")))
        new_ease_factor = max(self.min_ease_factor, min(new_ease_factor, self.max_ease_factor))
        
        # Calculate new interval
        if repetitions == 0:
            new_interval = 1
        elif repetitions == 1:
            new_interval = 6
        else:
            new_interval = int(interval * new_ease_factor)
            # Ensure minimum interval of 1 day
            new_interval = max(1, new_interval)
        
        return {
            'interval': new_interval,
            'repetitions': repetitions + 1,
            'ease_factor': new_ease_factor
        }
    
    def get_next_review_date(self, interval: int) -> date:
        """
        Calculate the next review date based on interval
        
        Args:
            interval (int): Days until next review
        
        Returns:
            date: Next review date
        """
        from datetime import timedelta
        return date.today() + timedelta(days=interval)
    
    def is_due_for_review(self, next_review_date: date) -> bool:
        """
        Check if a question is due for review
        
        Args:
            next_review_date (date): Next review date
        
        Returns:
            bool: True if due for review
        """
        return next_review_date <= date.today()
    
    def get_quality_description(self, quality: int) -> str:
        """
        Get description for quality rating
        
        Args:
            quality (int): Quality rating (0-5)
        
        Returns:
            str: Description of quality rating
        """
        quality_descriptions = {
            0: "Complete blackout",
            1: "Incorrect response; the correct one remembered",
            2: "Incorrect response; where the correct one seemed easy to recall",
            3: "Correct response recalled with serious difficulty",
            4: "Correct response after some hesitation",
            5: "Perfect response with no hesitation"
        }
        return quality_descriptions.get(quality, "Unknown quality rating") 