import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xf592cc3465efa5f288bd3f66f920c6e8ade71bc101bc4c5c1e2f518f1bad6c45"
wallet = "0x3f07B2471eD7a55Eb67D26b7ed29E62D4Fd65F16"
wbnb = "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"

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
wbnb_c = w3.eth.contract(address=Web3.to_checksum_address(wbnb), abi=erc20_abi)
wbnb_bal = wbnb_c.functions.balanceOf(Web3.to_checksum_address(wallet)).call()
print("wbnb_raw:", wbnb_bal)
print("wbnb_exact:", wbnb_bal == 3450506607455916)
bnb_bal = w3.eth.get_balance(wallet)
print("bnb_wei:", bnb_bal)

with open("tannn-claim1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "wbnbRaw": wbnb_bal, "bnbWei": bnb_bal}, f, indent=2)
