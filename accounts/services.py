import random
from django.core.cache import cache

def generate_otp():
    return str(random.randint(100000, 999999))


def send_otp_to_mobile(mobile):
    otp = generate_otp()
    cache.set(mobile, otp, timeout=300)  # 5 minutes
    print(f"OTP for {mobile}: {otp}")  # replace with SMS API like Twilio
    return otp


def verify_mobile_otp(mobile, otp):
    cached_otp = cache.get(mobile)
    if cached_otp is None:
        return False
    return cached_otp == otp
