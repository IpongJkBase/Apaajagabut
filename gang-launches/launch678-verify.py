from web3 import Web3
import time, json
w3 = Web3(Web3.HTTPProvider('https://bsc-rpc.publicnode.com', request_kwargs={'timeout': 20}))
tx_hash = '0x501eb70bf99aa9cefedcb9b64792b18c033d06b3e21a5b6bf0498c3d7b76d251'
prediction = '0x61d79f5beabaefb8050c8982c5b4395692f4abcd'
rcpt = None
for _ in range(30):
    try:
        rcpt = w3.eth.get_transaction_receipt(tx_hash)
        if rcpt is not None:
            break
    except Exception:
        pass
    time.sleep(2)
print('receipt:', rcpt is not None)
print('status:', rcpt.status if rcpt else None)
print('block:', rcpt.blockNumber if rcpt else None)
print('gasUsed:', rcpt.gasUsed if rcpt else None)
topic0 = '92cbbe3df7bc99e8bc37c3efdb3dc96270157e1b4e9cdda9fb2380a2e215d53d'
created = None
for log in rcpt.logs:
    if log.topics and log.topics[0].hex() == topic0:
        created = '0x' + log.topics[1].hex()[-40:]
        break
print('created_found:', created is not None)
print('created==prediction:', created.lower() == prediction.lower() if created else False)
tx = w3.eth.get_transaction(tx_hash)
print('gasPrice_gwei:', tx.gasPrice / 1e9)
wallet = '0x02dC56d0c26F4cF5802429Ab9eC09e311e224BDe'
print('bnb_after_wei:', w3.eth.get_balance(wallet))
erc20 = [{'constant':True,'inputs':[],'name':'name','outputs':[{'name':'','type':'string'}],'type':'function'},
         {'constant':True,'inputs':[],'name':'symbol','outputs':[{'name':'','type':'string'}],'type':'function'}]
if created:
    tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20)
    name = tok.functions.name().call()
    sym = tok.functions.symbol().call()
    print('name:', name, '| name_ok:', name == 'Pepe The Frogs')
    print('symbol:', sym, '| symbol_ok:', sym == 'LAMBO')
    with open('batch678-verified.json','w') as f:
        json.dump({'token': created, 'txHash': tx_hash, 'block': rcpt.blockNumber,
                   'gasUsed': rcpt.gasUsed, 'gasPrice_gwei': tx.gasPrice/1e9,
                   'name': name, 'symbol': sym,
                   'created_eq_prediction': created.lower()==prediction.lower(),
                   'bnb_after_wei': w3.eth.get_balance(wallet)}, f, indent=2)
