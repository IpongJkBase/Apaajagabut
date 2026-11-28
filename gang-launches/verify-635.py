import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xee6b77a8f4be196da58f8c588fa7611cb704896886f355fe410033a46341c2a9"
module = "0xE896f2FDE2Fa69490cD684dB49458786A955c97A"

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
print("created_eq_prediction:", created is not None and created.lower() == "0x226254d0963686a590d375e1a57ed707c1b3abcd")

erc20_abi = [
  {"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},
  {"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"},
]
tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20_abi)
print("name:", tok.functions.name().call())
print("symbol:", tok.functions.symbol().call())
print("name_ok:", tok.functions.name().call() == "Agentclaw")
print("symbol_ok:", tok.functions.symbol().call() == "AGENTCLAW")

# module binding: rewardToken() should equal the token
mod_abi = [{"constant":True,"inputs":[],"name":"rewardToken","outputs":[{"name":"","type":"address"}],"type":"function"}]
mod = w3.eth.contract(address=Web3.to_checksum_address(module), abi=mod_abi)
try:
    rt = mod.functions.rewardToken().call()
    print("module_rewardToken:", rt)
    print("module_binding_ok:", rt.lower() == created.lower())
except Exception as e:
    print("rewardToken read failed:", e)

bal = w3.eth.get_balance("0x0c10510FA72719d959deBD10e660013914adf0F9")
print("agetclaw_bnb_wei:", bal)

with open("batch635-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "token": created, "module": module,
               "agetclawBnbWei": bal}, f, indent=2)
