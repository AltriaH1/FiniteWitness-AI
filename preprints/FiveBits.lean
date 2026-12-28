import Std

/-!
A post-disclosure decoder of the twenty groups of nine anonymous lists.
Input is the 4096-bin peak in each frozen call. The calendar decoder sees
only its rounded value modulo 32. Zero phase refers to 1986. The decoder
uses an exact 93/5-year period. It does not see a block index or any date
label. Dates appear separately in the regression theorem at the end.

Lean checks integer arithmetic and the displayed instance. The separate
Python bridge checks the numbers against the forecast and scoring files.
-/

namespace FiveBits

def five (p : Nat) : Nat := ((p + 64) / 128) % 32

def before (c a : Nat) : Nat :=
  let d := (c + 32 - a) % 32
  if 0 < d ∧ d < 16 then 1 else 0

def liftNear (c a : Nat) : Int :=
  (c : Int) + (((a : Int) + 16 - c) % 32) - 16

def rank (c : Nat) (xs : List Nat) : Nat := (xs.map (before c)).sum
def total (c : Nat) (xs : List Nat) : Int := (xs.map (liftNear c)).sum

/-- U is the sum of nine unwrapped phase counts. Round the group center
to the nearest point of a shifted 31-grid, then invert 15 modulo 31. -/
def tile (u : Int) : Int :=
  (-2 * ((31*u - 4800 + 144) / 288)) % 31

def atCode (xs : List Nat) (c : Nat) : Nat :=
  1806 + 9 * (tile (total c xs)).toNat + rank c xs

def dates (ps : List Nat) : List Nat :=
  let xs := ps.map five
  xs.map (atCode xs)

theorem tile_of_margin (u j k : Int) (hj : 0 ≤ j) (hu : j < 31)
    (hl : -144 ≤ 31*u - 4800 - 4320*j - 8928*k)
    (hr : 31*u - 4800 - 4320*j - 8928*k < 144) :
    tile u = j := by
  unfold tile
  have step : (31*u - 4800 + 144) / 288 = 15*j + 31*k := by
    have l : 0 ≤ 31*u - 4800 + 144 - (15*j + 31*k)*288 := by omega
    have h : 31*u - 4800 + 144 - (15*j + 31*k)*288 < 288 := by omega
    have a := Int.ediv_eq_zero_of_lt l h
    rw [Int.sub_mul_ediv_right _ _ (by decide : (288 : Int) ≠ 0)] at a
    omega
  rw [step, show -2*(15*j + 31*k) = j + (-j-2*k)*31 by omega]
  rw [Int.add_mul_emod_self_right,Int.emod_eq_of_lt hj hu]

theorem tile_periodic (u k : Int) : tile (u + 288*k) = tile u := by
  unfold tile
  rw [show 31*(u+288*k)-4800+144 = (31*u-4800+144)+(31*k)*288 by omega]
  rw [Int.add_mul_ediv_right _ _ (by decide : (288 : Int) ≠ 0)]
  generalize (31*u-4800+144)/288 = p
  rw [show -2*(p+31*k) = -2*p+(-2*k)*31 by omega]
  rw [Int.add_mul_emod_self_right]

theorem reorder {xs ys : List Nat} (h : xs.Perm ys) (c : Nat) :
    atCode xs c = atCode ys c := by
  have s : rank c xs = rank c ys ∧ total c xs = total c ys := by
    induction h with
    | nil => exact ⟨rfl,rfl⟩
    | cons x _ ih =>
      simp only [rank, total, List.map_cons, List.sum_cons] at *
      exact ⟨congrArg _ ih.1, congrArg _ ih.2⟩
    | swap x y zs =>
      simp only [rank, total, List.map_cons, List.sum_cons]
      constructor <;> omega
    | trans _ _ ih ij => exact ⟨ih.1.trans ij.1, ih.2.trans ij.2⟩
  unfold atCode
  rw [s.1,s.2]

theorem invariant {ps qs : List Nat} (h : ps.Perm qs) :
    (dates ps).Perm (dates qs) := by
  have g := h.map five
  have e : atCode (ps.map five) = atCode (qs.map five) := funext (reorder g)
  unfold dates
  simp only [e]
  exact g.map _

def packets : List (List Nat) :=
  [[573,3980,405,3177,191,3590,806,3867,3503],
   [758,2570,1874,1705,1049,2366,1491,1262,2118],
   [704,1601,909,492,1342,260,1795,1127,2036],
   [1227,1454,997,558,776,142,1688,355,1884],
   [1583,716,2326,952,1866,536,2120,1386,1197],
   [3112,3355,2664,3826,2220,2883,3581,2490,4014],
   [3612,193,2949,4069,3400,3197,2707,3842,2526],
   [1683,2684,1373,2096,1818,2897,1192,2343,2529],
   [1792,2311,2622,1118,835,2037,1372,1621,2487],
   [3443,2098,2310,2983,3903,2738,3216,2539,3688],
   [950,795,313,3850,3637,3460,114,479,3941],
   [1927,1289,1732,2711,2877,2978,2513,2181,1696],
   [1322,2601,2793,1092,2432,1711,1907,2088,1497],
   [1729,379,807,615,2157,1038,1943,1499,1275],
   [2821,3321,3914,76,317,2609,3764,3044,3541],
   [3493,53,3295,530,2944,3674,212,3941,791],
   [2967,434,2737,3204,3891,23,203,3441,3654],
   [1766,2453,1548,2201,1073,876,655,2017,1287],
   [3601,2754,109,3032,4013,3411,522,3811,342],
   [3495,2601,3029,3280,2793,3920,2379,52,3716]]

def key : List (List Nat) :=
  [[1840,1837,1839,1833,1838,1835,1841,1836,1834],
   [1878,1886,1883,1882,1879,1885,1881,1880,1884],
   [1952,1956,1953,1951,1955,1950,1957,1954,1958],
   [1973,1974,1972,1970,1971,1968,1975,1969,1976],
   [1919,1915,1922,1916,1920,1914,1921,1918,1917],
   [1963,1964,1961,1966,1959,1962,1965,1960,1967],
   [1928,1931,1925,1930,1927,1926,1924,1929,1923],
   [1826,1831,1825,1828,1827,1832,1824,1829,1830],
   [1864,1866,1868,1861,1860,1865,1862,1863,1867],
   [1983,1977,1978,1981,1985,1980,1982,1979,1984],
   [1823,1822,1820,1817,1816,1815,1819,1821,1818],
   [1809,1806,1808,1812,1813,1814,1811,1810,1807],
   [1843,1849,1850,1842,1848,1845,1846,1847,1844],
   [1938,1932,1934,1933,1940,1935,1939,1937,1936],
   [1906,1908,1911,1912,1913,1905,1910,1907,1909],
   [1853,1856,1852,1858,1851,1854,1857,1855,1859],
   [1888,1895,1887,1889,1892,1893,1894,1890,1891],
   [1901,1904,1900,1903,1898,1897,1896,1902,1899],
   [1872,1869,1875,1870,1874,1871,1877,1873,1876],
   [1946,1942,1944,1945,1943,1948,1941,1949,1947]]

set_option maxRecDepth 16000
set_option maxHeartbeats 18000000 in
theorem exact_dates : packets.map dates = key := by decide +kernel

theorem size : packets.length = 20 ∧ packets.flatten.length = 180 := by decide

end FiveBits
