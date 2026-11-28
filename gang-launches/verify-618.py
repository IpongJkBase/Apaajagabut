import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x6430ef5ea43f38522b937adb68abf1837badf59965f1d775e295f02c0756b337"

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
created = None
for log in rcpt.logs:
    if log.topics and log.topics[0].hex() == topic0:
        created = "0x" + log.topics[1].hex()[-40:]
        break
print("created_token:", created)
print("created_eq_prediction:", created is not None and created.lower() == "0x9810a2c4e5cc90bd75a61effd6f37edcef12abcd")

erc20_abi = [
  {"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},
  {"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},
]
tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20_abi)
print("name:", tok.functions.name().call())
print("symbol:", tok.functions.symbol().call())
print("name_ok:", tok.functions.name().call() == "Agentic Binance")
print("symbol_ok:", tok.functions.symbol().call() == "AGENTICBNB")

mod_abi = [{"constant":True,"inputs":[],"name":"rewardToken","outputs":[{"name":"","type":"address"}],"type":"function"}]
mod = w3.eth.contract(address=Web3.to_checksum_address("0xE9aE5a7FCfad38Df49d12728ec8Bf31ef78BB066"), abi=mod_abi)
rt = mod.functions.rewardToken().call()
print("module_rewardToken:", rt)
print("module_rewardToken_eq_token:", rt.lower() == created.lower())

bal = w3.eth.get_balance("0xA53a70740dBB6E7E985B0cDBe4FFB02128867585")
print("agenticbinance_bnb_wei:", bal)

with open("batch618-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "token": created, "module": "0xE9aE5a7FCfad38Df49d12728ec8Bf31ef78BB066",
               "agenticbinanceBnbWei": bal}, f, indent=2)
