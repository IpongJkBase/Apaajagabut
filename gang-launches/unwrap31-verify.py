import json
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware
w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed3.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
WBNB = "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"
jooz = "0x61B86615f0f36cb0158344434B4727f1029A2f9A"
txhash = "0xa0ad7af4db202bd167f5aab5ada383dedac3f643ab6b0545529098eb6ca95035"
r = w3.eth.wait_for_transaction_receipt(txhash, timeout=300)
tx = w3.eth.get_transaction(txhash)
erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
c = w3.eth.contract(address=Web3.to_checksum_address(WBNB), abi=erc20_abi)
wbnb_raw = c.functions.balanceOf(Web3.to_checksum_address(jooz)).call()
bnb = w3.eth.get_balance(Web3.to_checksum_address(jooz))
print("status:", r.status, "block:", r.blockNumber, "gasUsed:", r.gasUsed, "gas_bnb:", float(w3.from_wei(r.gasUsed * tx.gasPrice, "ether")))
print("wbnb_raw_after:", wbnb_raw)
print("wbnb_exactly_zero:", wbnb_raw == 0)
print("jooz_bnb_after:", float(w3.from_wei(bnb, "ether")))
print("expected_bnb:", 0.000236710994692995 + 0.000944406328266894 - float(w3.from_wei(r.gasUsed * tx.gasPrice, "ether")))
json.dump({"tx": txhash, "block": r.blockNumber, "gasUsed": r.gasUsed, "gasBnb": float(w3.from_wei(r.gasUsed * tx.gasPrice, "ether")), "status": r.status, "wbnbRawAfter": wbnb_raw, "joozBnbAfter": float(w3.from_wei(bnb, "ether"))}, open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/unwrap31-verified.json","w"), indent=2)
