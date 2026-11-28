import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xf5533fa28140b91a1227f0398669e2ce487e6fa23cf80bc5e368be71137ddb64"
module = "0x55A48c87A65AC316620a71647246D50f09beA7fa"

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
print("created_eq_prediction:", created is not None and created.lower() == "0xa3ad99ba27b44b72e11eeb43dd19c5cfa841abcd")

erc20_abi = [
  {"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},
  {"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},
]
tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20_abi)
print("name:", tok.functions.name().call())
print("symbol:", tok.functions.symbol().call())
print("name_ok:", tok.functions.name().call() == "CLAW AGENTIC")
print("symbol_ok:", tok.functions.symbol().call() == "CLAW")

mod_abi = [{"constant":True,"inputs":[],"name":"rewardToken","outputs":[{"name":"","type":"address"}],"type":"function"}]
mod = w3.eth.contract(address=Web3.to_checksum_address(module), abi=mod_abi)
try:
    rt = mod.functions.rewardToken().call()
    print("module_rewardToken:", rt)
    print("module_binding_ok:", rt.lower() == created.lower())
except Exception as e:
    print("rewardToken read failed:", e)

bal = w3.eth.get_balance("0x47B4C2a813bFAAfC2166ac8af48E677B4D0B3261")
print("farhan_bnb_wei:", bal)

with open("batch645-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "token": created, "module": module,
               "farhanBnbWei": bal}, f, indent=2)
