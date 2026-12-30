# Timing challenge · predictions before scoring

FiniteWitness-AI · [Full protocol](Time-protocol.md) · [Input hashes](Time-inputs.csv) · [Archive and spectrum hashes](Time-sealed.csv)

Both solvers have finished on nine intensity files and their controls. The following SHA-256 digests fix the status, predicted labels and delay tables, the scrambled inputs, and the concealed key before running the scoring program. A rejection counts as a rejection even if the labels eventually turn out to be right. The reference labels are public in the original experiment. This is an internal shuffle test and has no independent custodian.

~~~text
44a5efcd45b6c861114158f3a7f34ad121a6f3ea18852e4e5df3cbaa4384999c  Time-sealed.csv
492a5bd29f64fffb33440777625324e1fa0a924311b07c0fc0f8c0706f6f7687  Time-free-cases.csv
07863402adf6ae848d52280f6a6e3755d1a9addfe64658080be619458644958b  Time-free-timing.csv
2a84a8452f581649ff5e33e621ad422c3483b05455e1f3b7c2133edf3df5d5e6  Time-free-guesses.csv
1f385c63d16d60ec3bfc7ca581b80ee6b2adf31963e9b15843c2cb5390403af7  Time-fixed-cases.csv
6077f7e35fb220a03cd75ba2fb79828d6a5049ffbbb016387b3c9788fb2d6da1  Time-fixed-timing.csv
2ffd437db8493719da98fc7533b937bf29be1b98ef6748d24cd5ef1ecb86fb04  Time-fixed-guesses.csv
a2ceec13050cec001c00a9467d3d1a94655875b60c4e9f7780a7c5826a323282  Time-answers.csv
77977e1fd023ff3dc6f8980e16758606da46050d818d4348ad2491b641be0ca6  Time-puzzles.zip
~~~

Use the original bytes with LF endings. The digest of the seven-line manifest, including the final newline, is 4ce36531da1898bba5ece2ded40f1bb3755dc8595392076542bbd54c2191245b. Score using [ma_reveal.py](ma_reveal.py).

## 中文

新九档数据和错配对照的两套预测已经固定。这里先公开预测、拒绝决定、打乱的数据和答案文件的校验值。下一步才对答案。原始数据本来就公开，这只能记录我们自己的检验顺序。
