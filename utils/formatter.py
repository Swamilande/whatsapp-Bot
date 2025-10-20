"""Message formatter for WhatsApp postings."""
from typing import Dict


def format_message(item: Dict) -> str:
    """Return a nicely formatted message string for WhatsApp."""
    lines = []
    lines.append("🔔 New Opportunity Alert")
    if item.get("title"):
        lines.append(f"*{item.get('title')}*")
    if item.get("summary"):
        lines.append(item.get("summary"))
    if item.get("date"):
        lines.append(f"📅 {item.get('date')}")
    if item.get("link"):
        lines.append(f"🔗 {item.get('link')}")
    if item.get("source"):
        lines.append(f"🏷️ Source: {item.get('source')}")
    lines.append("\nReply with 'apply' or visit the link to learn more.")
    return "\n".join(lines)
