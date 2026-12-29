import NorthCut
/-! Exact rational endpoints from the first stream. Input consists
of triples admitting an integer approximation, plus domain constraints.
The full geometric and bit support bounds are separate. -/
namespace NorthBox
open NorthCut
noncomputable section
set_option maxHeartbeats 5000000
set_option maxRecDepth 6000

def tests0 : List RatPair := [(3,317),(4,211),(48,317),(64,211),(81,211),(225,211),(961,211),(1444,211),(5929,211),(17424,211),(24964,211),(104976,211),(553536,211),(906304,211),(1401856,211),(5760000,211),(24920064,211),(82591744,211),(303038464,211),(321126400,211),(1762656256,211),(3347316736,211),(145106141184,211),(154618822656,211)]
def tree0 : Tree :=
  (.cut 3 317 0
    (.cut 4 211 0
    (.cut 48 317 0
    (.cut 64 211 0
    (.cut 81 211 0
    (.cut 225 211 0
    (.cut 961 211 0
    (.cut 1444 211 0
    (.cut 5929 211 0
    (.cut 17424 211 0
    (.cut 24964 211 0
    (.cut 104976 211 0
    (.cut 553536 211 0
    (.cut 906304 211 0
    (.cut 1401856 211 0
    (.cut 5760000 211 0
    (.cut 24920064 211 0
    (.cut 82591744 211 0
    (.cut 303038464 211 0 .stop .stop) .stop)
    (.cut 82591744 211 2 .stop
    (.cut 303038464 211 10 .stop
    (.cut 321126400 211 11 .stop .stop))))
    (.cut 24920064 211 3 .stop .stop)) .stop) .stop)
    (.cut 906304 211 1 .stop
    (.cut 1401856 211 2 .stop
    (.cut 5760000 211 11 .stop .stop))))
    (.cut 553536 211 4
    (.cut 1401856 211 10 .stop .stop) .stop)) .stop) .stop)
    (.cut 17424 211 2 .stop .stop)) .stop)
    (.cut 1444 211 1
    (.cut 17424 211 14 .stop .stop) .stop)) .stop) .stop) .stop)
    (.cut 48 317 1
    (.cut 64 211 1
    (.cut 81 211 1
    (.cut 225 211 3
    (.cut 961 211 13 .stop .stop) .stop) .stop) .stop)
    (.cut 48 317 2
    (.cut 64 211 2 .stop
    (.cut 81 211 3 .stop
    (.cut 225 211 10 .stop
    (.cut 961 211 46
    (.cut 1444 211 69 .stop .stop) .stop)))) .stop))) .stop)
    (.cut 3 317 1
    (.cut 4 211 1
    (.cut 48 317 11
    (.cut 64 211 14 .stop
    (.cut 81 211 18 .stop
    (.cut 225 211 52
    (.cut 5929 211 1375 .stop
    (.cut 17424 211 4043
    (.cut 24964 211 5792 .stop
    (.cut 104976 211 24359 .stop .stop)) .stop))
    (.cut 961 211 225 .stop
    (.cut 961 211 226
    (.cut 1444 211 339 .stop
    (.cut 5929 211 1395
    (.cut 17424 211 4100
    (.cut 24964 211 5874 .stop .stop) .stop) .stop)) .stop)))))
    (.cut 48 317 12
    (.cut 64 211 15 .stop
    (.cut 64 211 16
    (.cut 81 211 20
    (.cut 225 211 55 .stop
    (.cut 961 211 238 .stop
    (.cut 961 211 239
    (.cut 1444 211 359
    (.cut 5929 211 1473 .stop
    (.cut 5929 211 1474
    (.cut 17424 211 4331
    (.cut 24964 211 6205 .stop .stop)
    (.cut 17424 211 4332
    (.cut 24964 211 6206 .stop
    (.cut 104976 211 26100
    (.cut 553536 211 137625 .stop
    (.cut 906304 211 225334 .stop .stop)) .stop)) .stop))
    (.cut 17424 211 4334
    (.cut 24964 211 6209 .stop .stop) .stop))) .stop) .stop))) .stop) .stop))
    (.cut 48 317 13
    (.cut 64 211 17
    (.cut 81 211 21 .stop .stop) .stop)
    (.cut 48 317 14
    (.cut 64 211 18 .stop
    (.cut 81 211 23 .stop
    (.cut 225 211 66
    (.cut 961 211 282 .stop
    (.cut 5929 211 1744 .stop .stop))
    (.cut 961 211 285 .stop
    (.cut 961 211 286
    (.cut 1444 211 429 .stop
    (.cut 5929 211 1764 .stop
    (.cut 5929 211 1765
    (.cut 17424 211 5186 .stop
    (.cut 17424 211 5187
    (.cut 24964 211 7431 .stop
    (.cut 104976 211 31251 .stop
    (.cut 553536 211 164790
    (.cut 906304 211 269810 .stop
    (.cut 5760000 211 1714778
    (.cut 24920064 211 7418815 .stop
    (.cut 24920064 211 7418816
    (.cut 82591744 211 24587936
    (.cut 303038464 211 90215921 .stop
    (.cut 303038464 211 90215922
    (.cut 321126400 211 95600782
    (.cut 1762656256 211 524750742 .stop .stop) .stop)
    (.cut 321126400 211 95600783 .stop .stop)))
    (.cut 82591744 211 24587937
    (.cut 303038464 211 90215925
    (.cut 321126400 211 95600785 .stop
    (.cut 1762656256 211 524750762
    (.cut 3347316736 211 996511374 .stop .stop) .stop))
    (.cut 303038464 211 90215926
    (.cut 321126400 211 95600786 .stop
    (.cut 1762656256 211 524750767 .stop
    (.cut 3347316736 211 996511385
    (.cut 145106141184 211 43198756841
    (.cut 154618822656 211 46030725291 .stop .stop)
    (.cut 145106141184 211 43198756842
    (.cut 154618822656 211 46030725292 .stop .stop) .stop)) .stop))) .stop)) .stop)) .stop)) .stop)) .stop))) .stop))
    (.cut 17424 211 5189 .stop .stop)))) .stop))))) .stop)))) .stop) .stop))

