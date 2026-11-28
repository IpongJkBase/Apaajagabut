import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xe626f0d38e52a024419ee763c0d2964fd60037ce7c68b5f9cd94ca415963c26a"
module = "0x0Ba016CB6213258d974BC42cC3d37Cf7f98ED73b"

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
bal = w3.eth.get_balance("0xDF96987BbfAF8DD4551dF1CE4C04eAea28bD326C")
print("rahmanhsim_bnb_wei:", bal)
with open("batch641-step1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "module": module, "moduleCodeLen": len(code), "rahmanhsimBnbWei": bal}, f, indent=2)
