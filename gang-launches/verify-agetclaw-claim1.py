import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x1ffcac2c3cbee326cf16c48651f5861040513c0d1edb833675841385f05533b5"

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

wbnb = "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"
erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
c = w3.eth.contract(address=Web3.to_checksum_address(wbnb), abi=erc20_abi)
wbnb_bal = c.functions.balanceOf("0x0c10510FA72719d959deBD10e660013914adf0F9").call()
print("agetclaw_wbnb_raw:", wbnb_bal)
print("agetclaw_wbnb:", wbnb_bal / 1e18)
print("wbnb_eq_preview:", wbnb_bal == 3128779651508094)
bal = w3.eth.get_balance("0x0c10510FA72719d959deBD10e660013914adf0F9")
print("agetclaw_bnb_wei:", bal)

with open("agetclaw-claim1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "wbnbRaw": wbnb_bal, "agetclawBnbWei": bal}, f, indent=2)
