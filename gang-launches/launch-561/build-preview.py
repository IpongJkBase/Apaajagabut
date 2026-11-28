import subprocess, json, sys
args = ["gang", "create",
  "--name", "No matter how intense the FUD may be",
  "--symbol", "Gang will remain standing\U0001F481\u200D\u2640\uFE0F",
  "--buy-tax", "2", "--sell-tax", "2",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreifs5xftv5zbhr2oi7ylgqb5kwm33cf2oadn5iiqk2ire7aiqp7o4u",
  "--twitter", "https://x.com/gangdotfun/status/2122000913204437280?a=4cl6Q45gM6-2heHIKm0&s=19",
  "--description", "No matter how intense the FUD may be, the gang will remain standing. Red arrows rain down, the FUD storm howls — the gang doesn't flinch. 2% tax, 100% gang.",
  "--note", "No matter how intense the FUD may be. The gang will remain standing. Trade it like you mean it.",
]
r = subprocess.run(args, capture_output=True, text=True, timeout=180)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-561/preview-raw.txt","w").write(r.stdout + "\n---STDERR---\n" + r.stderr)
print("returncode:", r.returncode)
print(r.stdout[-3000:])
print("---STDERR tail---")
print(r.stderr[-1000:])
