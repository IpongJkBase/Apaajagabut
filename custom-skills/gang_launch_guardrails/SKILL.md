# Gang.fun launch guardrails

## Check BNB headroom before a launch batch

- Check the connected wallet BNB balance before you promise a launch or a batch of launches and do not build a preview or execute when the balance is below about 0.0004 BNB.

- Count about 0.0004 BNB of headroom per launch because the service pads its gas estimate above the raw cost and gas price can spike between the check and the execute.

- Top up first when the balance is below about 0.0004 BNB instead of letting the execute fail with 953112 and rebuilding the preview.

- Offer the claim and unwrap refill when the balance is low instead of letting a launch fail for gas.

## Choose the graduation venue before you build the preview

- Ask which venue the user wants before you build a preview because the venue is fixed at create and cannot change later.

- Use PancakeSwap as the default venue and use GangSwap only when the user chooses it.

- Build a GangSwap token with WBNB as the quote only and never add a quote flag with the GangSwap venue because the CLI rejects it with a usage error.

- Never add a buy tax flag with the GangSwap venue because the CLI rejects it with a usage error and a GangSwap token is untaxed.

- Keep the agent window available on GangSwap because a test preview proved GangSwap accepts an agent window.

- Offer only a graduation target of 6, 9, 12 or 15 BNB because the CLI rejects any other target such as 19 BNB.

- Tell the user before confirmation that a GangSwap token trades on GangSwap only after graduation and that DexScreener may not list it.

- Tell the user before confirmation that GangSwap charges a 1 percent pool fee and that buys split 70 percent to the creator and 30 percent to the platform while sells are burned.

- Tell the user before confirmation that graduation triggers a buy back and burn in about 40 steps over about 5 minutes.

## Check the logo size before upload

- Check that a logo file is at most 512 KiB before you upload it because the CLI rejects a larger file.

- Downscale a logo that exceeds the limit to 1024 pixels on its longest side and check its size again before you upload it.

## Verify the token from the Created event

- Treat the preview tokenIfNext address as a guess only and never report it as the launched token.

- Read the token address from the receipt Created event after the launch lands.

- Never report the token address from the gang tx token field alone because that field has returned a wrong address.

- Verify a GangSwap token from the GangSwapCreated event in gang tx output and check that its kind is gangswap before you report the address.

- Rebuild the preview after a top up and reverify the executed token from the Created event because a rebuild can predict a different token address than the first preview.

## Flag a duplicate launch before you execute it

- Compare a new launch spec with the tokens this wallet already launched before you build its preview.

- Flag a re-sent spec as a possible duplicate and list the existing tokens with their full addresses and launch counts.

- Launch a duplicate only after the user explicitly says to launch it again with words such as launch lagi, launch lagi semua, or launch saja.

## Treat an invite link as an invite

- Treat a gang.fun start link with a token query as an invite link for that token and never as a request to launch the token again.

- Treat only a gang.fun token page link as a possible launch again request and still flag it as a possible duplicate before you build a preview.

- Stop before the next step if the user corrects a launch reading to an invite and do not spend gas on a clone for a corrected request.

## Confirm countdown parameters before the first clone

- Confirm every countdown parameter with the user before you build the first preview or clone a countdown module.

- List the name, ticker, quote token, tax, graduation target, minimum buy, dev percentage, and reward settings in one preview and get confirmation on all of them together.

- Validate the dev percentage is between 0 and 50 before you build a logo or a preview because the CLI rejects a dev percentage above 50.

- Treat the countdown module as bound to the wallet that cloned it and never switch wallets after a clone without telling the user a fresh clone and a new token address will follow.

- Use restart only when the user agrees to a new module and a new token address because a plain rerun after an unexecuted preview fails and a restart builds a new module.

- Check the current gang CLI version and the gang-launchpad skill before you declare a countdown or graduation reward option impossible because a newer CLI can add options an older CLI lacked.

## Build countdown step 2 with the plain command and locked values

- Build step 2 with the plain gang create command and no restart flag after the countdown clone has executed.

- Write a separate plain build script for step 2 and never leave a restart flag in a reusable build script.

- Copy the exact step 1 countdown values into the step 2 script and never recompute them from a live pool rate between builds.

- Execute the newest preview first if a plain rerun reports the countdown reward module is not on chain yet, then run the plain command for step 2.

- Compare the step 2 flags with the step 1 flags and correct step 2 to match step 1 exactly if the CLI rejects step 2 because its countdown values differ from the cloned module.

## Confirm the quote token before you state amounts

- Name the quote token in every amount you report for a launch and never state a minimum buy in BNB when the quote is GANG.

- Confirm the quote token with the user before the first preview when the user changes it, because a quote change after a countdown preview needs a restart and a new token address.

## Report only on-chain numbers

- Report raised amounts, progress, and claimable fees only from on-chain reads or from an executed claim total.

- Never report gang.fun site figures as fact when those figures look identical across fresh tokens or stale.

## Available connectors

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

## Alternatives for better results

- Run a single launch first when the balance, the logo, or the spec is uncertain and use its result to decide the rest of the batch.

- Ask the user to re-send a missing logo or to confirm logo reuse by name before a launch that would make the logo permanent.
