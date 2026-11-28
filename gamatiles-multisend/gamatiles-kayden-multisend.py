#!/usr/bin/env python3
"""
Gama KAYDEN multisend — GIWA Sepolia (chain 91342).

Sends KAYDEN from the creator wallet to a list of recipients in batches via
Multicall3 aggregate3 (transferFrom, so ONE approve tx covers all batches).

USAGE (run on YOUR OWN machine — the private key never leaves it):
    pip install web3
    export PRIVATE_KEY='0x...'        # key of 0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB
    python3 gamatiles-aura-multisend.py --dist gamatiles-kayden-dist-kol.json --dry-run
    python3 gamatiles-aura-multisend.py --dist gamatiles-kayden-dist-kol.json --run

SAFETY:
- Refuses to run unless chain ID is 91342 (GIWA Sepolia) AND the key's address
  is exactly the expected sender (0x0bf6...). Never prints the private key.
- Checks KAYDEN balance >= total before sending anything.
- Simulates each chunk with eth_call before broadcasting it.
- Progress is saved to gamatiles-kayden-multisend-state.json — re-running resumes
  unfinished chunks instead of double-sending.
- After all chunks, verifies every recipient's balance grew by the full amount
  (pre-balances are recorded before the first send).
"""
import argparse
import json
import os
import sys
import time

from web3 import Web3

RPC = "https://sepolia-rpc.giwa.io"
CHAIN_ID = 91342
TOKEN = "0x2dce21fa420472fa6ee63db9c51075815e513333"  # KAYDEN
SENDER = "0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB"  # IpongJk (creator)
MULTICALL3 = "0xcA11bde05977b3631167028862bE2a173976CA11"
CHUNK = 100  # transferFrom calls per aggregate3 tx
DECIMALS = 18

ERC20_ABI = [
    {"name": "balanceOf", "type": "function", "inputs": [{"name": "a", "type": "address"}], "outputs": [{"name": "", "type": "uint256"}], "stateMutability": "view"},
    {"name": "allowance", "type": "function", "inputs": [{"name": "o", "type": "address"}, {"name": "s", "type": "address"}], "outputs": [{"name": "", "type": "uint256"}], "stateMutability": "view"},
    {"name": "approve", "type": "function", "inputs": [{"name": "s", "type": "address"}, {"name": "amt", "type": "uint256"}], "outputs": [{"name": "", "type": "bool"}], "stateMutability": "nonpayable"},
    {"name": "decimals", "type": "function", "inputs": [], "outputs": [{"name": "", "type": "uint8"}], "stateMutability": "view"},
]
MULTICALL_ABI = [
    {"name": "aggregate3", "type": "function",
     "inputs": [{"name": "calls", "type": "tuple[]", "components": [
         {"name": "target", "type": "address"},
         {"name": "allowFailure", "type": "bool"},
         {"name": "callData", "type": "bytes"}]}],
     "outputs": [{"name": "returnData", "type": "tuple[]", "components": [
         {"name": "success", "type": "bool"},
         {"name": "returnData", "type": "bytes"}]}],
     "stateMutability": "payable"},
]


def load_dist(path):
    with open(path) as f:
        dist = json.load(f)
    seen = set()
    for d in dist:
        addr = Web3.to_checksum_address(d["address"])
        assert addr not in seen, f"duplicate address {addr}"
        assert addr.lower() != SENDER.lower(), "dist list contains the sender"
        assert d["kayden"] > 0
        seen.add(addr)
        d["address"] = addr
    return dist


def batched_balances(w3, mc, token, addrs):
    """Read balanceOf for many addresses via Multicall3 static calls."""
    out = {}
    for i in range(0, len(addrs), CHUNK):
        batch = addrs[i:i + CHUNK]
        calls = [(token.address, True, token.encode_abi("balanceOf", [a])) for a in batch]
        res = mc.functions.aggregate3(calls).call()
        for a, (ok, data) in zip(batch, res):
            assert ok, f"balanceOf failed for {a}"
            out[a] = int.from_bytes(data, "big")
    return out


