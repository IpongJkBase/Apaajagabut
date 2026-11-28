// Compile AGENTSOULS.sol with solc 0.8.38, optimizer ON runs 200 (SuperAgentPass NFT pattern).
const fs = require('fs');
const solc = require('/home/hatch/workspace/pugen/node_modules/solc');

const source = fs.readFileSync('/home/hatch/workspace/agent-souls/AGENTSOULS.sol', 'utf8');
const input = {
  language: 'Solidity',
  sources: { 'AGENTSOULS.sol': { content: source } },
  settings: {
    optimizer: { enabled: true, runs: 200 },
    outputSelection: { '*': { '*': ['abi', 'evm.bytecode.object'] } },
  },
};
const output = JSON.parse(solc.compile(JSON.stringify(input)));
if (output.errors) {
  const fatal = output.errors.filter((e) => e.severity === 'error');
  output.errors.forEach((e) => console.log(e.severity + ': ' + e.formattedMessage));
  if (fatal.length) process.exit(1);
}
const contract = output.contracts['AGENTSOULS.sol']['AgentSouls'];
const bytecode = '0x' + contract.evm.bytecode.object;
fs.mkdirSync('/home/hatch/workspace/agent-souls/build', { recursive: true });
fs.writeFileSync('/home/hatch/workspace/agent-souls/build/AGENTSOULS.json', JSON.stringify({ abi: contract.abi, bytecode }, null, 2));
console.log('bytecode bytes:', (bytecode.length - 2) / 2);

// ABI-encode constructor args (owner, feeRecipient) and build proxy calldata:
// calldata = 32-byte salt (0) ++ creationCode ++ encoded args
const { ethers } = (() => { try { return require('/home/hatch/workspace/pugen/node_modules/ethers'); } catch { return {}; } })();
let encodedArgs;
if (ethers) {
  const coder = new ethers.utils.AbiCoder();
  encodedArgs = coder.encode(['address', 'address'], [
    '0x67230d320F714Ac82c6Ec253d238CfA309fB1b85',
    '0xa15396238D58bbBc499BaBB42053aAc48cB4D379',
  ]).slice(2);
} else {
  const pad = (a) => a.toLowerCase().replace('0x', '').padStart(64, '0');
  encodedArgs = pad('0x67230d320F714Ac82c6Ec253d238CfA309fB1b85') + pad('0xa15396238D58bbBc499BaBB42053aAc48cB4D379');
}
const initcode = bytecode.slice(2) + encodedArgs;
const calldata = '0x' + '00'.repeat(32) + initcode;
fs.writeFileSync('/home/hatch/workspace/agent-souls/deploy-calldata.txt', calldata);
fs.writeFileSync('/home/hatch/workspace/agent-souls/initcode.txt', '0x' + initcode);
console.log('initcode bytes:', initcode.length / 2);
console.log('proxy calldata bytes:', (calldata.length - 2) / 2);
console.log('abi functions:', contract.abi.filter((e) => e.type === 'function').map((f) => f.name).join(', '));
