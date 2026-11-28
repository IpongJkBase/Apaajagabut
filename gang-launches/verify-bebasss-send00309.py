import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed2.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x759cb57625a7b3c90ee3c666daf1f52bd52382dea0d8c62ea6790bad3848473d"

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
print("from_eq:", tx["from"] == "0x393aB096F2Ccc6A034ea5abd20d5A01Bdd12Fc06")
print("to_eq:", tx["to"] == "0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB")
print("value_wei:", tx["value"])
print("value_eq_00309:", tx["value"] == 3090000000000000)
print("gasPrice_gwei:", tx.gasPrice / 1e9)

bal_bebasss = w3.eth.get_balance("0x393aB096F2Ccc6A034ea5abd20d5A01Bdd12Fc06")
bal_ipongjk = w3.eth.get_balance("0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB")
print("bebasss_bnb_wei:", bal_bebasss)
print("ipongjk_bnb_wei:", bal_ipongjk)
expected_bebasss = 3143567108448179 - 3090000000000000 - rcpt.gasUsed * tx.gasPrice
print("bebasss_reconciles:", bal_bebasss == expected_bebasss)

with open("bebasss-send-ipongjk-00309-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed,
               "gasPriceWei": tx.gasPrice, "bebasssBnbWei": bal_bebasss,
               "ipongjkBnbWei": bal_ipongjk}, f, indent=2)
