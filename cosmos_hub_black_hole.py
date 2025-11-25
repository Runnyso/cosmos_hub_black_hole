import requests, time

def black_hole():
    print("Cosmos Hub — Black Hole Event Horizon Monitor")
    seen = set()
    while True:
        r = requests.get("https://api.mintscan.io/v1/cosmos/txs?page=1&limit=40")
        for tx in r.json().get("data", []):
            h = tx["hash"]
            if h in seen: continue
            seen.add(h)
            
            # Detect massive single-message delegations or undelegations
            msgs = tx.get("messages", [])
            for msg in msgs:
                if msg["type"] != "/cosmos.staking.v1beta1.MsgUndelegate": continue
                amount = int(msg["value"]["amount"])
                if amount > 5_000_000_000:  # >5M ATOM (~$40M+)
                    delegator = msg["value"]["delegator_address"]
                    validator = msg["value"]["validator_address"]
                    days = "instant" if amount > 10_000_000_000 else "21 days"
                    print(f"EVENT HORIZON BREACH\n"
                          f"{amount/1e6:,.1f} ATOM entering black hole\n"
                          f"Delegator: {delegator[:14]}...\n"
                          f"→ Leaving validator {validator[-12:]}\n"
                          f"Escape window: {days}\n"
                          f"https://mintscan.io/cosmos/txs/{h}\n"
                          f"→ Gravity just increased. Price feels it in {days}.\n"
                          f"→ This is not selling. This is escape velocity.\n"
                          f"{'⚫'*50}\n")
        time.sleep(2.8)

if __name__ == "__main__":
    black_hole()
