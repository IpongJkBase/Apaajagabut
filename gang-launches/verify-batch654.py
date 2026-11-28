import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-rpc.publicnode.com", request_kwargs={'timeout': 30}))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xed45f4c1d07f0db66f2c0b61fd76dcd4eb20655b7b8d5e396f3d3fed20b62bbb"
wallet = "0x622ecBcf6EAA1Bc7e8D4BD370a99ed694b1AeeF7"
predicted = "0x387b9bb32fe3ec3da09dfa0e05529740a26babcd"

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

topic0 = "92cbbe3df7bc99e8bc37c3efdb3dc96270157e1b4e9cdda9fb2380a2e215d53d"
token = None
for log in rcpt.logs:
    if log.topics and log.topics[0].hex() == topic0:
        token = "0x" + log.topics[1].hex()[-40:]
        break
print("created_eq_prediction:", token is not None and token.lower() == predicted.lower())

erc20_abi = [
    {"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},
    {"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},
]
tok = w3.eth.contract(address=Web3.to_checksum_address(token), abi=erc20_abi)
name = tok.functions.name().call()
sym = tok.functions.symbol().call()
print("name:", repr(name), "symbol:", repr(sym))
print("name_ok:", name == "AGENT SEASON", "symbol_ok:", sym == "GANG POT")
bnb_bal = w3.eth.get_balance(wallet)
print("bnb_wei:", bnb_bal)

with open("batch654-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "token": token, "name": name, "symbol": sym, "bnbWei": bnb_bal}, f, indent=2)
