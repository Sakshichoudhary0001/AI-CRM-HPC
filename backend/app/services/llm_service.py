"""LLM Service with Groq integration."""
import json
from typing import Dict, Any, List
from groq import AsyncGroq
from app.config import settings
from app.schemas.interaction import EnrichmentResult

class LLMService:
    def __init__(self):
        self.client = AsyncGroq(api_key=settings.groq_api_key)
        self.primary_model = settings.primary_llm_model
        self.fallback_model = settings.fallback_llm_model

    async def chat(self, messages: List[Dict[str, str]], system_prompt: str = None, temperature: float = 0.7) -> str:
        formatted_messages = []
        if system_prompt:
            formatted_messages.append({"role": "system", "content": system_prompt})
        formatted_messages.extend(messages)
        try:
            response = await self.client.chat.completions.create(
                model=self.primary_model, messages=formatted_messages, temperature=temperature, max_tokens=1024)
            return response.choices[0].message.content
        except Exception:
            response = await self.client.chat.completions.create(
                model=self.fallback_model, messages=formatted_messages, temperature=temperature, max_tokens=1024)
            return response.choices[0].message.content

    async def enrich_interaction(self, raw_notes: str) -> EnrichmentResult:
        system_prompt = '''Analyze HCP interaction notes. Respond ONLY with JSON:
{"summary": "2-3 sentences", "sentiment": "positive|neutral|negative", "sentiment_score": 0.0-1.0,
"key_topics": ["topic1"], "products_discussed": ["product1"], "action_items": ["action1"],
"follow_up_suggestions": ["suggestion1"]}'''
        response = await self.chat([{"role": "user", "content": raw_notes}], system_prompt, 0.3)
        try:
            json_str = response.strip().replace("```json", "").replace("```", "")
            data = json.loads(json_str)
            return EnrichmentResult(**data)
        except:
            return EnrichmentResult(summary="Unable to generate summary.", sentiment="neutral",
                sentiment_score=0.5, key_topics=[], products_discussed=[], action_items=[], follow_up_suggestions=[])

    async def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        system_prompt = '''Analyze sentiment. Respond ONLY with JSON: {"sentiment": "positive|neutral|negative", "score": 0.0-1.0}'''
        response = await self.chat([{"role": "user", "content": text}], system_prompt, 0.2)
        try:
            return json.loads(response.strip().replace("```json", "").replace("```", ""))
        except:
            return {"sentiment": "neutral", "score": 0.5}

    async def summarize(self, text: str) -> str:
        response = await self.chat([{"role": "user", "content": text}], "Summarize in 2-3 sentences:", 0.3)
        return response.strip()

    async def extract_form_data(self, text: str) -> Dict[str, Any]:
        system_prompt = '''Extract HCP interaction details from text. Respond ONLY with JSON:
{
  "hcp_name": "extracted name or empty string",
  "interaction_type": "meeting|phone_call|video_call|email|conference",
  "interaction_date": "YYYY-MM-DD or empty string",
  "interaction_time": "HH:MM or empty string",
  "attendees": "comma-separated names or empty string",
  "topics_discussed": "discussion topics",
  "materials_shared": ["material1", "material2"],
  "samples_distributed": ["sample1", "sample2"],
  "sentiment": "positive|neutral|negative",
  "outcomes": "key outcomes or agreements",
  "followup_actions": "next steps or tasks",
  "confidence": 0.0-1.0
}
Extract as much as possible. Use empty string or empty array if not mentioned.'''
        response = await self.chat([{"role": "user", "content": text}], system_prompt, 0.2)
        try:
            json_str = response.strip().replace("```json", "").replace("```", "")
            data = json.loads(json_str)
            return data
        except:
            return {
                "hcp_name": "",
                "interaction_type": "meeting",
                "interaction_date": "",
                "interaction_time": "",
                "attendees": "",
                "topics_discussed": text,
                "materials_shared": [],
                "samples_distributed": [],
                "sentiment": "neutral",
                "outcomes": "",
                "followup_actions": "",
                "confidence": 0.0
            }

    async def generate_response(self, user_message: str, context: Dict, conversation_history: List[Dict]) -> str:
        system_prompt = f"You are an AI CRM assistant. Help log HCP interactions. Context: {json.dumps(context)}"
        return await self.chat(conversation_history + [{"role": "user", "content": user_message}], system_prompt, 0.7)
