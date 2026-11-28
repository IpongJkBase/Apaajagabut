import subprocess
args = ["gang", "create",
  "--name", "Gang Samurai",
  "--symbol", "Gang Japan",
  "--buy-tax", "2", "--sell-tax", "2",
  "--grad", "15",
  "--quote", "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c",
  "--logo-uri", "ipfs://bafkreiadnag6vypg22wd4mkz7ilw6q777wm4stn2spdxjowndpvificcuq",
  "--twitter", "https://x.com/gangdotfun/status/2122000913204437280?a=4cl6Q45gM6-2heHIKm0&s=19",
  "--description", "Gang Samurai — honor, steel, and the gang. The katana is drawn, the line is held, Japan stands with the gang. 2% tax, 100% gang.",
  "--note", "Gang Samurai. Katana drawn, gang standing. Trade it like you mean it.",
]
r = subprocess.run(args, capture_output=True, text=True, timeout=180)
open("/home/hatch/workspace/gang-fee-claim-20261111-2113-ipongrx/launch-562/preview-raw.txt","w").write(r.stdout + "\n---STDERR---\n" + r.stderr)
print("returncode:", r.returncode)
print(r.stdout[-3000:])
print("---STDERR tail---")
print(r.stderr[-1000:])
