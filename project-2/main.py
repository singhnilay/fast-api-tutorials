from data import METRO_CITIES_DATA
from exceptions import (
    InvalidPinCodeException,
    PinCodeNotFoundException,
    invalid_pincode_exception_handler,
    pincode_not_found_handler,
)
from fastapi import FastAPI
from models import BulkRequest, BulkResponse, LocationResponse, PincodeRequest

pincodes = {item["pincode"]: item for item in METRO_CITIES_DATA}

app = FastAPI(
    title = "Pincode Lookup API",
    description= "Autofill city and state from Indian Pincode during checkout"
)

# register your custom exception handler
app.add_exception_handler(PinCodeNotFoundException, pincode_not_found_handler)
app.add_exception_handler(InvalidPinCodeException, invalid_pincode_exception_handler)


@app.get("/")
def root():
    return {"message" : "Pincode Lookup Connection Successfull."}

@app.get("/pincode/{code}", response_model=LocationResponse)
def lookup_pincode(code: str):
    # your logic to fetch location data from database
    # for now, just return a dummy response
    if len(code) != 6 or not code.isdigit():
        raise InvalidPinCodeException(code)
    if code not in pincodes:
        raise PinCodeNotFoundException(code)

    return pincodes[code]


@app.post("/pincode/bulk", response_model=BulkResponse)
def bulk_lookup(request: BulkRequest):
    results = []
    missing = []

    for code in request.pincodes:
        if code in pincodes:
            results.append(pincodes[code])
        else:
            missing.append(code)

    return BulkResponse(
        status="success",
        found=len(results),
        not_found=len(missing),
        results=results,
        missing=missing
    )
