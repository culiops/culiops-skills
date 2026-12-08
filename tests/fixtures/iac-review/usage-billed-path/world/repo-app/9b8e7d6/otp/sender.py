import os
import secrets

import boto3

from otp.store import save_code

_sns = boto3.client("sns")


def send_code(phone_number: str) -> None:
    code = f"{secrets.randbelow(10**6):06d}"
    save_code(phone_number, code)
    _sns.publish(
        PhoneNumber=phone_number,
        Message=f"Your login code is {code}",
        MessageAttributes={
            "AWS.SNS.SMS.SenderID": {"DataType": "String", "StringValue": os.environ["SMS_SENDER_ID"]},
        },
    )
