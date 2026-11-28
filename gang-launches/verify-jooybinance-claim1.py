import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed2.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_gang = "0x629fd831721fe217af0b0de77168ab9d1ba99545a6f53ab0da88ebc3288181a2"
tx_wbnb = "0x753bab641e9d0789919510679a707dfbc20a9054a1f99a4bed7b8a136c2bd6bb"

def wait_rcpt(h):
    for _ in range(40):
        try:
            r = w3.eth.get_transaction_receipt(h)
            if r is not None:
                return r
        except Exception:
            pass
        time.sleep(2)
    return None

r1 = wait_rcpt(tx_gang)
r2 = wait_rcpt(tx_wbnb)
print("gang_receipt:", r1 is not None, "status:", r1.status if r1 else None, "block:", r1.blockNumber if r1 else None, "gas:", r1.gasUsed if r1 else None)
print("wbnb_receipt:", r2 is not None, "status:", r2.status if r2 else None, "block:", r2.blockNumber if r2 else None, "gas:", r2.gasUsed if r2 else None)

t1 = w3.eth.get_transaction(tx_gang)
t2 = w3.eth.get_transaction(tx_wbnb)
print("gang_gasPrice_gwei:", t1.gasPrice / 1e9)
print("wbnb_gasPrice_gwei:", t2.gasPrice / 1e9)

erc20_abi = [{"constant":True,"inputs":[{"name":"","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
gang = w3.eth.contract(address=Web3.to_checksum_address("0x0c6302401aa5325C2E36F170f52C00B1d220B405"), abi=erc20_abi)
wbnb = w3.eth.contract(address=Web3.to_checksum_address("0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"), abi=erc20_abi)
me = Web3.to_checksum_address("0x23A3dA24fe3648C7f319b742175E9e321ad8ed5C")
bal_gang = gang.functions.balanceOf(me).call()
bal_wbnb = wbnb.functions.balanceOf(me).call()
print("gang_raw:", bal_gang)
print("gang_eq_scan:", bal_gang == 57513646101420041736)
print("wbnb_raw:", bal_wbnb)
print("wbnb_eq_scan:", bal_wbnb == 9626361645524917)

bal_bnb = w3.eth.get_balance(me)
print("jooybinance_bnb_wei:", bal_bnb)

with open("jooybinance-claim1-verified.json","w") as f:
    json.dump({"txGang": tx_gang, "blockGang": r1.blockNumber, "gasGang": r1.gasUsed, "gasPriceGangWei": t1.gasPrice,
               "txWbnb": tx_wbnb, "blockWbnb": r2.blockNumber, "gasWbnb": r2.gasUsed, "gasPriceWbnbWei": t2.gasPrice,
               "gangRaw": bal_gang, "wbnbRaw": bal_wbnb, "jooybinanceBnbWei": bal_bnb}, f, indent=2)
