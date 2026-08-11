from dataclasses import dataclass


@dataclass
class AuthResultDTO:
    """خروجی ثبت‌نام یا ورود موفق: اطلاعات کاربر به‌همراه توکن احراز هویت."""
    user_id: int
    username: str
    email: str
    token: str
