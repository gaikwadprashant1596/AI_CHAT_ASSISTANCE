import google.generativeai as genai
from app.config.settings import settings
from app.models.chat import ChatMessage
from typing import List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AIService:
    def __init__(self):
        # ✅ Safe initialization (won't crash app)
        if settings.GEMINI_API_KEY:
            try:
                genai.configure(api_key=settings.GEMINI_API_KEY)
                self.model = genai.GenerativeModel('gemini-1.5-flash')
                logger.info("Gemini AI initialized successfully")
            except Exception as e:
                logger.error(f"Error initializing Gemini: {e}")
                self.model = None
        else:
            logger.warning("GEMINI_API_KEY not found. AI will not work.")
            self.model = None

    def generate_response(self, user_message: str, conversation_history: List[ChatMessage] = []) -> str:
        try:
            # ✅ Prevent crash if model not available
            if not self.model:
                return "AI service is not configured. Please set GEMINI_API_KEY."

            context = self._build_context(conversation_history)
            full_prompt = f"{context}\nUser: {user_message}\nAssistant:"

            logger.info(f"Generating AI response for: {user_message[:50]}...")
            response = self.model.generate_content(full_prompt)

            if response and hasattr(response, "text") and response.text:
                return response.text.strip()
            else:
                return "I couldn't generate a response at the moment."

        except Exception as e:
            logger.error(f"Error generating AI response: {str(e)}")
            return f"ERROR: {str(e)}"

    def _build_context(self, conversation_history: List[ChatMessage]) -> str:
        if not conversation_history:
            return "You are a helpful AI assistant. Provide clear, concise, and helpful responses."

        context = "You are a helpful AI assistant. Here's our conversation so far:\n"
        for message in conversation_history[-5:]:
            context += f"{message.role.title()}: {message.content}\n"

        return context


# ✅ This is safe now (won’t crash)
ai_service = AIService()