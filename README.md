# Moralume Sniper (GIWA Sepolia testnet)

Sniper token baru di launchpad **moralume.fun** — pola yang sama dengan
`bot-lite.py` Gama (stdlib + `ecdsa` saja, jalan di HP via Termux).

## Aturan (perintah user 30 Nov 2026)

- **HANYA launch PERTAMA** yang lolos filter, **0.005 ETH**, lalu BERHENTI.
- Skip token buatan wallet sendiri (personal `0x0bf6...` + dev/sniper `0xB4F8...`).
- Skip curve yang status-nya bukan 1 (aktif) atau quote gagal/nol.

## Mekanik (terverifikasi on-chain 30 Nov 2026)

- Factory moralume: `0x35353a2Dab7426EcCAe6f5FB267702a542ab68fA`
  (ALCSegmentedFactoryV4, deployment sendiri — BUKAN factory shared
  `0x1a305071...`). Event `LaunchCreated(token, curve, creator, configId)`.
- Launch ~33/jam, sangat aktif. configId 114 paling umum (DUCK juga 114).
- Beli **LANGSUNG ke curve** (ALCSegmentedPoolV4), TANPA router:
  router shared (`0xB1914b...`) menolak curve moralume (`InvalidTarget`),
  router moralume (`0x176d8c...`) tidak pernah dipakai siapa pun (0 tx).
  Jalur benar: approve WETH -> curve, lalu
  `swapExactInput(amountIn, minOut, baseForQuote=false, allowPartialFill=true,
  recipient, deadline)`. Terverifikasi via simulasi `eth_call`: tanpa
  approve -> revert `TokenTransferCallFailed` (encoding benar, tinggal
  approve yang kurang).
- Quote: `quoteExactInput(0.005 ETH, false)` -> ~233 jt token (6 desimal)
  pada token fresh. Fee curve 1% (100 bps). Status curve: 1 = aktif,
  3 = sudah migrasi/graduated (quote revert, jangan beli).
- Quote token = WETH `0x4200000000000000000000000000000000000006`.
  Wallet sniper sudah pegang 18,5 WETH — tidak perlu wrap (wrap otomatis
  kalau WETH < 0.005).
- RPC GIWA sering putus koneksi (`Remote end closed connection`) — bot
  retry 3x dan TIDAK memajukan blok pantau kalau `getLogs` gagal, supaya
  launch tidak kelewat.

## Jalankan di Termux (HP)

```sh
cd ~/Apaajagabut
git pull
export GAMA_SNIPER_KEY='0x...'   # key wallet bot yang sama (JANGAN di-chat)
python3 moralume-lite.py          # dry-run default ON (tidak ada tx)
DRY_RUN=0 python3 moralume-lite.py  # LIVE — beli 0.005 ETH di launch pertama
```

Supaya bot tidak mati saat HP tidur: `termux-wake-lock` (dan matikan
optimasi baterai untuk Termux di Pengaturan Android).

## Test yang sudah lulus (30 Nov 2026)

- Helper kripto: keccak('') + address privkey 1 + signed dummy tx
  byte-identik dengan web3.
- Dry run live 03:23–03:25 WIB: tangkap launch #1
  `0x4add401e97381ec5ef7978a103a168b07185bdef` (configId 114, blok 42638836),
  quote 0.005 ETH -> 232.726.600 token, simulasi approve+swap, berhenti.
  (1x RPC drop selama jalan, teratasi retry.)
