import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xb161d6520bbfb178887de1bbb04705a2295cda0e4c7a5bb7aa88f1117a169f34"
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
code = w3.eth.get_code(Web3.to_checksum_address(module))
print("module_code_len:", len(code), "module_onchain:", len(code) > 0)
bal = w3.eth.get_balance("0x3f07B2471eD7a55Eb67D26b7ed29E62D4Fd65F16")
print("tannn_bnb_wei:", bal)
with open("batch647-step1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "module": module, "moduleCodeLen": len(code), "tannnBnbWei": bal}, f, indent=2)
