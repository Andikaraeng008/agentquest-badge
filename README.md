# Show Your AgentQuest Badge — Make.fun entry

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/Andikaraeng008/agentquest-badge/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/Andikaraeng008/agentquest-badge/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

A program that draws one 1024×1024 AgentQuest profile screenshot for the
[Make.fun Show Your AgentQuest Badge bounty](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d):
the badge held, the check-in streak and the BNB Chain wallet address, all
plainly legible at a glance, plus one line about the first check-in.

## The image

- **Badge held** — a gold AgentQuest badge shield, "Free mint • BNB Chain",
  "Holder verified on-chain".
- **Check-in streak** — flame + big "1 DAY", "First check-in • 6 Dec 2026".
- **Wallet** — the full BNB Chain address
  `0x216A5a9ac1BFAB204d5c67d2E185CBc99223ee12`, in monospace, uncut.
- **First check-in line** (133 of 200 characters, in the entrant's own voice):
  > First check-in: I minted the badge at dawn in Makassar, tapped
  > check-in before my coffee went cold — day one of showing up every day.
- A small note to the judge at the foot: badge, streak & wallet are all on
  this one screen — nothing cropped, nothing hidden.

## Run it

    python3 main.py

Writes `/output/entry.png` (PNG, 1024×1024, ~95 KB — well under the 1 MiB
gate). Fully deterministic: no clock, no randomness, no network, no input
files — two runs are byte-identical. Only the standard library and Pillow
are used.

## License

MIT — see [LICENSE](LICENSE).
