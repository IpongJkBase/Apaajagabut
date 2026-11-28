import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed2.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x0ca26d8a1395236d004ccf5f7593ed13f51da5e4899f26fa8494780e1ce9162c"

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

topic0 = "92cbbe3df7bc99e8bc37c3efdb3dc96270157e1b4e9cdda9fb2380a2e215d53d"
created = None
for log in rcpt.logs:
    if len(log.topics) > 1 and log.topics[0].hex() == topic0:
        created = "0x" + log.topics[1].hex()[-40:]
print("created_found:", created is not None)

preview = json.load(open("launch615-preview.json"))
preview = preview.get("data", preview)
pred = preview.get("tokenIfNext")
print("created_eq_prediction:", created == pred)

erc20_abi = [
    {"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},
    {"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},
]
tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20_abi)
print("name_eq:", tok.functions.name().call() == "Captain Pepe")
print("symbol_eq:", tok.functions.symbol().call() == "CAPEPE")

tx = w3.eth.get_transaction(tx_hash)
print("gasPrice_gwei:", tx.gasPrice / 1e9)

bal = w3.eth.get_balance("0x393aB096F2Ccc6A034ea5abd20d5A01Bdd12Fc06")
print("bebasss_bnb_wei:", bal)

with open("batch615-verified.json","w") as f:
    json.dump({"token": created, "tx": tx_hash, "block": rcpt.blockNumber,
               "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "bebasssBnbWei": bal}, f, indent=2)
