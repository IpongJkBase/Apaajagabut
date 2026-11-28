import json
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware
w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed3.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
txhash = "0xff16eec55a325ed5e57c97428b55a7629ca178ac37c2888987dbe860bb75bfc5"
receipt = w3.eth.wait_for_transaction_receipt(txhash, timeout=300)
topic0 = "92cbbe3df7bc99e8bc37c3efdb3dc96270157e1b4e9cdda9fb2380a2e215d53d"
token = None
for log in receipt.logs:
    if len(log.topics) > 1 and log.topics[0].hex() == topic0:
        token = "0x" + log.topics[1].hex()[-40:]
        break
erc20_abi = [{"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},{"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"}]
name = symbol = None
if token:
    c = w3.eth.contract(address=Web3.to_checksum_address(token), abi=erc20_abi)
    name = c.functions.name().call()
    symbol = c.functions.symbol().call()
pred = "0xeb34b7610411be1097760c216ff61bbcc81eabcd"
match = (token is not None and token.lower() == pred.lower())
tx = w3.eth.get_transaction(txhash)
gas_cost_wei = receipt.gasUsed * tx.gasPrice
bal_after = w3.eth.get_balance("0x61B86615f0f36cb0158344434B4727f1029A2f9A")
print("status:", receipt.status)
print("block:", receipt.blockNumber)
print("gasUsed:", receipt.gasUsed)
print("gasPrice_gwei:", float(w3.from_wei(tx.gasPrice, "gwei")))
print("gas_cost_bnb:", float(w3.from_wei(gas_cost_wei, "ether")))
print("created_found:", token is not None)
print("name_ok:", name == "No matter how intense the FUD may be")
print("symbol_ok:", symbol == "Gang will remain standing\U0001F481\u200D\u2640\uFE0F")
print("created_eq_prediction:", match)
print("jooz_bnb_after:", float(w3.from_wei(bal_after, "ether")))
json.dump({"token": token, "name": name, "symbol": symbol, "tx": txhash, "block": receipt.blockNumber, "gasUsed": receipt.gasUsed, "gasCostBnb": float(w3.from_wei(gas_cost_wei, "ether")), "status": receipt.status, "match": match, "joozBnbAfter": float(w3.from_wei(bal_after, "ether"))}, open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-561/batch561-verified.json","w"), indent=2)
