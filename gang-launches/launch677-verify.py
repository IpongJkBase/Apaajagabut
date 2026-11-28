from web3 import Web3
import time, json
w3 = Web3(Web3.HTTPProvider('https://bsc-rpc.publicnode.com', request_kwargs={'timeout': 20}))
tx_hash = '0x4431cc4a2b4058e743be87c671d64670e656fe974fa50b21ad0120cbc3fa863f'
prediction = '0x8babe1443ad4a30c2c29a2c3f800df67e49dabcd'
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
wallet = '0x9aC82C86f96207B9C38e4d8Bca19B3212c360B39'
print('bnb_after_wei:', w3.eth.get_balance(wallet))
erc20 = [{'constant':True,'inputs':[],'name':'name','outputs':[{'name':'','type':'string'}],'type':'function'},
         {'constant':True,'inputs':[],'name':'symbol','outputs':[{'name':'','type':'string'}],'type':'function'}]
if created:
    tok = w3.eth.contract(address=Web3.to_checksum_address(created), abi=erc20)
    name = tok.functions.name().call()
    sym = tok.functions.symbol().call()
    print('name:', name, '| name_ok:', name == 'Pepe The Frog')
    print('symbol:', sym, '| symbol_ok:', sym == 'SAMURAI')
    with open('batch677-verified.json','w') as f:
        json.dump({'token': created, 'txHash': tx_hash, 'block': rcpt.blockNumber,
                   'gasUsed': rcpt.gasUsed, 'gasPrice_gwei': tx.gasPrice/1e9,
                   'name': name, 'symbol': sym,
                   'created_eq_prediction': created.lower()==prediction.lower(),
                   'bnb_after_wei': w3.eth.get_balance(wallet)}, f, indent=2)
