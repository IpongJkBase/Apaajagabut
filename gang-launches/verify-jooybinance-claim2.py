import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0xb3d19f1be8f24103ff72661c761428533355faa7f508e23e2ace751013f3935a"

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

erc20_abi = [{"constant":True,"inputs":[{"name":"","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
me = Web3.to_checksum_address("0x23A3dA24fe3648C7f319b742175E9e321ad8ed5C")
wbnb = w3.eth.contract(address=Web3.to_checksum_address("0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"), abi=erc20_abi)
bal_wbnb = wbnb.functions.balanceOf(me).call()
print("wbnb_raw:", bal_wbnb)
print("wbnb_eq_scan:", bal_wbnb == 1157501199575270)

bal_bnb = w3.eth.get_balance(me)
print("jooybinance_bnb_wei:", bal_bnb)
expected = 77218316406011 - rcpt.gasUsed * tx.gasPrice
print("bnb_reconciles:", bal_bnb == expected)

with open("jooybinance-claim2-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "wbnbRaw": bal_wbnb, "jooybinanceBnbWei": bal_bnb}, f, indent=2)
