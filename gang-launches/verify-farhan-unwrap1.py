import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x79ad34f129066572b77212a48e7059d060a300633face46f4372ced7bf9769e5"
wallet = "0x47B4C2a813bFAAfC2166ac8af48E677B4D0B3261"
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
print("wbnb_raw:", wbnb_bal, "wbnb_zero:", wbnb_bal == 0)
bnb_bal = w3.eth.get_balance(wallet)
print("bnb_wei:", bnb_bal)
# expected: 543422821399056 + 5557877543755914 - gasUsed*gasPrice
expected = 543422821399056 + 5557877543755914 - rcpt.gasUsed * tx.gasPrice
print("expected_bnb_wei:", expected)
print("bnb_exact:", bnb_bal == expected)

with open("78farhan-unwrap1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "wbnbRaw": wbnb_bal, "bnbWei": bnb_bal}, f, indent=2)
