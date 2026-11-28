import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x80daeb752c946910800afd9d397a3879b7ed5a035a630ec4b22bc91301b4f9e8"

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

erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"balance","type":"uint256"}],"type":"function"}]
gang = w3.eth.contract(address=Web3.to_checksum_address("0x0c6302401aa5325C2E36F170f52C00B1d220B405"), abi=erc20_abi)
bal_gang = gang.functions.balanceOf(Web3.to_checksum_address("0xDF96987BbfAF8DD4551dF1CE4C04eAea28bD326C")).call()
print("gang_balance_raw:", bal_gang)
bal_bnb = w3.eth.get_balance("0xDF96987BbfAF8DD4551dF1CE4C04eAea28bD326C")
print("rahmanhsim_bnb_wei:", bal_bnb)

with open("rahmanhsim-swap1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "gangBalanceRaw": bal_gang, "rahmanhsimBnbWei": bal_bnb}, f, indent=2)
