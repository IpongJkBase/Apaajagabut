import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-rpc.publicnode.com", request_kwargs={'timeout': 30}))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x7d354cbe3dda2853098aac72ac8496a63f4e050dfd60ca1023dbee62a9ae3516"
wallet = "0x0c10510FA72719d959deBD10e660013914adf0F9"
wbnb = "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"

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

erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
wbnb_c = w3.eth.contract(address=Web3.to_checksum_address(wbnb), abi=erc20_abi)
wbnb_bal = wbnb_c.functions.balanceOf(Web3.to_checksum_address(wallet)).call()
print("wbnb_raw:", wbnb_bal)
print("wbnb_zero:", wbnb_bal == 0)
bnb_bal = w3.eth.get_balance(wallet)
print("bnb_wei:", bnb_bal)
print("bnb:", bnb_bal/1e18)

with open("clawagent-unwrap2-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "wbnbRaw": wbnb_bal, "bnbWei": bnb_bal}, f, indent=2)
