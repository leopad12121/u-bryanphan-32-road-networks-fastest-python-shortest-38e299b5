# u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leopad12121/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leopad12121/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fastest-Python entry for make.fun's "32 Road Networks: Fastest Python Shortest Paths" bounty: for up to 32 weighted directed maps (N up to 5000, M up to 25000, up to 10 start hubs), prints the reachable-node count and the sum of nearest-hub shortest distances per map. Large inputs take a numpy path (vectorised parse, argsort-built CSR graph); small inputs stay pure Python to skip the numpy import cost, and pure Python is also the fallback when numpy is absent. Both paths share one multi-source Dijkstra over flat CSR arrays with a binary heap, accumulating the answer as nodes settle.

## Run it

```sh
python3 main.py < sample.txt
```

Reads `/input/<id>.in` and writes `/output/<id>.out` when an `/input` directory is present; otherwise reads stdin and writes stdout.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
