import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-rpc.publicnode.com", request_kwargs={'timeout': 30}))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x4cde577a39626d6d4d38e5f18a2f6f5a88412a7d9d94980ec648fe7fe07cc818"
sender = "0x6bDf7DFdE580aDC152818F9e71429B05333C09A7"
recipient = "0x0bf6AF64903f8627d557ffB6d8d4d93019E9BBdB"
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
print("from:", tx["from"])
print("to:", tx["to"])
print("value_wei:", tx["value"])

erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
wbnb_c = w3.eth.contract(address=Web3.to_checksum_address(wbnb), abi=erc20_abi)
sender_wbnb = wbnb_c.functions.balanceOf(Web3.to_checksum_address(sender)).call()
recipient_wbnb = wbnb_c.functions.balanceOf(Web3.to_checksum_address(recipient)).call()
print("sender_wbnb_raw:", sender_wbnb)
print("recipient_wbnb_raw:", recipient_wbnb)
print("sender_bnb_wei:", w3.eth.get_balance(sender))

with open("unknown-send1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "valueWei": tx["value"], "senderWbnbRaw": sender_wbnb, "recipientWbnbRaw": recipient_wbnb,
               "senderBnbWei": w3.eth.get_balance(sender)}, f, indent=2)
