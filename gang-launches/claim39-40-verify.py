import json
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware
w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed3.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
WBNB = "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"
jooz = "0x61B86615f0f36cb0158344434B4727f1029A2f9A"
erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
c = w3.eth.contract(address=Web3.to_checksum_address(WBNB), abi=erc20_abi)
for label, txhash in [("claim39", "0xc8c1aab941920ccc3f9499ded743e945eefbf35b7853ecc229bf2faef052de4c"),
                      ("claim40", "0x16bb5124159b29f33d55fe4b3fe5c515f42d9ece370782eca43d61cedb7a3dde")]:
    r = w3.eth.wait_for_transaction_receipt(txhash, timeout=300)
    tx = w3.eth.get_transaction(txhash)
    print(label, "status:", r.status, "block:", r.blockNumber, "gasUsed:", r.gasUsed, "gas_bnb:", float(w3.from_wei(r.gasUsed * tx.gasPrice, "ether")))
wbnb_raw = c.functions.balanceOf(Web3.to_checksum_address(jooz)).call()
bnb = w3.eth.get_balance(Web3.to_checksum_address(jooz))
print("wbnb_raw_after:", wbnb_raw)
print("wbnb_expected_raw:", 278599999999999 + 665806328266895)
print("wbnb_match:", wbnb_raw == 278599999999999 + 665806328266895)
print("jooz_bnb_after:", float(w3.from_wei(bnb, "ether")))
json.dump({"wbnbRawAfter": wbnb_raw, "wbnbMatch": wbnb_raw == 944406328266894, "joozBnbAfter": float(w3.from_wei(bnb, "ether"))}, open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/claim39-40-verified.json","w"), indent=2)
