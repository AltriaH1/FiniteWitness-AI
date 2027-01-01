"""Outward proof for an order-invariant, drift-tolerant one-bit test.

The same certificate is recomputed for two different statistical targets.
The input rows in each setting may be permuted arbitrarily. The tangent and
auxiliary probabilities only lower-bound a fixed uniform mixture. The latter
is the actual test. This analysis was designed after seeing the data.
"""

from collections import Counter
import sys, json
from clock_array import read_arrays
from clock_interval import I, PI, log, trig
from fringe_cert import clipped, unit, grid, project, dot, score_at

AUX = {
    "loaded": {
        "anchor": [
            "0.6456210793 0.7496785943 0.5974131624 0.0445783438 -0.1293448298 -0.0427955832 0.4615399468 0.7642913740 0.7394111484 0.6603115764 0.0290014915 -0.1639023878 0.0579257875 0.4042762895",
            "0.2342193348 0.7020641757 0.7090611908 0.5339315839 0.1503277822 -0.0650594957 -0.0827190673 0.2242084892 0.6899448943 0.6152187285 0.5765010793 0.1280335150 -0.0246131027 -0.0272262766",
            "0.4436497736 0.0521158206 -0.0938398055 -0.0325582688 0.5156542019 0.6567575184 0.6565453179 0.4940287663 0.0056611870 -0.1182200995 0.0142141780 0.4888193866 0.6778868451 0.7094534066",
        ],
        "t": "118.4395939880",
        "weights": [
            "531445780126 6111046296317 3111743855481 234192193015 3700331773 1870013 596 0 0 0 21 23159 64813954 7804835545",
            "69970661 6506657785 307870291008 3677101850305 4686492588685 1273691811144 47435433423 815743991 15481506 38607 321 8 634 131921",
            "15583525652 40714364 192451 1319 13924 147988 22426598 449687622 14845272883 116618817203 1835829280350 6001584864041 1833248329608 181776725996",
        ],
    },
    "pooled": {
        "anchor": [
            "0.6580967680 0.7487900230 0.5936491940 0.0539369426 -0.1312613340 -0.0391113824 0.4565620185 0.7627900867 0.7433911862 0.6557117008 0.0308406329 -0.1615370401 0.0506995995 0.4097799830",
            "0.2362859324 0.6991306841 0.7072562511 0.5343795578 0.1513474878 -0.0621517910 -0.0786454270 0.2294715918 0.6919372928 0.6262623221 0.5726238321 0.1376169957 -0.0234258493 -0.0298168450",
            "0.4328568465 0.0495574663 -0.0959515296 -0.0352503235 0.5087185993 0.6650435054 0.6559133824 0.4923478971 0.0070768909 -0.1171948438 0.0161275540 0.4772864368 0.6763672004 0.7053375853",
        ],
        "t": "118.3735329265",
        "weights": [
            "564849811396 6068689300545 3108172273187 245281132853 4089294785 2296623 856 0 0 0 51 35683 74455654 8841398366",
            "75780614 6919085262 316937726893 3671799769135 4657763130627 1297089500416 48584926063 815766516 14128258 35202 342 10 751 149910",
            "16629010324 57295500 335847 2372 17437 170447 24002395 494416941 15501547318 123992152551 1859935730381 5937043257464 1845936655048 200385405974",
        ],
    },
    "all": {
        "anchor": [
            "0.7318477391 0.7249992880 0.6254406031 0.0021018338 -0.1177248444 -0.0435151494 0.4213783956 0.7318477387 0.7249992880 0.6254403470 0.0021017168 -0.1177248457 -0.0435151838 0.4213783600",
            "0.2318583505 0.6582827681 0.6685469423 0.6125413376 0.1084999569 -0.0566606399 -0.0268234609 0.2318583505 0.6582827648 0.6685469415 0.6125413328 0.1084999569 -0.0566606394 -0.0268234473",
            "0.4812733844 0.0222666104 -0.0766022522 0.0283637909 0.4983745641 0.6814828980 0.6820552806 0.4812735405 0.0222666377 -0.0766022519 0.0283640735 0.4983747821 0.6814828986 0.6820552801",
        ],
        "t": "122.5302095589",
        "weights": [
            "725518976386 5837608986578 2986817304666 392643848728 24410779239 153878497 340945 140 22 34 51656 14383560 1878722458 30952727092",
            "1911479037 28728456187 437098972087 3499039360908 4329178213053 1510588751490 180048781137 12698614978 684945561 4832108 63229 2672 185981 17341572",
            "48755957370 555437128 15929873 306545 2046400 9074110 771669067 6373401048 79194212589 212476328994 2130008926205 5402899490182 1897475173840 221462046649",
        ],
    },
}


