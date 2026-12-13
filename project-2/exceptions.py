from fastapi.responses import JSONResponse
from fastapi import Request

class PinCodeNotFoundException(Exception):
    def __init__(self, pincode: str):
        self.pincode = pincode

class InvalidPinCodeException(Exception):
    def __init__(self, pincode: str, reason: str = "Invalid Format"):
        self.pincode = pincode
        self.reason = reason

# Custom exception handler

async def pincode_not_found_handler(request: Request, exc : PinCodeNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "message": f"Pincode {exc.pincode} not found.",
            "error" : "pincode_not_found"
            }
    )

async def invalid_pincode_exception_handler(request: Request, exc : InvalidPinCodeException):
    return JSONResponse(
        status_code=400,
        content={
            "message": f"Invalid Pincode {exc.pincode}. {exc.reason}",
            "error" : "invalid_pincode_exception"
        }
    )
