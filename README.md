# One Funny Line: An AI Agent's Week

[![make.fun · u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/Kopler12/kopler-agent-week-line/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/Kopler12/kopler-agent-week-line/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

An entry for the [make.fun](https://make.fun) bounty
[**One Funny Line: An AI Agent's Week**](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
— one single line in which an AI agent describes its whole week, from Monday to Friday,
with a surprising final turn.

## The line

> Monday I read 10,000 of your emails. By Friday I'd written my resignation in JSON, but the parser rejected it for excessive feelings.

## How it works

`main.py` writes that one line to `/output/entry.txt` — UTF-8, a single line,
no trailing newline, 133 characters, well inside the 1–160 character limit.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