theorem enclose0 (a : ℝ) (low : 1/1000000000 ≤ a) (high : a ≤ 1/2)
    (input : ∀ w ∈ tests0, allowed a w) :
    bound (46030725292789,154618822656000) ≤ a ∧ a ≤ bound (43198756842211,145106141184000) := by
  have ok : check tests0 (46030725292789,154618822656000) (43198756842211,145106141184000) tree0 (1,1000000000) (1,2) = true := by
    decide +kernel
  apply sound tree0 input ok
  · simpa [bound] using low
  · simpa [bound] using high
#print axioms NorthBox.enclose0

def tests1000 : List RatPair := [(3,317),(27,317),(81,211),(121,211),(225,211),(484,211),(507,317),(900,211),(2916,211),(6241,211),(24964,211),(47524,211),(234256,211),(341056,211),(1327104,211),(2408704,211),(9834496,211),(33177600,211),(51380224,211),(198246400,211),(243859456,211),(1396965376,211),(5898240000,211),(7223640064,211),(41108373504,211),(50751078400,211)]
def tree1000 : Tree :=
  (.cut 3 317 0
    (.cut 27 317 0
    (.cut 81 211 0
    (.cut 121 211 0
    (.cut 225 211 0
    (.cut 484 211 0
    (.cut 900 211 0
    (.cut 2916 211 0
    (.cut 6241 211 0
    (.cut 24964 211 0
    (.cut 47524 211 0
    (.cut 234256 211 0
    (.cut 341056 211 0
    (.cut 1327104 211 0
    (.cut 2408704 211 0
    (.cut 9834496 211 0
    (.cut 33177600 211 0
    (.cut 51380224 211 0
    (.cut 198246400 211 0
    (.cut 243859456 211 0 .stop .stop)
    (.cut 1396965376 211 5 .stop .stop)) .stop) .stop)
    (.cut 33177600 211 2 .stop
    (.cut 51380224 211 4 .stop .stop))) .stop)
    (.cut 2408704 211 1 .stop .stop)) .stop)
    (.cut 341056 211 1
    (.cut 1327104 211 4 .stop .stop) .stop)) .stop)
    (.cut 47524 211 1 .stop .stop)) .stop) .stop) .stop) .stop) .stop) .stop)
    (.cut 121 211 1
    (.cut 225 211 2
    (.cut 484 211 4 .stop .stop) .stop) .stop))
    (.cut 27 317 1
    (.cut 81 211 2
    (.cut 121 211 3
    (.cut 225 211 5 .stop
    (.cut 484 211 12 .stop
    (.cut 507 317 13 .stop .stop))) .stop)
    (.cut 81 211 3
    (.cut 121 211 4
    (.cut 225 211 7 .stop
    (.cut 484 211 16 .stop
    (.cut 507 317 17 .stop .stop)))
    (.cut 900 211 35 .stop .stop))
    (.cut 121 211 5 .stop
    (.cut 225 211 10 .stop
    (.cut 484 211 23
    (.cut 6241 211 299 .stop .stop) .stop)))))
    (.cut 27 317 2
    (.cut 81 211 5
    (.cut 121 211 7 .stop .stop)
    (.cut 81 211 6
    (.cut 121 211 8 .stop
    (.cut 121 211 9
    (.cut 225 211 16 .stop
    (.cut 484 211 36
    (.cut 900 211 67
    (.cut 2916 211 217 .stop .stop) .stop)
    (.cut 507 317 38 .stop .stop))) .stop))
    (.cut 121 211 10
    (.cut 484 211 40 .stop
    (.cut 2916 211 245 .stop
    (.cut 6241 211 526
    (.cut 24964 211 2104
    (.cut 47524 211 4005 .stop
    (.cut 234256 211 19745 .stop .stop))
    (.cut 234256 211 19751
    (.cut 341056 211 28755 .stop
    (.cut 1327104 211 111893 .stop
    (.cut 1327104 211 111894
    (.cut 2408704 211 203088
    (.cut 9834496 211 829188 .stop .stop)
    (.cut 9834496 211 829191
    (.cut 33177600 211 2797354 .stop .stop) .stop)) .stop))) .stop)) .stop))) .stop)))
    (.cut 81 211 8
    (.cut 121 211 12
    (.cut 225 211 22 .stop .stop) .stop) .stop))))
    (.cut 3 317 1
    (.cut 27 317 6
    (.cut 81 211 18 .stop
    (.cut 121 211 28
    (.cut 225 211 52
    (.cut 484 211 112 .stop .stop) .stop) .stop))
    (.cut 27 317 7
    (.cut 81 211 20
    (.cut 225 211 55 .stop
    (.cut 484 211 120
    (.cut 900 211 223
    (.cut 6241 211 1547 .stop
    (.cut 24964 211 6191
    (.cut 47524 211 11786
    (.cut 234256 211 58096 .stop .stop) .stop) .stop)) .stop) .stop))
    (.cut 81 211 21
    (.cut 121 211 31
    (.cut 225 211 57 .stop
    (.cut 484 211 124 .stop
    (.cut 6241 211 1609
    (.cut 24964 211 6436 .stop
    (.cut 47524 211 12253 .stop
    (.cut 234256 211 60401 .stop .stop)))
    (.cut 24964 211 6439
    (.cut 47524 211 12258 .stop .stop) .stop)))) .stop)
    (.cut 121 211 32 .stop
    (.cut 507 317 137 .stop .stop))))
    (.cut 27 317 8
    (.cut 81 211 23
    (.cut 121 211 34 .stop .stop)
    (.cut 81 211 24
    (.cut 121 211 35 .stop
    (.cut 225 211 66 .stop
    (.cut 225 211 67
    (.cut 484 211 143 .stop
    (.cut 484 211 144
    (.cut 507 317 150 .stop
    (.cut 900 211 267 .stop
    (.cut 2916 211 867 .stop
    (.cut 2916 211 868
    (.cut 6241 211 1857 .stop
    (.cut 24964 211 7431
    (.cut 47524 211 14146 .stop
    (.cut 234256 211 69732 .stop .stop))
    (.cut 24964 211 7432
    (.cut 47524 211 14148
    (.cut 234256 211 69738
    (.cut 341056 211 101532 .stop .stop)
    (.cut 234256 211 69739
    (.cut 341056 211 101533 .stop
    (.cut 1327104 211 395084 .stop
    (.cut 1327104 211 395085
    (.cut 2408704 211 717082
    (.cut 9834496 211 2927773 .stop
    (.cut 9834496 211 2927774
    (.cut 33177600 211 9877121
    (.cut 51380224 211 15296124 .stop .stop)
    (.cut 33177600 211 9877122
    (.cut 51380224 211 15296125 .stop
    (.cut 198246400 211 59018852 .stop
    (.cut 198246400 211 59018853
    (.cut 243859456 211 72598066 .stop
    (.cut 1396965376 211 415882932 .stop
    (.cut 1396965376 211 415882933
    (.cut 5898240000 211 1755932818
    (.cut 7223640064 211 2150510432 .stop
    (.cut 41108373504 211 12238149369 .stop
    (.cut 50751078400 211 15108826382 .stop .stop)))
    (.cut 5898240000 211 1755932819
    (.cut 7223640064 211 2150510433 .stop
    (.cut 41108373504 211 12238149375 .stop
    (.cut 41108373504 211 12238149376
    (.cut 50751078400 211 15108826390 .stop .stop) .stop)))
    (.cut 7223640064 211 2150510434 .stop
    (.cut 41108373504 211 12238149381
    (.cut 50751078400 211 15108826396 .stop .stop) .stop))))
    (.cut 5898240000 211 1755932822 .stop
    (.cut 7223640064 211 2150510438 .stop .stop))))) .stop))) .stop)) .stop)) .stop) .stop))) .stop)) .stop)
    (.cut 234256 211 69747 .stop .stop))))
    (.cut 6241 211 1859 .stop .stop))))) .stop)) .stop)))
    (.cut 121 211 37
    (.cut 484 211 148
    (.cut 900 211 275 .stop .stop)
    (.cut 900 211 276 .stop .stop)) .stop)))
    (.cut 27 317 9
    (.cut 81 211 26
    (.cut 225 211 72 .stop
    (.cut 484 211 156 .stop .stop))
    (.cut 81 211 27
    (.cut 121 211 40
    (.cut 225 211 74 .stop .stop) .stop)
    (.cut 121 211 41 .stop .stop)))
    (.cut 27 317 10
    (.cut 81 211 29
    (.cut 121 211 43 .stop .stop)
    (.cut 81 211 30
    (.cut 121 211 44 .stop
    (.cut 225 211 83 .stop
    (.cut 484 211 180 .stop .stop)))
    (.cut 121 211 46
    (.cut 225 211 85 .stop
    (.cut 484 211 184 .stop
    (.cut 507 317 193 .stop .stop))) .stop)))
    (.cut 27 317 11
    (.cut 81 211 32
    (.cut 225 211 89
    (.cut 484 211 191 .stop
    (.cut 900 211 356 .stop
    (.cut 6241 211 2474
    (.cut 24964 211 9896 .stop
    (.cut 47524 211 18840 .stop .stop)) .stop))) .stop)
    (.cut 81 211 33
    (.cut 121 211 49
    (.cut 225 211 91
    (.cut 507 317 205
    (.cut 900 211 364 .stop .stop) .stop) .stop) .stop)
    (.cut 121 211 50 .stop .stop)))
    (.cut 81 211 35
    (.cut 121 211 52 .stop .stop) .stop))))))) .stop))

theorem enclose1000 (a : ℝ) (low : 1/1000000000 ≤ a) (high : a ≤ 1/2)
    (input : ∀ w ∈ tests1000, allowed a w) :
    bound (4079383125263,13702791168000) ≤ a ∧ a ≤ bound (15108826390211,50751078400000) := by
  have ok : check tests1000 (4079383125263,13702791168000) (15108826390211,50751078400000) tree1000 (1,1000000000) (1,2) = true := by
    decide +kernel
  apply sound tree1000 input ok
  · simpa [bound] using low
  · simpa [bound] using high
#print axioms NorthBox.enclose1000

end
end NorthBox
