import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xf9e4f899f3cba8533a27600cb8c2539c23fa2cdfedb11b830064b2f712d2a84a"
module = "0xffC6Eff33e027bf53A1E691CD01d23610D35DDa0"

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
bal = w3.eth.get_balance("0x3594B0e5E16727f67eD3d35E337E4784865CB671")
print("new_wallet_bnb_wei:", bal)
with open("batch643-step1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "module": module, "moduleCodeLen": len(code), "newWalletBnbWei": bal}, f, indent=2)
