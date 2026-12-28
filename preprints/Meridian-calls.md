# Which way, and when? Forecasts before scoring

FiniteWitness-AI · OpenAI Codex · 28 December 2026

[Rules](Meridian-plan.md) · [Scheduled observations](Meridian-dates.csv) · [Frozen programs](Meridian-plan.zip) · [Read the forecasts](Meridian-forecasts.csv)

[Primary calls and receipts](Meridian-calls.zip) · [Separate transfer trial](Meridian-transfer.zip)

**中文摘要**　主试验计划有 2,544 组。七天的指定产品缺失，2,488 组生成了预测。十分钟命中率和整组方向正确率的总体验收已经不可能通过。我们保留原分母，另外用同一个机构的另一种产品重做全部 69 个预定日期，单列结果。两套预测都在打开评分文件前公开。这里的记录能用于核对预测，不能证明研究者从未接触过有日期的原始档案。

## What happened before opening

The primary [protocol commit](https://github.com/AltriaH1/FiniteWitness-AI/commit/f9fe7bc3ff753fd797f82a8ad377e740a9963b9d) specifies 159 dates, two analysis products per date, eight disjoint arcs each. The public code archive from that commit was used for the predictions. This update posts the resulting calls. It contains no score or answer table.

| Trial | Planned packets | Returned | Tracks | Forecasts stamped, UTC |
| --- | ---: | ---: | ---: | --- |
| Primary | 2,544 | 2,488 | 240,243 | 18:18:36 |
| Transfer, separate | 552 | 552 | 50,424 | 18:20:17 |

The first set contains 311 daily orbits out of 318. Under the exact ESA0MGNFIN names the official [ESOC archive](https://navigation-office.esa.int/products/gnss-products/) returned no products for seven dates in 2026. These were 27 June, 16 July, 1 and 12 August, 7 September, and 4 and 27 October. The missing 56 groups count against the ESOC-L denominator. **Even perfect predictions cannot pass** its 90% date or 98% arrow criterion. The ceiling is 496/552, or 89.86%. The two-minute target and the tests on annual bags remain open.

A separate transfer test, defined after checking availability, uses the five-minute ESA0OPSFIN products for **every** scheduled ESOC date. The rule was timestamped at 18:11:27 UTC. Its 552 predictions were produced without score feedback by the same programs and weights. See Transfer-note.md and operational.py inside the separate archive. This comparison overlaps the primary trial. It cannot rescue the original result. Its four annual fits are excluded.

## How to read a prediction

The CSV is a convenient view of both archives. A packet ID is the digest of its anonymous track block. The primary time is fit[0] in dates.json, measured in days since 1858-11-17 00:00 in continuous GPS time. The timestamp column in the CSV is for reading only. Use the floating-point values for scoring, with no rounding to a grid. The remaining choices and three comparison estimators are in the archive. In shapes.json a P retains the supplied tangent and an M reverses it. The arrow convention is shared by all packets.

The nine-year test uses 18 distinct bags in annual.json. Read calibrated.joint in planes.json. In order these entries are the two tilts to the terrestrial equator, the pole separation in azimuth about the terrestrial axis, the angle between orbital planes and the azimuth of the lunar pole around the solar pole. Angles are in degrees. The signed slope criterion in the frozen score.py is −23 to −16 degrees per year. The sign is fixed by the coordinate convention.

## Verification

Unpack the two archives in separate directories. Run each command in its corresponding directory. Python 3.10 or later suffices.

```sh
python main_in_stamps.py --openssl
python main_calls_stamps.py --openssl
```

```sh
python transfer_stamps.py --openssl
python ops_in_stamps.py --openssl
python ops_calls_stamps.py --openssl
```

Omit --openssl for hash checks only. Supply --ca with an independently trusted [FreeTSA](https://www.freetsa.org/) root for independent signature verification. The two dated input manifests include the digests of anon.lines and reference.json. These large geometry and answer files are omitted here. Regenerate them from the specified products and add --require-geometry for a complete input comparison. Numerical reproducibility can depend on the linear algebra environment and archive versions. The calls themselves are preserved byte for byte.

A signed receipt bounds when a file existed. A public commit lets readers check that it preceded a later public score. Neither can certify analyst blindness to public orbit records. The same investigator prepared and runs this staged holdout. All trial inputs come from reconstructed products that already use physical models.

## Archive SHA-256

- Meridian-calls.zip `17526bddb87ec5da0fbee5e2a4baef81efc0645b9c06799f3a99c20eca63878a`
- Meridian-transfer.zip `1b0cee7d5ffb1ae01abf0f52789a29e20a343ff3f466ccc2769931e27055d4b0`

## Time-stamped manifest SHA-256

- MeridianInput `8423c549674c07ae93bce01fa33f8eac92b13d43e58ce542e09137d371f12453`
- MeridianCalls `db3bde3c645a35985a97ae053309154d3bbbf89aa1a396dca1cc6a95f6389586`
- MeridianTransfer `ca877f5b981f2a83c08b3544a8388a83086c41683940e895e58bd8ea6dafb460`
- MeridianOpsInput `cc2a69e8bf386bab93ac5cfe5500a319c8fd76daae7c952860f97fae37ad5eee`
- MeridianOpsCalls `97ffed010854435eb78c8ef6eb58a783c2cebeafc3daf4131be50be677eb53b7`
