#!/usr/bin/env python
"""ابزار خط فرمان جنگو برای مدیریت پروژه."""
import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moviesite.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "جنگو نصب نیست یا در PYTHONPATH نیست. "
            "مطمئن شو virtualenv رو فعال کردی و pip install -r requirements.txt رو زدی."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
