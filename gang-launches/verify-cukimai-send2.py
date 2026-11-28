import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-rpc.publicnode.com", request_kwargs={'timeout': 30}))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x43a08f65190af27f81b6b8e37e86066a5690e9ba9168cd0bb4cfd2862d423eb4"
sender = "0x36ED873E9829bE142a2e752b9D6B61Dcf67c6bc5"
recipient = "0x0c10510FA72719d959deBD10e660013914adf0F9"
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
print("from:", tx["from"])
print("to:", tx["to"])
print("value_wei:", tx["value"])

erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
gang_c = w3.eth.contract(address=Web3.to_checksum_address(gang), abi=erc20_abi)
sender_gang = gang_c.functions.balanceOf(Web3.to_checksum_address(sender)).call()
recipient_gang = gang_c.functions.balanceOf(Web3.to_checksum_address(recipient)).call()
print("sender_gang_raw:", sender_gang)
print("recipient_gang_raw:", recipient_gang)
print("sender_bnb_wei:", w3.eth.get_balance(sender))

with open("cukimai-send2-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "valueWei": tx["value"], "senderGangRaw": sender_gang, "recipientGangRaw": recipient_gang,
               "senderBnbWei": w3.eth.get_balance(sender)}, f, indent=2)
