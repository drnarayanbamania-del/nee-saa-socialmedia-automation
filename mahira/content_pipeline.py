"""Small, dependency-free helpers for the Mahira Instagram content workflow."""
from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Literal
from zoneinfo import ZoneInfo

ContentType = Literal["POST", "REEL", "STORY"]


@dataclass
class ContentDraft:
    content_type: ContentType
    hook: str
    caption: str
    hashtags: list[str]
    media_url: str | None = None
    ai_generated: bool = True


def validate_draft(draft: ContentDraft) -> list[str]:
    """Return validation errors; an empty list means the draft is structurally ready."""
    errors: list[str] = []
    if draft.content_type not in ("POST", "REEL", "STORY"):
        errors.append("Unsupported Instagram content type.")
    if not draft.caption.strip() and draft.content_type != "STORY":
        errors.append("Caption is required for POST and REEL.")
    if not draft.media_url or not draft.media_url.startswith(("https://", "http://")):
        errors.append("A real, reachable media URL is required before scheduling.")
    if draft.content_type == "REEL" and draft.media_url and not any(
        draft.media_url.lower().split("?")[0].endswith(ext)
        for ext in (".mp4", ".mov", ".m4v")
    ):
        errors.append("REEL media must be a video URL (.mp4, .mov or .m4v).")
    if len(draft.caption) > 2200:
        errors.append("Instagram caption exceeds 2,200 characters.")
    if any(not tag.startswith("#") for tag in draft.hashtags):
        errors.append("Every hashtag must start with #.")
    return errors


def local_now() -> str:
    """Current local time in the account's configured timezone."""
    return datetime.now(ZoneInfo("Asia/Kolkata")).isoformat()


def draft_to_dict(draft: ContentDraft) -> dict:
    return asdict(draft)
