import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x57afc8b9dd3f73794b8bac548510a6ac68e903cd735c6033750f9cb76643968b"
module = "0xC5c1bEBa09C5E1A9F7097268aB5d1b0fD4DE5811"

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
print("created_eq_prediction:", created is not None and created.lower() == "0x56e8d74d7ba83ab7e64d308f30c8cf15d3d6abcd")

erc20_abi = [
  {"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},
  {"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},
]
tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20_abi)
print("name:", tok.functions.name().call())
print("symbol:", tok.functions.symbol().call())
print("name_ok:", tok.functions.name().call() == "Aixbt Agent")
print("symbol_ok:", tok.functions.symbol().call() == "AIXBT")

mod_abi = [{"constant":True,"inputs":[],"name":"rewardToken","outputs":[{"name":"","type":"address"}],"type":"function"}]
mod = w3.eth.contract(address=Web3.to_checksum_address(module), abi=mod_abi)
try:
    rt = mod.functions.rewardToken().call()
    print("module_binding_ok:", rt.lower() == created.lower())
except Exception as e:
    print("rewardToken read failed:", e)

bal = w3.eth.get_balance("0x3f07B2471eD7a55Eb67D26b7ed29E62D4Fd65F16")
print("tannn_bnb_wei:", bal)

with open("batch647-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "token": created, "module": module,
               "tannnBnbWei": bal}, f, indent=2)
