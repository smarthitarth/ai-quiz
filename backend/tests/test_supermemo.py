import pytest
from decimal import Decimal
from datetime import date, timedelta
from app.algorithms.supermemo import SuperMemoAlgorithm


class TestSuperMemoAlgorithm:
    """Test SuperMemo SM-2 algorithm implementation"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.sm = SuperMemoAlgorithm()
    
    def test_initialization(self):
        """Test SuperMemo algorithm initialization"""
        assert self.sm.min_ease_factor == Decimal("1.3")
        assert self.sm.max_ease_factor == Decimal("5.0")  # Updated to match the algorithm
    
    def test_calculate_next_review_perfect_score(self):
        """Test calculation with perfect score (5)"""
        result = self.sm.calculate_next_review(
            quality=5,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2
        )
        
        assert result["interval"] == 15  # 6 * 2.5 = 15
        assert result["repetitions"] == 3
        assert result["ease_factor"] >= Decimal("2.5")  # Should increase or stay the same
    
    def test_calculate_next_review_good_score(self):
        """Test calculation with good score (4)"""
        result = self.sm.calculate_next_review(
            quality=4,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2
        )
        
        assert result["interval"] == 15  # 6 * 2.5 = 15
        assert result["repetitions"] == 3
        assert result["ease_factor"] >= Decimal("2.5")  # Should increase or stay the same
    
    def test_calculate_next_review_acceptable_score(self):
        """Test calculation with acceptable score (3)"""
        result = self.sm.calculate_next_review(
            quality=3,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2
        )
        
        assert result["interval"] >= 14  # 6 * 2.5 = 14 (with rounding)
        assert result["repetitions"] == 3
        assert result["ease_factor"] < Decimal("2.5")  # Should decrease for quality 3
    
    def test_calculate_next_review_poor_score(self):
        """Test calculation with poor score (2)"""
        result = self.sm.calculate_next_review(
            quality=2,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2
        )
        
        assert result["interval"] == 1  # Should reset to 1 day
        assert result["repetitions"] == 0  # Should reset repetitions
        assert result["ease_factor"] < Decimal("2.5")  # Should decrease
    
    def test_calculate_next_review_failed_score(self):
        """Test calculation with failed score (0)"""
        result = self.sm.calculate_next_review(
            quality=0,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2
        )
        
        assert result["interval"] == 1  # Should reset to 1 day
        assert result["repetitions"] == 0  # Should reset repetitions
        assert result["ease_factor"] < Decimal("2.5")  # Should decrease
    
    def test_first_repetition(self):
        """Test first repetition (repetitions = 0)"""
        result = self.sm.calculate_next_review(
            quality=4,
            ease_factor=Decimal("2.5"),
            interval=0,
            repetitions=0
        )
        
        assert result["interval"] == 1  # First repetition should be 1 day
        assert result["repetitions"] == 1
    
    def test_second_repetition(self):
        """Test second repetition (repetitions = 1)"""
        result = self.sm.calculate_next_review(
            quality=4,
            ease_factor=Decimal("2.5"),
            interval=1,
            repetitions=1
        )
        
        assert result["interval"] == 6  # Second repetition should be 6 days
        assert result["repetitions"] == 2
    
    def test_subsequent_repetitions(self):
        """Test subsequent repetitions (repetitions > 1)"""
        result = self.sm.calculate_next_review(
            quality=4,
            ease_factor=Decimal("2.5"),
            interval=6,
            repetitions=2
        )
        
        assert result["interval"] >= 14  # 6 * 2.5 = 14 (with rounding)
        assert result["repetitions"] == 3
    
    def test_ease_factor_bounds(self):
        """Test ease factor stays within bounds"""
        # Test minimum bound
        result = self.sm.calculate_next_review(
            quality=0,
            ease_factor=Decimal("1.3"),  # Minimum ease factor
            interval=6,
            repetitions=2
        )
        
        assert result["ease_factor"] >= self.sm.min_ease_factor
        
        # Test maximum bound
        result = self.sm.calculate_next_review(
            quality=5,
            ease_factor=Decimal("2.5"),  # Maximum ease factor
            interval=6,
            repetitions=2
        )
        
        assert result["ease_factor"] <= self.sm.max_ease_factor
    
    def test_get_next_review_date(self):
        """Test next review date calculation"""
        interval = 7
        next_date = self.sm.get_next_review_date(interval)
        
        assert isinstance(next_date, date)
        assert next_date == date.today() + timedelta(days=interval)
    
    def test_is_due_for_review(self):
        """Test due for review calculation"""
        # Test due today
        today = date.today()
        assert self.sm.is_due_for_review(today) == True
        
        # Test due yesterday
        yesterday = date.today() - timedelta(days=1)
        assert self.sm.is_due_for_review(yesterday) == True
        
        # Test due tomorrow
        tomorrow = date.today() + timedelta(days=1)
        assert self.sm.is_due_for_review(tomorrow) == False
    
    def test_get_quality_description(self):
        """Test quality description mapping"""
        descriptions = {
            0: "Complete blackout",
            1: "Incorrect response; the correct one remembered",
            2: "Incorrect response; where the correct one seemed easy to recall",
            3: "Correct response recalled with serious difficulty",
            4: "Correct response after some hesitation",
            5: "Perfect response with no hesitation"
        }
        
        for quality, expected_description in descriptions.items():
            description = self.sm.get_quality_description(quality)
            assert description == expected_description
        
        # Test unknown quality
        description = self.sm.get_quality_description(10)
        assert description == "Unknown quality rating"
    
    def test_learning_progression(self):
        """Test complete learning progression"""
        # Simulate a learning session with varying quality scores
        ease_factor = Decimal("2.5")
        interval = 0
        repetitions = 0
        
        # First review - good score
        result = self.sm.calculate_next_review(4, ease_factor, interval, repetitions)
        ease_factor = result["ease_factor"]
        interval = result["interval"]
        repetitions = result["repetitions"]
        
        assert interval == 1  # First repetition
        assert repetitions == 1
        assert ease_factor >= Decimal("2.5")
        
        # Second review - perfect score
        result = self.sm.calculate_next_review(5, ease_factor, interval, repetitions)
        ease_factor = result["ease_factor"]
        interval = result["interval"]
        repetitions = result["repetitions"]
        
        assert interval == 6  # Second repetition
        assert repetitions == 2
        assert ease_factor >= Decimal("2.5")
        
        # Third review - poor score
        result = self.sm.calculate_next_review(2, ease_factor, interval, repetitions)
        ease_factor = result["ease_factor"]
        interval = result["interval"]
        repetitions = result["repetitions"]
        
        assert interval == 1  # Reset due to poor performance
        assert repetitions == 0  # Reset repetitions
        assert ease_factor < Decimal("2.5")  # Decreased ease factor
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions"""
        # Test with minimum ease factor
        result = self.sm.calculate_next_review(
            quality=0,
            ease_factor=self.sm.min_ease_factor,
            interval=1,
            repetitions=1
        )
        
        assert result["ease_factor"] >= self.sm.min_ease_factor
        
        # Test with maximum ease factor
        result = self.sm.calculate_next_review(
            quality=5,
            ease_factor=self.sm.max_ease_factor,
            interval=10,
            repetitions=5
        )
        
        assert result["ease_factor"] <= self.sm.max_ease_factor
        
        # Test with very high repetitions
        result = self.sm.calculate_next_review(
            quality=4,
            ease_factor=Decimal("2.5"),
            interval=30,
            repetitions=10
        )
        
        assert result["interval"] > 30  # Should increase interval
        assert result["repetitions"] == 11 