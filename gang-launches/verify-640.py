import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xfb01ef1daa8c2fa00af06df5247be43c7427001d8bca8b287afb1888a1b9170f"
module = "0x15BA6d521cb2f0Da9ca5A7E666CD28D66089B34C"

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
print("created_eq_prediction:", created is not None and created.lower() == "0xc97f8f10e883816fa379a4fa467dd77985fcabcd")

erc20_abi = [
  {"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},
  {"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},
]
tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20_abi)
print("name:", tok.functions.name().call())
print("symbol:", tok.functions.symbol().call())
print("name_ok:", tok.functions.name().call() == "agentsarcade")
print("symbol_ok:", tok.functions.symbol().call() == "AGENTARCADE")

mod_abi = [{"constant":True,"inputs":[],"name":"rewardToken","outputs":[{"name":"","type":"address"}],"type":"function"}]
mod = w3.eth.contract(address=Web3.to_checksum_address(module), abi=mod_abi)
try:
    rt = mod.functions.rewardToken().call()
    print("module_rewardToken:", rt)
    print("module_binding_ok:", rt.lower() == created.lower())
except Exception as e:
    print("rewardToken read failed:", e)

bal = w3.eth.get_balance("0xDF96987BbfAF8DD4551dF1CE4C04eAea28bD326C")
print("rahmanhsim_bnb_wei:", bal)

with open("batch640-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "token": created, "module": module,
               "rahmanhsimBnbWei": bal}, f, indent=2)
