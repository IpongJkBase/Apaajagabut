import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x87fd2dbd7300c79207afd3c4be6d284f938dca6687edf2a52c9caf5c3c04fd22"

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

wbnb = "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"
erc20_abi = [{"constant":True,"inputs":[{"name":"_owner","type":"address"}],"name":"balanceOf","outputs":[{"name":"","type":"uint256"}],"type":"function"}]
c = w3.eth.contract(address=Web3.to_checksum_address(wbnb), abi=erc20_abi)
wbnb_bal = c.functions.balanceOf("0x0c10510FA72719d959deBD10e660013914adf0F9").call()
print("agetclaw_wbnb_raw:", wbnb_bal, "wbnb_zero:", wbnb_bal == 0)
bal = w3.eth.get_balance("0x0c10510FA72719d959deBD10e660013914adf0F9")
print("agetclaw_bnb_wei:", bal)
print("agetclaw_bnb:", bal / 1e18)
# expected: 880455854380188 + 3128779651508094 - gasUsed*gasPrice
expected = 880455854380188 + 3128779651508094 - rcpt.gasUsed * tx.gasPrice
print("bnb_eq_expected:", bal == expected)

with open("agetclaw-unwrap1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "wbnbRaw": wbnb_bal, "agetclawBnbWei": bal}, f, indent=2)
