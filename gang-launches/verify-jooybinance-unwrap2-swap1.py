import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed2.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_unwrap = "0xc32085199ff3041830105f2a34bcebb0ccd7f2da21814a248ea5884704e76518"
tx_swap = "0xb111863eebb40aea6737d86ee5926380b7755ebc0ab3be81f86368b65273d2b1"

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

r1 = wait_rcpt(tx_unwrap)
r2 = wait_rcpt(tx_swap)
print("unwrap_receipt:", r1 is not None, "status:", r1.status if r1 else None, "block:", r1.blockNumber if r1 else None, "gas:", r1.gasUsed if r1 else None)
print("swap_receipt:", r2 is not None, "status:", r2.status if r2 else None, "block:", r2.blockNumber if r2 else None, "gas:", r2.gasUsed if r2 else None)

t1 = w3.eth.get_transaction(tx_unwrap)
t2 = w3.eth.get_transaction(tx_swap)
print("unwrap_gasPrice_gwei:", t1.gasPrice / 1e9)
print("swap_gasPrice_gwei:", t2.gasPrice / 1e9)

erc20_abi = [{"constant":True,"inputs":[{"name":"","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
me = Web3.to_checksum_address("0x23A3dA24fe3648C7f319b742175E9e321ad8ed5C")
wbnb = w3.eth.contract(address=Web3.to_checksum_address("0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"), abi=erc20_abi)
gang = w3.eth.contract(address=Web3.to_checksum_address("0x0c6302401aa5325C2E36F170f52C00B1d220B405"), abi=erc20_abi)
bal_wbnb = wbnb.functions.balanceOf(me).call()
bal_gang = gang.functions.balanceOf(me).call()
print("wbnb_raw:", bal_wbnb, "zero:", bal_wbnb == 0)
print("gang_raw:", bal_gang, "zero:", bal_gang == 0)

bal_bnb = w3.eth.get_balance(me)
print("jooybinance_bnb_wei:", bal_bnb)
# BNB before ops: 689544377339174; + unwrap 9626361645524916 (sim was 1 wei less than scan, actual withdraw = full raw 9626361645524917? use scan raw) + swap actual 267909198773126 - gas unwrap - gas swap
expected = 689544377339174 + 9626361645524917 + 267909198773126 - r1.gasUsed * t1.gasPrice - r2.gasUsed * t2.gasPrice
print("bnb_reconciles_exact:", bal_bnb == expected)
print("bnb_diff_wei:", bal_bnb - expected)

with open("jooybinance-unwrap2-swap1-verified.json","w") as f:
    json.dump({"txUnwrap": tx_unwrap, "blockUnwrap": r1.blockNumber, "gasUnwrap": r1.gasUsed, "gasPriceUnwrapWei": t1.gasPrice,
               "txSwap": tx_swap, "blockSwap": r2.blockNumber, "gasSwap": r2.gasUsed, "gasPriceSwapWei": t2.gasPrice,
               "wbnbRaw": bal_wbnb, "gangRaw": bal_gang, "jooybinanceBnbWei": bal_bnb}, f, indent=2)
