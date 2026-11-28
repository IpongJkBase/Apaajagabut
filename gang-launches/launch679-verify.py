from web3 import Web3
import time, json
w3 = Web3(Web3.HTTPProvider('https://bsc-rpc.publicnode.com', request_kwargs={'timeout': 20}))
tx_hash = '0xd9504ba65078e32c1f948e18520befe54b183f1e88c02e4144998e6560155fa7'
prediction = '0x7389c0a19c2145437d780414d1f557c475adabcd'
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
wallet = '0xd8A0D2a454ab645Eb83D46089c223855Aa6E0794'
print('bnb_after_wei:', w3.eth.get_balance(wallet))
erc20 = [{'constant':True,'inputs':[],'name':'name','outputs':[{'name':'','type':'string'}],'type':'function'},
         {'constant':True,'inputs':[],'name':'symbol','outputs':[{'name':'','type':'string'}],'type':'function'}]
if created:
    tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20)
    name = tok.functions.name().call()
    sym = tok.functions.symbol().call()
    print('name:', name, '| name_ok:', name == 'Rare Pepe')
    print('symbol:', sym, '| symbol_ok:', sym == 'PEPE420')
    with open('batch679-verified.json','w') as f:
        json.dump({'token': created, 'txHash': tx_hash, 'block': rcpt.blockNumber,
                   'gasUsed': rcpt.gasUsed, 'gasPrice_gwei': tx.gasPrice/1e9,
                   'name': name, 'symbol': sym,
                   'created_eq_prediction': created.lower()==prediction.lower(),
                   'bnb_after_wei': w3.eth.get_balance(wallet),
                   'module': '0x8a2430640A1f70666DB2768e4e253689dC1e26aE',
                   'clone_tx': '0xbec94335682cf540bb2d97db0ba8b95a5717cafd2c7ac760fd32568402a36e3c'}, f, indent=2)
