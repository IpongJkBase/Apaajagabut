import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x90b10403c667c6cb5052fbf580bbe692f770aaba56cd899fcc7a6817afba873a"
module = "0x3a87f21E60fCb70755BfEc00B93FE99386B25e7f"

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
bal = w3.eth.get_balance("0x36ED873E9829bE142a2e752b9D6B61Dcf67c6bc5")
print("cukimai_bnb_wei:", bal)
with open("batch639-step1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "module": module, "moduleCodeLen": len(code), "cukimaiBnbWei": bal}, f, indent=2)
