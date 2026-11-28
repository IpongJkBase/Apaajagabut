import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-rpc.publicnode.com", request_kwargs={'timeout': 30}))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x508cbff30c5e50408a1d01c7c2c8f91fc26b27bce83ebdab69b01f861e185c8c"
wallet = "0x36ED873E9829bE142a2e752b9D6B61Dcf67c6bc5"
gang = "0x0c6302401aa5325C2E36F170f52C00B1d220B405"

rcpt = None
for _ in range(40):
    try:
        rcpt = w3.eth.get_transaction_receipt(tx_hash)
        if rcpt is not None:
            break
    except Exception:
        pass
    time.sleep(2)
print("receipt:", rcpt is not None, "status:", rcpt.status if rcpt else None, "block:", rcpt.blockNumber if rcpt else None, "gas:", rcpt.gasUsed if rcpt else None)
tx = w3.eth.get_transaction(tx_hash)
print("gasPrice_gwei:", tx.gasPrice / 1e9)

erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
gang_c = w3.eth.contract(address=Web3.to_checksum_address(gang), abi=erc20_abi)
gang_bal = gang_c.functions.balanceOf(Web3.to_checksum_address(wallet)).call()
print("gang_raw:", gang_bal)
print("gang_exact:", gang_bal == 1116439845832684049317)
bnb_bal = w3.eth.get_balance(wallet)
print("bnb_wei:", bnb_bal)

with open("cukimai-claim1-agc-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "gangRaw": gang_bal, "bnbWei": bnb_bal}, f, indent=2)
