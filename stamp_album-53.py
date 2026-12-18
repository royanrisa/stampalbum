# === Stage 53: Профили пользователей ===
# Project: StampAlbum
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Optional


@dataclass
class UserProfile:
    user_id: str
    username: str
    country: str = "Worldwide"
    active: bool = False

    def activate(self) -> None:
        for profile in ALL_PROFILES:
            profile.active = (profile is self)

    def is_active(self) -> bool:
        return self.active


ALL_PROFILES: list[UserProfile] = [
    UserProfile("default", "Collector", "Worldwide"),
    UserProfile("beginner", "Newbie", "Europe"),
    UserProfile("expert", "Expert", "Asia"),
]


def find_profile(user_id: str) -> Optional[UserProfile]:
    for profile in ALL_PROFILES:
        if profile.user_id == user_id:
            return profile
    return None


def activate_profile(user_id: str) -> Optional[UserProfile]:
    profile = find_profile(user_id)
    if profile is not None:
        profile.activate()
    return profile


def current_profile() -> Optional[UserProfile]:
    for profile in ALL_PROFILES:
        if profile.is_active():
            return profile
    return None


def list_profiles() -> list[UserProfile]:
    return list(ALL_PROFILES)
