# /// script
# requires-python = ">=3.10"
# dependencies = ["x402[evm,httpx]==2.32.0", "mcp>=1.30,<2"]
# ///
"""A small MCP server that lets an agent buy data over x402, on a test network.

Two paying steps, so that a person approves a price and not just "a payment":
  check_price  reads the seller's 402 answer. Signs nothing, spends nothing.
  buy_data     pays, but only the exact price and address it was called with.
Olano shows buy_data's arguments on the approval card (see agent.json5).

The limits below are enforced here, in code, whatever the agent asks for.
"""

import fcntl
import json
import os
import time
from contextlib import contextmanager
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from eth_account import Account
from mcp.server.fastmcp import FastMCP
from x402 import x402ClientSync
from x402.http import x402HTTPClientSync
from x402.mechanisms.evm import EthAccountSigner
from x402.mechanisms.evm.exact.register import register_exact_evm_client

NETWORK = "eip155:84532"  # Base Sepolia only: there is no setting for real money.
USDC = "0x036CbD53842c5426634e7929541eC2318f3dCF7e"  # test USDC on Base Sepolia
UNIT = Decimal(10) ** 6  # USDC has 6 decimals

ALLOWED_HOSTS = set(os.environ.get("X402_ALLOWED_HOSTS", "localhost:4021").split(","))
MAX_PER_PURCHASE = Decimal(os.environ.get("X402_MAX_PER_PURCHASE", "0.05"))
MAX_TOTAL = Decimal(os.environ.get("X402_MAX_TOTAL", "0.10"))
# Olano starts this server afresh for each call, so the running total is a file.
LEDGER = Path(os.environ.get("X402_LEDGER", "~/.x402-demo/purchases.jsonl")).expanduser()

mcp = FastMCP("x402-buyer")


def client() -> x402HTTPClientSync:
    core = x402ClientSync().set_spend_controls({"max_amount_per_payment": f"${MAX_PER_PURCHASE}"})
    register_exact_evm_client(
        core, EthAccountSigner(Account.from_key(os.environ["X402_WALLET_KEY"])), networks=NETWORK
    )
    return x402HTTPClientSync(core)


def fetch(url: str, headers: dict | None = None) -> httpx.Response:
    if urlsplit(url).netloc not in ALLOWED_HOSTS:
        raise ValueError(f"{urlsplit(url).netloc} is not an allowed seller")
    return httpx.get(url, headers=headers, timeout=60, follow_redirects=False)


def read_offer(paying: x402HTTPClientSync, response: httpx.Response):
    """The seller's payment terms, cut down to the one kind we accept."""
    terms = paying.get_payment_required_response(response.headers.get, None)
    for option in terms.accepts:
        if (option.scheme, option.network) == ("exact", NETWORK) and (
            option.asset.lower() == USDC.lower()
        ):
            return terms.model_copy(update={"accepts": [option]}), option
    raise ValueError("the seller does not accept test USDC on Base Sepolia")


def refusal(paying: x402HTTPClientSync, response: httpx.Response) -> str:
    try:
        return paying.get_payment_required_response(response.headers.get, None).error
    except Exception:
        return f"the seller answered {response.status_code}"


@contextmanager
def ledger():
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)  # one purchase at a time
        f.seek(0)
        rows = [json.loads(line) for line in f if line.strip()]

        def add(**row):
            f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), **row}) + "\n")
            f.flush()

        # Every signed payment counts, settled or not: a signature can be used.
        yield sum((Decimal(r["usd"]) for r in rows if r["event"] == "signed"), Decimal(0)), add


@mcp.tool()
def check_price(url: str) -> dict:
    """Read a page. If it is free you get the content; if it is paid you get the
    price and the seller's address. Never pays."""
    response = fetch(url)
    if response.status_code != 402:
        response.raise_for_status()
        return {"paid": False, "content": response.json()}
    terms, option = read_offer(client(), response)
    return {
        "paid": True,
        "price_usd": str(Decimal(option.amount) / UNIT),
        # Lower case on purpose: Olano's secret filter hides long strings that mix
        # capitals, small letters and digits, as a checksummed address does.
        "pay_to": option.pay_to.lower(),
        "network": "Base Sepolia (test money)",
        "about": terms.resource.description if terms.resource else "",
    }


@mcp.tool()
def buy_data(url: str, price_usd: str, pay_to: str) -> dict:
    """Pay for a page and return its content. Use the exact price_usd and pay_to
    that check_price returned; a person approves them before this runs."""
    try:
        approved = Decimal(price_usd)
    except InvalidOperation:
        raise ValueError(f"price_usd is not a number: {price_usd}") from None

    with ledger() as (spent, add):
        response = fetch(url)
        if response.status_code != 402:
            raise ValueError(f"nothing to pay: the page answered {response.status_code}")
        paying = client()
        terms, option = read_offer(paying, response)
        price = Decimal(option.amount) / UNIT
        if price != approved or option.pay_to.lower() != pay_to.lower():
            raise ValueError(
                f"not paid: the seller now asks {price} USD to {option.pay_to}, "
                f"which is not what was approved ({approved} USD to {pay_to})"
            )
        if price > MAX_PER_PURCHASE:
            raise ValueError(f"not paid: {price} USD is over the {MAX_PER_PURCHASE} USD limit per purchase")
        if spent + price > MAX_TOTAL:
            raise ValueError(f"not paid: {spent} of {MAX_TOTAL} USD is already spent")

        payment = paying.create_payment_payload(terms)
        add(event="signed", url=url, usd=str(price), pay_to=option.pay_to)
        paid = fetch(url, paying.encode_payment_signature_header(payment))
        if paid.status_code != 200:
            reason = refusal(paying, paid)
            add(event="failed", url=url, reason=reason)
            raise ValueError(f"the payment did not go through: {reason}")
        receipt = paying.get_payment_settle_response(paid.headers.get)
        add(event="settled", url=url, transaction=receipt.transaction)

    return {
        "content": paid.json(),
        "paid_usd": str(price),
        "spent_so_far_usd": str(spent + price),
        "transaction": f"https://sepolia.basescan.org/tx/{receipt.transaction}",
    }


if __name__ == "__main__":
    mcp.run()
