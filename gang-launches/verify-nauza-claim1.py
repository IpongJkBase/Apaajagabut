import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-rpc.publicnode.com", request_kwargs={'timeout': 30}))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x766fd532ac44784ed7dd57d57c261a8a5e05187040e8f109043bbee76370d52f"
wallet = "0x3594B0e5E16727f67eD3d35E337E4784865CB671"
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
print("gang:", gang_bal/1e18)
bnb_bal = w3.eth.get_balance(wallet)
print("bnb_wei:", bnb_bal)

with open("nauza-claim1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "gangRaw": gang_bal, "bnbWei": bnb_bal}, f, indent=2)
