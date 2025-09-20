import pytest
from unittest.mock import Mock, patch
from app.services.ai_service import AIService
from fastapi import HTTPException


class TestAIService:
    """Test AI service functionality"""
    
    def setup_method(self):
        """Set up test fixtures"""
        # Mock the settings to provide a test API key
        with patch('app.services.ai_service.settings') as mock_settings:
            mock_settings.openai_api_key = 'test-key'
            # Mock the OpenAI client
            with patch('app.services.ai_service.openai.OpenAI') as mock_openai:
                mock_client = Mock()
                mock_openai.return_value = mock_client
                self.ai_service = AIService()
                # Assign the mocked client to the service
                self.ai_service.client = mock_client
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_generate_questions_success(self, mock_openai):
        """Test successful question generation"""
        # Mock OpenAI response
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = '''
        {
            "questions": [
                {
                    "question": "What is the capital of France?",
                    "options": ["London", "Paris", "Berlin", "Madrid"],
                    "correct_answer": 1,
                    "explanation": "Paris is the capital of France.",
                    "bloom_level": "remember"
                }
            ]
        }
        '''
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test question generation
        questions = self.ai_service.generate_questions(
            topic="Geography",
            difficulty="beginner",
            count=1
        )
        
        assert len(questions) == 1
        assert questions[0]["question"] == "What is the capital of France?"
        assert questions[0]["options"] == ["London", "Paris", "Berlin", "Madrid"]
        assert questions[0]["correct_answer"] == 1
        assert questions[0]["explanation"] == "Paris is the capital of France."
        assert questions[0]["bloom_level"] == "remember"
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_generate_questions_multiple(self, mock_openai):
        """Test generating multiple questions"""
        # Mock OpenAI response
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = '''
        {
            "questions": [
                {
                    "question": "Question 1?",
                    "options": ["A", "B", "C", "D"],
                    "correct_answer": 0,
                    "explanation": "Explanation 1",
                    "bloom_level": "understand"
                },
                {
                    "question": "Question 2?",
                    "options": ["A", "B", "C", "D"],
                    "correct_answer": 1,
                    "explanation": "Explanation 2",
                    "bloom_level": "apply"
                }
            ]
        }
        '''
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test question generation
        questions = self.ai_service.generate_questions(
            topic="Mathematics",
            difficulty="intermediate",
            count=2
        )
        
        assert len(questions) == 2
        assert questions[0]["question"] == "Question 1?"
        assert questions[1]["question"] == "Question 2?"
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_generate_questions_api_error(self, mock_openai):
        """Test question generation with API error"""
        mock_client = Mock()
        mock_client.chat.completions.create.side_effect = Exception("API Error")
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test that API error is handled
        with pytest.raises(HTTPException) as exc_info:
            self.ai_service.generate_questions("Test Topic", "beginner", 1)
        
        assert exc_info.value.status_code == 500
        assert "AI service error" in str(exc_info.value.detail)
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_generate_questions_invalid_json(self, mock_openai):
        """Test question generation with invalid JSON response"""
        # Mock OpenAI response with invalid JSON
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "Invalid JSON response"
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test that invalid JSON is handled
        with pytest.raises(HTTPException) as exc_info:
            self.ai_service.generate_questions("Test Topic", "beginner", 1)
        
        assert exc_info.value.status_code == 500
        # The error message should be either the specific JSON error or the general error
        error_detail = str(exc_info.value.detail)
        assert "Failed to parse AI response" in error_detail or "AI service error" in error_detail
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_generate_questions_json_extraction(self, mock_openai):
        """Test question generation with JSON extraction fallback"""
        # Mock OpenAI response with JSON embedded in text
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = '''
        Here is the response:
        {
            "questions": [
                {
                    "question": "Test question?",
                    "options": ["A", "B", "C", "D"],
                    "correct_answer": 0,
                    "explanation": "Test explanation",
                    "bloom_level": "remember"
                }
            ]
        }
        End of response.
        '''
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test question generation with JSON extraction
        questions = self.ai_service.generate_questions("Test Topic", "beginner", 1)
        
        assert len(questions) == 1
        assert questions[0]["question"] == "Test question?"
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_generate_explanation_success(self, mock_openai):
        """Test successful explanation generation"""
        # Mock OpenAI response
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "Great job! You got it right. The answer is correct because..."
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test explanation generation
        explanation = self.ai_service.generate_explanation(
            question="What is 2 + 2?",
            user_answer="4",
            correct_answer="4",
            is_correct=True
        )
        
        assert explanation == "Great job! You got it right. The answer is correct because..."
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_generate_explanation_incorrect(self, mock_openai):
        """Test explanation generation for incorrect answer"""
        # Mock OpenAI response
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "Not quite right. The correct answer is 4 because..."
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test explanation generation for incorrect answer
        explanation = self.ai_service.generate_explanation(
            question="What is 2 + 2?",
            user_answer="3",
            correct_answer="4",
            is_correct=False
        )
        
        assert explanation == "Not quite right. The correct answer is 4 because..."
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_generate_explanation_api_error(self, mock_openai):
        """Test explanation generation with API error"""
        mock_client = Mock()
        mock_client.chat.completions.create.side_effect = Exception("API Error")
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test that API error is handled gracefully
        explanation = self.ai_service.generate_explanation(
            question="Test question?",
            user_answer="A",
            correct_answer="B",
            is_correct=False
        )
        
        assert explanation == "Explanation not available due to AI service error."
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_improve_question_success(self, mock_openai):
        """Test successful question improvement"""
        # Mock OpenAI response
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = '''
        {
            "improved_question": "What is the capital of France?",
            "improved_options": ["London", "Paris", "Berlin", "Madrid"],
            "correct_answer": 1,
            "explanation": "Paris is the capital of France.",
            "improvements": ["Clearer wording", "Better distractors"]
        }
        '''
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test question improvement
        improvement = self.ai_service.improve_question(
            question_text="What is France's capital?",
            options=["London", "Paris", "Berlin", "Madrid"],
            correct_answer=1
        )
        
        assert improvement["improved_question"] == "What is the capital of France?"
        assert improvement["improved_options"] == ["London", "Paris", "Berlin", "Madrid"]
        assert improvement["correct_answer"] == 1
        assert improvement["explanation"] == "Paris is the capital of France."
        assert "improvements" in improvement
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_improve_question_invalid_json(self, mock_openai):
        """Test question improvement with invalid JSON response"""
        # Mock OpenAI response with invalid JSON
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "Invalid JSON response"
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test that invalid JSON is handled
        with pytest.raises(HTTPException) as exc_info:
            self.ai_service.improve_question(
                question_text="Test question?",
                options=["A", "B", "C", "D"],
                correct_answer=0
            )
        
        assert exc_info.value.status_code == 500
        # The error message should be either the specific JSON error or the general error
        error_detail = str(exc_info.value.detail)
        assert "Failed to parse AI improvement response" in error_detail or "AI improvement error" in error_detail
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_improve_question_api_error(self, mock_openai):
        """Test question improvement with API error"""
        mock_client = Mock()
        mock_client.chat.completions.create.side_effect = Exception("API Error")
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test that API error is handled
        with pytest.raises(HTTPException) as exc_info:
            self.ai_service.improve_question(
                question_text="Test question?",
                options=["A", "B", "C", "D"],
                correct_answer=0
            )
        
        assert exc_info.value.status_code == 500
        assert "AI improvement error" in str(exc_info.value.detail)
    
    def test_initialization_without_api_key(self):
        """Test initialization without OpenAI API key"""
        with patch.dict('os.environ', {}, clear=True):
            with pytest.raises(ValueError) as exc_info:
                AIService()
            
            assert "OpenAI API key not configured" in str(exc_info.value)
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_prompt_formatting(self, mock_openai):
        """Test that prompts are properly formatted"""
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = '{"questions": []}'
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test question generation prompt
        self.ai_service.generate_questions("Python Programming", "advanced", 3)
        
        # Verify the prompt was called with correct parameters
        mock_client.chat.completions.create.assert_called_once()
        call_args = mock_client.chat.completions.create.call_args
        
        # Check that the prompt contains the topic and count
        prompt = call_args[1]['messages'][0]['content']
        assert "Python Programming" in prompt
        assert "3" in prompt
        assert "advanced" in prompt
    
    @patch('app.services.ai_service.openai.OpenAI')
    def test_model_parameters(self, mock_openai):
        """Test that correct model parameters are used"""
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = '{"questions": []}'
        
        # Set up the mock client for this specific test
        mock_client = Mock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        self.ai_service.client = mock_client
        
        # Test question generation
        self.ai_service.generate_questions("Test Topic", "beginner", 1)
        
        # Verify model parameters
        call_args = mock_client.chat.completions.create.call_args
        assert call_args[1]['model'] == "gpt-4"
        assert call_args[1]['temperature'] == 0.7
        assert call_args[1]['max_tokens'] == 2000 