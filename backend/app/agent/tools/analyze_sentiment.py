"""Tool 6: Analyze sentiment."""
from typing import Dict, Any
from app.services.llm_service import LLMService

async def analyze_sentiment_tool(llm_service: LLMService, args: Dict[str, Any]) -> Dict[str, Any]:
    text = args.get("text")
    if not text:
        return {"error": "Text is required"}
    result = await llm_service.analyze_sentiment(text)
    sentiment = result.get("sentiment", "neutral")
    score = result.get("score", 0.5)
    interpretation = "The interaction went well!" if sentiment == "positive" else "There may be concerns to address." if sentiment == "negative" else "Neutral interaction."
    return {"sentiment": sentiment, "score": score, "interpretation": interpretation}