def send_wait(w3, acct, tx, label):
    tx["nonce"] = w3.eth.get_transaction_count(acct.address)
    tx["gasPrice"] = w3.eth.gas_price
    signed = acct.sign_transaction(tx)
    h = w3.eth.send_raw_transaction(signed.raw_transaction)
    print(f"  [{label}] sent {h.hex()}", flush=True)
    rc = w3.eth.wait_for_transaction_receipt(h, timeout=300)
    if rc["status"] != 1:
        raise RuntimeError(f"[{label}] tx FAILED: {h.hex()}")
    print(f"  [{label}] confirmed block {rc['blockNumber']} gas {rc['gasUsed']}", flush=True)
    return rc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default="gamatiles-kayden-dist-kol.json")
    ap.add_argument("--state", default="gamatiles-kayden-multisend-state.json")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--run", action="store_true")
    args = ap.parse_args()
    if args.run == args.dry_run:
        print("Pick exactly one: --dry-run or --run")
        sys.exit(2)

    dist = load_dist(args.dist)
    total = sum(d["kayden"] for d in dist)
    total_raw = total * 10 ** DECIMALS
    print(f"Recipients: {len(dist)}  each: {dist[0]['kayden']} KAYDEN  total: {total} KAYDEN")

    w3 = Web3(Web3.HTTPProvider(RPC))
    assert w3.eth.chain_id == CHAIN_ID, f"wrong chain {w3.eth.chain_id}"
    token = w3.eth.contract(address=Web3.to_checksum_address(TOKEN), abi=ERC20_ABI)
    mc = w3.eth.contract(address=Web3.to_checksum_address(MULTICALL3), abi=MULTICALL_ABI)
    assert token.functions.decimals().call() == DECIMALS
    bal = token.functions.balanceOf(Web3.to_checksum_address(SENDER)).call()
    print(f"Sender KAYDEN balance: {bal / 10**DECIMALS:,.2f}  (need {total:,})")
    assert bal >= total_raw, "INSUFFICIENT KAYDEN BALANCE"
    allow = token.functions.allowance(Web3.to_checksum_address(SENDER),
                                     Web3.to_checksum_address(MULTICALL3)).call()
    print(f"Multicall3 allowance: {allow / 10**DECIMALS:,.2f} KAYDEN")

    state = {}
    if os.path.exists(args.state):
        state = json.load(open(args.state))
    chunks = [dist[i:i + CHUNK] for i in range(0, len(dist), CHUNK)]
    print(f"Chunks: {len(chunks)} x up to {CHUNK} transfers")

    if args.dry_run:
        print("DRY RUN OK — nothing signed, nothing sent.")
        print(f"Would send {len(chunks)} aggregate3 txs + "
              f"{'1 approve tx' if allow < total_raw else '0 approve txs (allowance already enough)'}")
        return

    pk = os.environ.get("PRIVATE_KEY", "")
    assert pk, "Set PRIVATE_KEY env var (0x...). It is never printed or saved."
    acct = w3.eth.account.from_key(pk)
    assert acct.address.lower() == SENDER.lower(), \
        f"Key is for {acct.address}, expected sender {SENDER} — refusing to run."

    # 1) Record pre-balances (so the final check measures the real increase).
    if "pre_balances" not in state:
        print("Recording pre-balances ...", flush=True)
        state["pre_balances"] = batched_balances(
            w3, mc, token, [d["address"] for d in dist])
        json.dump(state, open(args.state, "w"))
        print("  pre-balances saved", flush=True)

    # 2) Approve Multicall3 once, if needed.
    if allow < total_raw:
        print("Approving Multicall3 ...", flush=True)
        tx = token.functions.approve(Web3.to_checksum_address(MULTICALL3),
                                    total_raw).build_transaction(
            {"from": acct.address, "chainId": CHAIN_ID})
        send_wait(w3, acct, tx, "approve")
        state["approve_done"] = True
        json.dump(state, open(args.state, "w"))
    else:
        print("Allowance already covers the total — skipping approve.")

    # 3) Send the chunks (resume: skip chunks already recorded as done).
    done = set(state.get("done_chunks", []))
    sender = Web3.to_checksum_address(SENDER)
    for ci, chunk in enumerate(chunks):
        if ci in done:
            print(f"Chunk {ci + 1}/{len(chunks)} already done — skipping")
            continue
        calls = [(token.address, True,
                  token.encode_abi("transferFrom", [sender, d["address"],
                                                    d["kayden"] * 10 ** DECIMALS]))
                 for d in chunk]
        # Simulate first: a revert here means STOP, do not broadcast.
        mc.functions.aggregate3(calls).call({"from": acct.address})
        tx = mc.functions.aggregate3(calls).build_transaction(
            {"from": acct.address, "chainId": CHAIN_ID})
        tx["gas"] = int(w3.eth.estimate_gas(tx) * 1.2)
        send_wait(w3, acct, tx, f"chunk {ci + 1}/{len(chunks)}")
        done.add(ci)
        state["done_chunks"] = sorted(done)
        json.dump(state, open(args.state, "w"))
        time.sleep(1)

    # 4) Verify every recipient gained the full amount.
    print("Verifying recipient balances ...", flush=True)
    post = batched_balances(w3, mc, token, [d["address"] for d in dist])
    pre = {Web3.to_checksum_address(k): v for k, v in state["pre_balances"].items()}
    bad = []
    for d in dist:
        got = post[d["address"]] - pre[d["address"]]
        if got < d["kayden"] * 10 ** DECIMALS:
            bad.append((d["address"], got / 10 ** DECIMALS, d["kayden"]))
    if bad:
        print(f"VERIFY FAILED for {len(bad)} recipients (first 10): {bad[:10]}")
        sys.exit(3)
    print(f"ALL {len(dist)} RECIPIENTS VERIFIED — total sent {total:,} KAYDEN")
    print("Done.")


if __name__ == "__main__":
    main()
