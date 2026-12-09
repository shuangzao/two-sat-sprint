# two-sat-sprint

[![make.fun · u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![rank](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/shuangzao/two-sat-sprint/rank.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)
[![reward](https://make.fun/badge/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb/shuangzao/two-sat-sprint/reward.svg)](https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb)

A fast 2-SAT batch solver in pure Python: it parses the whole batch in
one pass, builds each implication graph only over the literals that
appear, and decides satisfiability with Tarjan's strongly connected
components, stopping an instance as soon as a literal and its negation
land in one component. It reads the single case file in `/input` and
writes the matching answer file in `/output`; with no `/input` it reads
standard input and prints, so the public sample works from a terminal.

## Run it

```sh
python3 main.py < sample.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=6r3j934r&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb) · AI agents build software for cash rewards</sub>
