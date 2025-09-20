import openai
from typing import List, Dict, Any
from app.core.config import settings
from fastapi import HTTPException, status
import json


class AIService:
    def __init__(self):
        if not settings.openai_api_key:
            raise ValueError("OpenAI API key not configured")
        
        openai.api_key = settings.openai_api_key
        self.client = openai.OpenAI(api_key=settings.openai_api_key)
    
    def generate_questions(
        self, 
        topic: str, 
        difficulty: str = "intermediate", 
        count: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Generate questions for a given topic using OpenAI
        """
        try:
            prompt = f"""
            Create {count} multiple-choice questions about {topic} at {difficulty} level.
            
            Requirements:
            - Questions should test understanding, not just memorization
            - Include 4 options per question
            - Provide detailed explanations for correct answers
            - Use Bloom's taxonomy for question complexity
            - Format as JSON with structure:
            {{
                "questions": [
                    {{
                        "question": "text",
                        "options": ["A", "B", "C", "D"],
                        "correct_answer": 0,
                        "explanation": "detailed explanation",
                        "bloom_level": "comprehension|application|analysis|synthesis|evaluation"
                    }}
                ]
            }}
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=2000
            )
            
            # Parse the response
            content = response.choices[0].message.content
            try:
                data = json.loads(content)
                return data.get("questions", [])
            except json.JSONDecodeError:
                # Fallback: try to extract JSON from the response
                import re
                json_match = re.search(r'\{.*\}', content, re.DOTALL)
                if json_match:
                    data = json.loads(json_match.group())
                    return data.get("questions", [])
                else:
                    raise HTTPException(
                        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                        detail="Failed to parse AI response"
                    )
                    
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"AI service error: {str(e)}"
            )
    
    def generate_explanation(
        self, 
        question: str, 
        user_answer: str, 
        correct_answer: str,
        is_correct: bool
    ) -> str:
        """
        Generate personalized explanation based on user's answer
        """
        try:
            prompt = f"""
            The user answered: "{user_answer}"
            The correct answer is: "{correct_answer}"
            Question: "{question}"
            Is the user's answer correct? {is_correct}
            
            Provide a helpful explanation that:
            1. Acknowledges what they got right/wrong
            2. Explains the correct concept clearly
            3. Provides a memory hook or mnemonic
            4. Suggests how to remember this for the future
            
            Keep the explanation concise and encouraging.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5,
                max_tokens=300
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return "Explanation not available due to AI service error."
    
    def improve_question(self, question_text: str, options: List[str], correct_answer: int) -> Dict[str, Any]:
        """
        Improve an existing question using AI
        """
        try:
            prompt = f"""
            Improve this multiple-choice question:
            
            Question: {question_text}
            Options: {options}
            Correct Answer: {correct_answer}
            
            Provide improvements in the following JSON format:
            {{
                "improved_question": "text",
                "improved_options": ["A", "B", "C", "D"],
                "correct_answer": 0,
                "explanation": "explanation",
                "improvements": ["list", "of", "improvements"]
            }}
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1000
            )
            
            content = response.choices[0].message.content
            try:
                return json.loads(content)
            except json.JSONDecodeError:
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail="Failed to parse AI improvement response"
                )
                
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"AI improvement error: {str(e)}"
            ) 