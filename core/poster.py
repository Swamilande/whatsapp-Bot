"""Poster: formats and sends messages to WhatsApp Cloud API (mockable).

This module provides a send_messages function that accepts summarized items and posts them.
When WHATSAPP_TOKEN is missing the function will print messages instead of performing HTTP requests.
"""
from typing import List, Dict
from loguru import logger
import requests
from config import config as cfg
from utils.formatter import format_message


def send_messages(items: List[Dict]) -> List[Dict]:
    """Send formatted messages to WhatsApp. Returns list of results per item."""
    results = []
    token = cfg.WHATSAPP_TOKEN
    phone_id = cfg.WHATSAPP_PHONE_NUMBER_ID
    recipient = cfg.WHATSAPP_RECIPIENT_ID
    for it in items:
        text = format_message(it)
        payload = {"messaging_product": "whatsapp", "to": recipient, "type": "text", "text": {"body": text}}
        if token and phone_id and recipient:
            url = f"https://graph.facebook.com/v16.0/{phone_id}/messages"
            headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
            try:
                resp = requests.post(url, json=payload, headers=headers, timeout=10)
                resp.raise_for_status()
                logger.info(f"Posted to WhatsApp: {it.get('title')}")
                results.append({"id": it.get("id"), "status": "posted", "response": resp.json()})
            except Exception as e:
                logger.exception(f"WhatsApp post failed: {e}")
                results.append({"id": it.get("id"), "status": "failed", "error": str(e)})
        else:
            # Mock behavior
            logger.info(f"MOCK POST to WhatsApp for: {it.get('title')}\n{text}")
            print("--- MOCK WHATSAPP MESSAGE ---")
            print(text)
            print("----------------------------")
            results.append({"id": it.get("id"), "status": "mocked"})
    return results


if __name__ == "__main__":
    send_messages([{"id":"1","title":"Test","summary":"Short","link":"http://x","date":"2025-10-01","source":"mock"}])
