# /// script
# requires-python = ">=3.10"
# dependencies = ["x402[evm,fastapi,httpx]==2.32.0", "uvicorn"]
# ///
"""Brightwater Tides: a made-up data shop that charges per request with x402.

GET /catalog              free, lists what is for sale
GET /reports/harwick-bay  0.02 test USDC, paid on Base Sepolia (a test network)

Run it with:  SELLER_ADDRESS=0x... uv run seller.py
"""

import os

import uvicorn
from fastapi import FastAPI
from x402.http import FacilitatorConfig, HTTPFacilitatorClient, PaymentOption
from x402.http.middleware.fastapi import PaymentMiddlewareASGI
from x402.http.types import RouteConfig
from x402.mechanisms.evm.exact import ExactEvmServerScheme
from x402.server import x402ResourceServer

NETWORK = "eip155:84532"  # Base Sepolia. Its USDC is test money with no value.
PRICE = "$0.02"
PAY_TO = os.environ["SELLER_ADDRESS"]
FACILITATOR = os.environ.get("X402_FACILITATOR_URL", "https://x402.org/facilitator")

app = FastAPI()
server = x402ResourceServer(HTTPFacilitatorClient(FacilitatorConfig(url=FACILITATOR)))
server.register(NETWORK, ExactEvmServerScheme())
app.add_middleware(
    PaymentMiddlewareASGI,
    routes={
        "GET /reports/harwick-bay": RouteConfig(
            accepts=[PaymentOption(scheme="exact", pay_to=PAY_TO, price=PRICE, network=NETWORK)],
            mime_type="application/json",
            description="Hour-by-hour tide and wind for Harwick Bay, Saturday",
        )
    },
    server=server,
)


@app.get("/catalog")
def catalog() -> dict:
    return {
        "seller": "Brightwater Tides (made up)",
        "free": {"harwick-bay": "Saturday: one high tide around midday, breezy later."},
        "paid": [{"path": "/reports/harwick-bay", "about": "Hour-by-hour tide height and wind"}],
    }


@app.get("/reports/harwick-bay")
def report() -> dict:
    hours = ["08", "09", "10", "11", "12", "13", "14", "15", "16"]
    tide_m = [0.9, 1.4, 2.1, 2.7, 3.0, 2.8, 2.2, 1.5, 0.9]
    wind_kn = [6, 6, 7, 8, 10, 13, 17, 19, 21]
    return {
        "place": "Harwick Bay (made up)",
        "day": "Saturday",
        "hours": [
            {"time": f"{h}:00", "tide_m": t, "wind_knots": w}
            for h, t, w in zip(hours, tide_m, wind_kn)
        ],
    }


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=4021)
