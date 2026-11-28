import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xcefbb00e23ca361bb241db341c2208cdad73231212e3448a518b7e98c918a6f3"
sender = "0x47B4C2a813bFAAfC2166ac8af48E677B4D0B3261"
recipient = "0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB"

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
print("from:", tx["from"], "to:", tx["to"], "value_wei:", tx["value"])
print("value_bnb:", tx["value"] / 1e18, "value_exact:", tx["value"] == 5600000000000000)
bal_sender = w3.eth.get_balance(sender)
print("sender_bnb_wei:", bal_sender)
expected = 6098801286222170 - 5600000000000000 - rcpt.gasUsed * tx.gasPrice
print("expected_sender_wei:", expected)
print("sender_exact:", bal_sender == expected)
bal_recip = w3.eth.get_balance(recipient)
print("recipient_bnb_wei:", bal_recip)

with open("78farhan-send1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "valueWei": tx["value"], "senderBnbWei": bal_sender, "recipientBnbWei": bal_recip}, f, indent=2)
