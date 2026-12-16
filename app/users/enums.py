from enum import StrEnum


class SubscriptionLevel(StrEnum):
    FREE = 'free'
    STARTER = 'free'
    PRO = 'pro'


class UserRole(StrEnum):
    USER = 'user'
    ADMIN = 'admin'
