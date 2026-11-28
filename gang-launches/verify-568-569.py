import json
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware
w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed3.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
topic0 = "92cbbe3df7bc99e8bc37c3efdb3dc96270157e1b4e9cdda9fb2380a2e215d53d"
erc20_abi = [{"constant":True,"inputs":[],"name":"name","outputs":[{"name":"","type":"string"}],"type":"function"},{"constant":True,"inputs":[],"name":"symbol","outputs":[{"name":"","type":"string"}],"type":"function"}]
def verify(label, txhash, exp_name, exp_sym, pred, outfile):
    r = w3.eth.wait_for_transaction_receipt(txhash, timeout=300)
    token = None
    for log in r.logs:
        if len(log.topics) > 1 and log.topics[0].hex() == topic0:
            token = "0x" + log.topics[1].hex()[-40:]
            break
    name = symbol = None
    if token:
        c = w3.eth.contract(address=Web3.to_checksum_address(token), abi=erc20_abi)
        name = c.functions.name().call()
        symbol = c.functions.symbol().call()
    tx = w3.eth.get_transaction(txhash)
    gas_cost = float(w3.from_wei(r.gasUsed * tx.gasPrice, "ether"))
    print(label, "status:", r.status, "block:", r.blockNumber, "gasUsed:", r.gasUsed, "gas_bnb:", gas_cost)
    print(label, "created_found:", token is not None, "name_ok:", name == exp_name, "symbol_ok:", symbol == exp_sym, "created_eq_prediction:", token is not None and token.lower() == pred.lower())
    json.dump({"token": token, "name": name, "symbol": symbol, "tx": txhash, "block": r.blockNumber, "gasUsed": r.gasUsed, "gasCostBnb": gas_cost, "status": r.status, "match": token is not None and token.lower() == pred.lower()}, open(outfile,"w"), indent=2)
    return gas_cost
g568 = verify("568", "0x36da7241fcc15eca62743c8730cc6e68416a7049e26cf2d75dba25c7eccc63b9", "Gang ETH", "GETH", "0x88c23259071e8efb7588422fd672c56a3a85abcd", "/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-568/batch568-verified.json")
g569 = verify("569", "0xd67775a5f272bff722418fab1cd1e862dce9c1d8ecb6c13bdb61a47ac015a53d", "Gang BNB", "GBNB", "0xadab8cccdc8fa2f493a2bb012c23c94067deabcd", "/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-569/batch569-verified.json")
bal = w3.eth.get_balance("0x61B86615f0f36cb0158344434B4727f1029A2f9A")
print("jooz_bnb_after:", float(w3.from_wei(bal, "ether")))
print("expected_bnb:", 0.000958355386050611 - g568 - g569)
