import json
from web3 import Web3
w3 = Web3(Web3.HTTPProvider('https://bsc-dataseed.binance.org/'))
txh = '0x07ce16c3affbad9b04127b91b37a96ad177116386a9c8c04ba7520ba38b486ad'
rcpt = w3.eth.get_transaction_receipt(txh)
gas_used = rcpt['gasUsed']
eff = rcpt['effectiveGasPrice']
gas_bnb = w3.from_wei(gas_used * eff, 'ether')
gas_gwei = w3.from_wei(eff, 'gwei')
token = '0x6caA5330C95b41B6C5709Db79F8D44853d0DabCd'
abi = [{'constant':True,'inputs':[],'name':'name','outputs':[{'name':'','type':'string'}],'type':'function'},{'constant':True,'inputs':[],'name':'symbol','outputs':[{'name':'','type':'string'}],'type':'function'}]
c = w3.eth.contract(address=w3.to_checksum_address(token), abi=abi)
name = c.functions.name().call()
sym = c.functions.symbol().call()
preview = json.load(open('/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/preview772.json'))
created = '0x6caA5330C95b41B6C5709Db79F8D44853d0DabCd'
print('block:', rcpt['blockNumber'])
print('gasUsed:', gas_used, 'gasPrice gwei:', gas_gwei, 'gas BNB:', gas_bnb)
print('name read:', name)
print('symbol read:', sym)
print('Created==tokenIfNext:', created.lower() == preview['tokenIfNext'].lower())
print('name==preview:', name == preview['name'])
print('symbol==preview:', sym == preview['symbol'])
wallet = '0x063a7A61C37363Af0de9565074Cd81744E9c41b0'
print('wallet BNB after:', w3.from_wei(w3.eth.get_balance(wallet), 'ether'))
rec = {
  'launch': 772, 'name': name, 'symbol': sym, 'token': token,
  'tx': txh, 'block': rcpt['blockNumber'], 'gasUsed': gas_used,
  'gasPriceGwei': str(gas_gwei), 'gasBnb': str(gas_bnb),
  'createdEqTokenIfNext': created.lower() == preview['tokenIfNext'].lower(),
  'nameEqPreview': name == preview['name'], 'symbolEqPreview': sym == preview['symbol'],
  'requestId': preview['requestId'], 'walletBnbAfter': str(w3.from_wei(w3.eth.get_balance(wallet), 'ether'))
}
json.dump(rec, open('/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/batch772-verified.json','w'), indent=2)
print('wrote batch772-verified.json')
