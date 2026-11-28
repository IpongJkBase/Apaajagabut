import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-rpc.publicnode.com", request_kwargs={'timeout': 30}))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x9fba91d3b8bdc99fa027b3c15706d97077b65bbc03045889154ad88cc1fe7026"
wallet = "0x155CDfBe291c24E7fB7FB3b865a05686DC5F72e0"
module_expected = "0x64EE8159F49fBE9a8Bc11a809286C668466d0296"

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

code = w3.eth.get_code(Web3.to_checksum_address(module_expected))
print("module_code_len:", len(code), "onchain:", len(code) > 2)
bnb_bal = w3.eth.get_balance(wallet)
print("bnb_wei:", bnb_bal)

with open("batch658-step1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "module": module_expected, "moduleCodeLen": len(code), "bnbWei": bnb_bal}, f, indent=2)
