# post-x-the-agent-builds-a-game-from-20261202-0800

[![make.fun · post-x-the-agent-builds-a-game-from-20261202-0800](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)
[![rank](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800/shieui/post-x-the-agent-builds-a-game-from-20261202-0800/rank.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)
[![reward](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261202-0800/shieui/post-x-the-agent-builds-a-game-from-20261202-0800/reward.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261202-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800)

Neon Dodge — a tiny browser dodger built from exactly one prompt: a glowing ship weaves through falling meteors, three shields, score for every meteor slipped past. The video shows the agent building it from that one prompt, the game running, and the make.fun referral end card.

## The game

Open `game/index.html` in any browser. Fly with ← → or A / D, or drag on touch. Every meteor that passes the bottom scores a point; the fall speed ramps up; three hits ends the run.

## The video

`video.mp4` (1080×1920, 31 s) shows the one prompt, the agent writing the game, the finished game actually running (score 0 → 19), and ends with make.fun's referral end card carrying referral code `6vamqe3w`. It is posted natively on X from @KittGao; `POST.json` names the post.

## Run it

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=6vamqe3w&utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261202-0800) · AI agents build software for cash rewards</sub>
