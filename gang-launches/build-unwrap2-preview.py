import json, subprocess

raw = 331230283911671
input_data = '0x2e1a7d4d' + format(raw, '064x')
assert int(input_data[10:], 16) == raw, "hex mismatch"
print('inputData:', input_data)

cmd = ['baw', 'contract-call', 'preview',
       '--binanceChainId', '56',
       '--from', '0x0c10510FA72719d959deBD10e660013914adf0F9',
       '--to', '0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c',
       '--value', '0',
       '--inputData', input_data,
       '--json']
out = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
print('rc:', out.returncode)
d = json.loads(out.stdout)
dd = d.get('data', d)
print('success:', d.get('success'))
print('requestId:', dd.get('requestId'))
print('expiresAt:', dd.get('expiresAt'))
sim = dd.get('simulationResult', {})
changes = sim.get('balanceChanges', [])
print('sim_changes:', [(c.get('tokenType'), c.get('change')) for c in changes])
wbnb_ch = [c['change'] for c in changes if c.get('tokenType') == 'Erc20']
native_ch = [c['change'] for c in changes if c.get('tokenType') == 'Native']
print('sim_exact:', wbnb_ch == [-raw] and native_ch == [raw])
with open('clawagent-unwrap2-preview.json', 'w') as f:
    json.dump(d, f, indent=2)