def actions():
    ans = []
    for l in range(14):
        z = []
        for j in range(14):
            h = trig(PI * ((2 * j - l) % 14) / 7)[0]
            t = I(1) / 3 + 4 * h / 9
            x = I(".6") * h
            z.append(clipped(x / (1 - x * t), I(".985")))
        ans.append(z)
    return ans


def records(raw, mode, o, j):
    ct = Counter()
    for row in raw[3 * j + o]:
        y = r = 0
        for i in range(12):
            if mode != "all" and not (row[1, i] and row[1, i + 12]):
                continue
            y += 1 if row[4, i] == row[4, i + 12] else -1
            r += 1
        assert abs(y) <= r <= 12
        ct[y, r] += 1
    assert sum(ct.values()) == 31
    return sorted(ct.items())


def factor(x, a, table, mode):
    ell, g = I(0), I(0)
    for (y, r), n in table:
        if r == 0:
            continue
        if mode == "pooled":
            f, s = score_at(x, a, I(y) / 12, I(r) / 12)
        else:
            f = I(r) / 12 * log((1 + x * y / r) / (1 + x * a))
            s = -I(r) / 12 * x / (1 + x * a)
        ell += n * f
        g += n * s
    return ell, g


def certify(raw, images, mode):
    pars = AUX[mode]
    t = I(pars["t"])
    assert t.l > 0
    tangent, resid, entropy = I(0), I(0), I(0)
    for o in range(3):
        a = [I(z) for z in pars["anchor"][o].split()]
        w = list(map(int, pars["weights"][o].split()))
        assert len(w) == len(a) == 14 and all(z.inside(-1, 1) for z in a)
        assert min(w) >= 0 and sum(w) > 0
        stats = [records(raw, mode, o, j) for j in range(14)]
        # Jensen with the displayed probability vector. A zero component
        # simply discards that positive summand before taking logarithms.
        g = [I(0)] * 14
        for i, n in enumerate(w):
            if not n:
                continue
            p = I(n) / sum(w)
            entropy += p * log(14 * p)
            for j in range(14):
                f, s = factor(images[i][j], a[j], stats[j], mode)
                tangent += p * f
                g[j] += p * s
        tangent -= dot(a, g)
        d, e = unit(*project(a)[1:3])
        for j in range(14):
            resid += (g[j] + t * (d * grid[j][1] + e * grid[j][2]) / 7).mag()
    B = tangent - resid - entropy
    lower = B - t * 4 / 3

    def endpoint(m):
        return (B - log(20 * m)) / t

    if mode == "loaded":
        assert lower.inside("8.6078", "8.6081")
        assert lower.l > log(5400).u
        assert endpoint(256).l > (I(4) / 3).u
        assert endpoint(512).u < (I(4) / 3).l
    if mode == "pooled":
        assert lower.inside("8.9774", "8.9777")
    if mode == "all":
        assert lower.inside(".5797", ".5801")
    return dict(
        t=t.report(),
        KL=entropy.report(),
        B=B.report(),
        residual=resid.report(),
        log_lower=lower.report(),
        endpoint_05={str(m): endpoint(m).report() for m in (1, 3, 128, 256, 512, 16384)},
    )


def check(path=None):
    raw = read_arrays(path)[0]
    acts = actions()
    return {m: certify(raw, acts, m) for m in ("loaded", "pooled", "all")}


if __name__ == "__main__":
    print(json.dumps(check(sys.argv[1] if len(sys.argv) > 1 else None), indent=2))
