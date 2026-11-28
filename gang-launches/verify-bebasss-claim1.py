import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed2.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xb4bd50149bc6eed435a6203ac6658aece81d6dc71e3fa9c916d730f87db35744"

rcpt = None
for _ in range(40):
    try:
        rcpt = w3.eth.get_transaction_receipt(tx_hash)
        if rcpt is not None:
            break
    except Exception:
        pass
    time.sleep(2)
print("receipt_found:", rcpt is not None)
print("status:", rcpt.status if rcpt else None)
print("block:", rcpt.blockNumber if rcpt else None)
print("gasUsed:", rcpt.gasUsed if rcpt else None)

tx = w3.eth.get_transaction(tx_hash)
print("gasPrice_gwei:", tx.gasPrice / 1e9)

erc20_abi = [{"constant":True,"inputs":[{"name":"","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
wbnb = w3.eth.contract(address=Web3.to_checksum_address("0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"), abi=erc20_abi)
bal_wbnb = wbnb.functions.balanceOf(Web3.to_checksum_address("0x393aB096F2Ccc6A034ea5abd20d5A01Bdd12Fc06")).call()
print("wbnb_raw:", bal_wbnb)
print("wbnb_eq_expected:", bal_wbnb == 2741046831955918)

bal_bnb = w3.eth.get_balance("0x393aB096F2Ccc6A034ea5abd20d5A01Bdd12Fc06")
print("bebasss_bnb_wei:", bal_bnb)

with open("bebasss-claim1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed,
               "gasPriceWei": tx.gasPrice, "wbnbRaw": bal_wbnb,
               "bebasssBnbWei": bal_bnb}, f, indent=2)
