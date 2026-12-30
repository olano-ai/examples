# Buy data per request with x402, after approval

[x402](https://github.com/x402-foundation/x402) (Apache-2.0) is an open standard
for paying over plain HTTP: a server answers `402 Payment Required` with a price,
the client sends a signed payment, and the server returns the data. There is no
account or API key with the seller. In this demo a made-up kayak school, Saltmarsh
Kayaks, asks its agent whether Saturday suits beginners. The free tide data is not
enough, so the agent finds a report for $0.02 and asks. Olano shows the page, the
price and the seller's address on an approval card. The agent pays only if you
accept, and answers from the report. It uses test money on Base Sepolia, a public
test network, and has no setting for real money.

![The approval card with the page, the price and the seller's address](approval-card.webp)

## What you need

- Olano on your own machine, on Linux or macOS. The sample ran from source (`main`, version 1.2.2).
- A model for the agent. The sample used `openai:gpt-6-luna`, with `OPENAI_API_KEY`.
- [uv](https://docs.astral.sh/uv/). It installs what the two scripts need.
- A new, empty wallet for the agent and an address for the seller. Step 1 makes both.
- Free test USDC for the agent's wallet, from [Circle's faucet](https://faucet.circle.com/).
  No test ETH is needed: the x402 test service that settles the payment pays the fee.

## Steps

1. **Make two wallets**, one for the agent and one for the seller. Run this twice:

   ```bash
   uv run --with eth-account python -c "from eth_account import Account; a = Account.create(); print('address', a.address); print('key', '0x' + a.key.hex())"
   ```

   Never use a wallet that holds real money. From the seller's, you need only the address.

2. **Get test money.** On [Circle's faucet](https://faucet.circle.com/), choose USDC
   and Base Sepolia, and paste the **agent's** address.

3. **Start the seller**, from this folder:

   ```bash
   SELLER_ADDRESS=0xTheSellersAddress uv run seller.py
   ```

   `http://localhost:4021/catalog` is free. `curl -i http://localhost:4021/reports/harwick-bay`
   answers `402 Payment Required`.

4. **Store the agent's key.** On Olano's **Vault** page, add `X402_WALLET_KEY` with the
   agent's key from step 1. Do not paste it in a chat.

5. **Create the agent.** Save [agent.json5](agent.json5) as
   `~/.olano/agents/saltmarsh/agent.json5`, change `/path/to/` to this folder's path,
   and restart Olano. The entry under `security.tools` is what makes `buy_data` wait
   for you.

6. **Switch the chat to Manual mode.** Open a chat with the agent and type `/manual`, or
   click the mode at the top until it reads **Manual**. This step matters: a new
   chat starts in **Auto**, which accepts the payment without asking.

7. **Ask:**

   > Can I run a beginner lesson at Harwick Bay on Saturday, and what is the best two-hour slot?

   The agent reads the free page, finds the price and stops at the approval card.
   Choose **Accept once**. In the sample it answered 10:00 to 12:00 and gave the amount
   paid. Ask again in a new chat and choose **Reject**: nothing is paid, and it says what
   it could not check. Both are in [sample-run.md](sample-run.md).

## Good to know

- **When Olano asks, and when it does not.** Manual mode asks. Auto and Act modes do not,
  even with `approval: "always"`: in Auto, the sample agent paid without a card. By
  Olano's rules, scheduled runs and one-off command-line runs do not ask either, and
  neither do WhatsApp owners unless `chat_approvals` is on. This agent
  therefore has no schedule tools and no heartbeat. Do not connect it to a messenger.
- **The limits hold in every mode.** [x402_buyer.py](x402_buyer.py) enforces them in code:
  one allowed seller, $0.05 per purchase, $0.10 in total, test network only. They are
  in the `env` block of agent.json5. The total is counted in
  `~/.x402-demo/purchases.jsonl`; delete that file to start again.
- **You approve a price, not just "a payment".** The tool asks the seller again before it
  pays, and stops if the price or address differs from the card.
- **A failed payment still counts** towards the total, because a signed payment
  could still be used until it expires.
- **Keep the agent without a shell.** The key goes from the vault to the payment tool and
  not to the model, but a shell on the same machine could look for it.
- **Addresses are in small letters.** Olano's secret filter hides long strings that mix
  capitals, small letters and digits. It replaced the usual mixed-case address with
  `[REDACTED:high_entropy]`, and the first purchase failed.
- **Real sellers.** Anyone can be the seller: the data here is a fixed table. To buy from
  another x402 seller on Base Sepolia, add its host to `X402_ALLOWED_HOSTS` (not tested).

## About the sample

- Run on 2026-12-30 with Olano from source, `main` at `18e50c9` (version 1.2.2), and the
  x402 Python package 2.32.0. Model `openai:gpt-6-luna`.
- **Settled on a local copy, not on the public network.** The approved purchase in
  sample-run.md and the picture ran on a local copy (an Anvil fork, 1.7.1) of Base Sepolia,
  with the real test USDC contract, a balance set by hand and x402's own settlement code
  run locally. The rejected and Auto runs used a local chain with a stand-in token.
- **On the public network**, the same agent and the x402.org test service were run with an
  empty wallet: the service checked the payment and refused it for lack of balance. A
  purchase that settles there has not been run yet.
- Not tested: the faucet in step 2, adding the key on the Vault page (a script stored it),
  other models, and Olano Cloud. The agent was created from agent.json5 with the purchase
  record in another folder. The picture is from the dashboard chat; the rejected and Auto
  runs used the same chat API from a script.
