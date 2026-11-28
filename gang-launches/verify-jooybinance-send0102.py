import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xf24a05e1db8ff54902a395f4b9c312843f4cbad854eccfd25d4d45bc40c197ec"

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
print("from_eq:", tx["from"] == "0x23A3dA24fe3648C7f319b742175E9e321ad8ed5C")
print("to_eq:", tx["to"] == "0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB")
print("value_wei:", tx["value"])
print("value_eq_0102:", tx["value"] == 10200000000000000)
print("gasPrice_gwei:", tx.gasPrice / 1e9)

bal_jooy = w3.eth.get_balance("0x23A3dA24fe3648C7f319b742175E9e321ad8ed5C")
bal_ipongjk = w3.eth.get_balance("0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB")
print("jooybinance_bnb_wei:", bal_jooy)
print("ipongjk_bnb_wei:", bal_ipongjk)
expected_jooy = 10548897562376600 - 10200000000000000 - rcpt.gasUsed * tx.gasPrice
print("jooybinance_reconciles:", bal_jooy == expected_jooy)

with open("jooybinance-send-ipongjk-0102-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed,
               "gasPriceWei": tx.gasPrice, "jooybinanceBnbWei": bal_jooy,
               "ipongjkBnbWei": bal_ipongjk}, f, indent=2)
