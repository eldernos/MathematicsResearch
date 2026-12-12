# Phase 54 Wave I Hail search evidence

All executable evidence below is a **Finite certificate** or an operational receipt. The strict quadratic inequalities use the existing Phase 52 **Paper proof** transfer from a negative sector-cover bound. The compactness step for a strict threshold is in the [Phase 52 paper argument](../phase52/w2-ex-q-sectors-degree-d-sol.md). The Lean benchmark is the previously established `111/100`. The new witnesses have Python exact replays. The digit-distribution problem for `ln 2` remains **Open**. Self-review and cross-model review are not independent human peer review.

## P54-Q-Calib

On Hail, the zero-float Phase 52 checker at `7e0812e9` passed its source audit, its trigonometric calibration and the complete eight-sector prefix cover of depth 4. The 85-row bound uses exponent 1 and envelope length 2. The ceiling of one million times the worst exact bound agrees with the requested calibration.

| Excess `d` | Ceiling in millionths | Strictly negative |
|---|---:|:---:|
| `297/2000` | −1302 | True |
| `743/5000` | −880 | True |
| `149/1000` | +808 | False |
| `3/20` | +5027 | False |

The diagnostic uses zero-based row indices, the exact stored upper tuples `(F, kind, h, raw)` and lower tuples `(F, h, raw)`, and weight `raw/100000`. All 85 bounds at each threshold are in Hail's `receipts/q-rows.json`. [Diagnostic replay](../../scripts/phase54_hail_q_diagnostics.py)

<!-- BEGIN GENERATED Q ROWS -->

### Nonnegative rows at excess 149/1000

Row 56, prefix `(2, 2, 3, 3)`, upper ceiling +808 millionths.

~~~text
bound = 360787790769069130898019360446759190038540741059735555477/446837229248203249227070004452884480000000000000000000000000
upper = [(8, 2, 4, 78238), (8, 3, 4, 200000), (16, 3, 4, 148906), (24, 3, 6, 149435), (32, 3, 6, 122113), (40, 0, 0, 28762), (48, 0, 0, 6787), (56, 0, 0, 1167)]
lower = [(1, 0, 31340), (4, 0, 145983), (9, -2, 200000), (14, 1, 70686), (17, -2, 43850), (18, -1, 30508), (23, 2, 121795), (27, 0, 27579), (31, 2, 104204), (36, 2, 17633), (37, 2, 24426), (44, 1, 12893), (45, 1, 1574), (53, 0, 2904)]
~~~

Row 33, prefix `(2, 3, 2)`, upper ceiling +436 millionths.

~~~text
bound = 499376247679296029140800085214110939759809958551734689877/1146928478179006166106128443106549760000000000000000000000000
upper = [(8, 2, 4, 59322), (8, 3, 4, 200000), (16, 2, 6, 76832), (16, 3, 6, 200000), (24, 3, 4, 69556), (32, 0, 0, 34802), (40, 0, 0, 12755), (48, 0, 0, 3541), (56, 0, 0, 498), (16, 5, 9, 40333), (24, 5, 1, 125798)]
lower = [(1, 0, 33993), (4, 0, 140003), (9, -2, 182863), (15, 2, 200000), (19, 0, 105653), (20, 1, 1435), (25, -2, 29728), (29, 2, 34010), (36, 2, 19274), (37, 1, 1913), (44, 1, 4794), (45, 0, 2294), (53, -1, 1335)]
~~~

### Fifteen worst rows at excess 149/1000

| Rank | Index | Prefix | Exact row bound | Ceiling in millionths |
|---:|---:|---|---|---:|
| 1 | 56 | `(2, 2, 3, 3)` | `360787790769069130898019360446759190038540741059735555477/446837229248203249227070004452884480000000000000000000000000` | +808 |
| 2 | 33 | `(2, 3, 2)` | `499376247679296029140800085214110939759809958551734689877/1146928478179006166106128443106549760000000000000000000000000` | +436 |
| 3 | 48 | `(2, 2, 2, 3)` | `-10232830870475136955105321906371157826141202349736632091/2609561536489956082637875138314240000000000000000000000000` | -3,921 |
| 4 | 34 | `(2, 3, 5)` | `-71103686501758074858060315717689666956984433547775065595941899751225608511007184633573610503626384073321/7500344825637400441545057259347559642706023476205363756725526461761546834557845504000000000000000000000000` | -9,480 |
| 5 | 7 | `(1, 2)` | `-2329734054052617799614660973513706928910843237502308390998534719064469241353227419251128654742563158132047263872843859118596924513731/233782323860146526102884627634067110683395780542763231084274985874880506609438141792336189942221246635484098560000000000000000000000000` | -9,965 |
| 6 | 8 | `(1, 3)` | `-20646317259356396468328016946562344385078924952016557020429896591477423469025775648604702698793063026795785205638791501416011389863/1544588125370385535525062021087794899375716992341488852853351027951691295812309684670793707768947948039536640000000000000000000000000` | -13,366 |
| 7 | 49 | `(2, 2, 2, 4)` | `-43872663299150649881315458638145442518777458655741353746557/2885529450578593496474758287296839680000000000000000000000000` | -15,204 |
| 8 | 57 | `(2, 2, 3, 4)` | `-60039096505153678868948788778103539158391732705277528975431/3948619248160180574123353445774622720000000000000000000000000` | -15,205 |
| 9 | 55 | `(2, 2, 3, 2)` | `-3995904374692608744295966857917896460957594353086999834517/191501669677801392525887144765521920000000000000000000000000` | -20,866 |
| 10 | 83 | `(2, 3, 4, 6)` | `-47877467223104239279780537718290492459032035818725556073141521270061608650583748888494424419400908689816433/2175099999434846128048066605210792296384746808099555489450402673910848582021775196160000000000000000000000000` | -22,011 |
| 11 | 72 | `(2, 3, 3, 3)` | `-46746359547277020296288286638768633439230750222780605596684810329864190719468804376966214940346535769603437/1666400404641764478542202077674601817099485561716968683433729221459591374530654535680000000000000000000000000` | -28,052 |
| 12 | 47 | `(2, 2, 2, 2)` | `-87003502276731940692603404414022784917460384728477393317625368376824885302793545830221928601534411236117/3027701643653799891131883579282994216952244905984708998551849039688985027099721728000000000000000000000000` | -28,735 |
| 13 | 58 | `(2, 2, 3, 5)` | `-1261645320834099537397034843147656013976750362821041395444639072696812381795766013689611667712082960339/41530148536198230573339187482544627036024493223728481487959725701891178485923840000000000000000000000000` | -30,379 |
| 14 | 43 | `(2, 4, 6)` | `-16184135782744782482791789930354191088854379969073902460956490171242975065148973152761943899037032166639/523279871556097705224073762280062300653908614618978866748292543843828848922640384000000000000000000000000` | -30,928 |
| 15 | 74 | `(2, 3, 3, 5)` | `-929195044379891166410682788465913366541100693395033776353569864457711036022194418802148409040714907473997/25001149418791334805150190864491865475686744920684545855751754872538489448526151680000000000000000000000000` | -37,166 |

### Fifteen worst rows at excess 3/20

| Rank | Index | Prefix | Exact row bound | Ceiling in millionths |
|---:|---:|---|---|---:|
| 1 | 56 | `(2, 2, 3, 3)` | `44924177165901427541238672969176094296819020487699980199/8936744584964064984541400089057689600000000000000000000000` | +5,027 |
| 2 | 33 | `(2, 3, 2)` | `1669223945596536687273361722341392938078326937080562241/358415149430939426908165138470796800000000000000000000000` | +4,658 |
| 3 | 48 | `(2, 2, 2, 3)` | `5606825183659396068284888794262283463520980356047511/17397076909933040550919167588761600000000000000000000000` | +323 |
| 4 | 34 | `(2, 3, 5)` | `-363803822920020170892899747024976397055064543255097587225711426330434000798560738686037035931142005849/150006896512748008830901145186951192854120469524107275134510529235230936691156910080000000000000000000000` | -2,425 |
| 5 | 7 | `(1, 2)` | `-59376577313685783316558773766122506562341481058160260726264603102694921479382330079852265439741439697369588877799310985368226560319/9351292954405861044115385105362684427335831221710529243370999434995220264377525671693447597688849865419363942400000000000000000000000` | -6,349 |
| 6 | 49 | `(2, 2, 2, 4)` | `-541776189828508471443857726733383389556749955216271111569/57710589011571869929495165745936793600000000000000000000000` | -9,387 |
| 7 | 57 | `(2, 2, 3, 4)` | `-801661475539635260291983694983477007450536294471232997097/78972384963203611482467068915492454400000000000000000000000` | -10,151 |
| 8 | 8 | `(1, 3)` | `-327581163154471588159903780463859525712040336409774915652983677221831696888713242685920536635178364708778411958680113201334019941/30891762507407710710501240421755897987514339846829777057067020559033825916246193693415874155378958960790732800000000000000000000000` | -10,604 |
| 9 | 83 | `(2, 3, 4, 6)` | `-600549870758420023502802294405992094564546047319920156717255342778774591552525786392224537296571241141951/43501999988696922560961332104215845927694936161991109789008053478216971640435503923200000000000000000000000` | -13,805 |
| 10 | 55 | `(2, 2, 3, 2)` | `-64045785870078910351978156423254320346427689917368765859/3830033393556027850517742895310438400000000000000000000000` | -16,721 |
| 11 | 72 | `(2, 3, 3, 3)` | `-727839296923455451111002741735766830951928707140955496611246917035127109201057988690375974271343647757219/33328008092835289570844041553492036341989711234339373668674584429191827490613090713600000000000000000000000` | -21,838 |
| 12 | 47 | `(2, 2, 2, 2)` | `-4030677984514784660690899200676869305304488134005759114963942653012927000383011370162910798148728708333/181662098619227993467913014756979653017134694359082539913110942381339101625983303680000000000000000000000` | -22,187 |
| 13 | 43 | `(2, 4, 6)` | `-238619406888894651180826435506357449773182803307951624192143841953255438809372139812982745258776778857/10465597431121954104481475245601246013078172292379577334965850876876576978452807680000000000000000000000` | -22,800 |
| 14 | 58 | `(2, 2, 3, 5)` | `-852317853934075937901572767158418200017754843547621078248471769408824010124811374711081272039233991/36113172640172374411599293463082284379151733238024766511269326697296676944281600000000000000000000000` | -23,601 |
| 15 | 74 | `(2, 3, 3, 5)` | `-13797813309420648469205151086608360540622641897418047268332749923230538572148182933822571120428783705879/500022988375826696103003817289837309513734898413690917115035097450769788970523033600000000000000000000000` | -27,594 |


<!-- END GENERATED Q ROWS -->

## P54-Log-Legendre-Pilot

The read-only owner query found one `ln 2` Legendre card at order 18. Its parameters omit a base, so it uses the engine's base-2 default. The eight base-4 controls completed in a new database and replayed from the sealed copy.

The three-node script tracked at the pinned SHA is `phase53_l1_log2_engine_sol.py`. The comparison uses its three-node prefix and a separate 201-term-index atanh bracket for `ln 2`. It also checks the prefix against the cleared Phase 53 coefficient sum and checks each card's target enclosure against the atanh bracket. The windows use the Phase 53 primes 11 and 29. The comparison computes the signed error as `4^n (ln 2 − R)`. Its base-4 digit boundary distance is the distance from `4^n R` to the nearest integer, and its two-digit boundary distance is the distance to `(1/16)ℤ`. The separately replayed engine cards concern post-clearing separation, a different finite assertion. [Comparison replay](../../scripts/phase54_hail_legendre.py) · [Phase 53 window definitions](../phase53/w1-l1-log2-engine-sol.md)

<!-- BEGIN GENERATED LEGENDRE -->

The denominator and gcd entries are exact and unshifted. The signed errors and boundary distances displayed per shift are rounded for readability. The Hail receipt `receipts/legendre-matched.json` stores both exact error endpoints, exact phases and exact distances for all 95 head-shift pairs.

### Level q = 9, p = 11, shifts 6–10

| Head | Reduced numerator | Reduced denominator | gcd with the three-node denominator |
|---|---:|---:|---:|
| Three-node | `13319866721314231` | `19216505662167240` | `19216505662167240` |
| Legendre 8 | `25786503` | `37202060` | `140` |
| Legendre 9 | `1277351989` | `1842829380` | `34020` |
| Legendre 10 | `336763603` | `485847180` | `3780` |
| Legendre 18 | `3811914076838871501` | `5499429534950270920` | `280` |

| Head | Shift | Signed scaled error 4^n(ln 2 − R) | Digit boundary distance | Two-digit boundary distance |
|---|---:|---:|---:|---:|
| Three-node | 6 | -2.91756374E-7 | 1.30851865E-1 | 5.85186529E-3 |
| Three-node | 7 | -1.16702550E-6 | 4.76592539E-1 | 2.34074612E-2 |
| Three-node | 8 | -4.66810199E-6 | 9.36298447E-2 | 3.11298447E-2 |
| Three-node | 9 | -1.86724080E-5 | 3.74519379E-1 | 4.80621289E-4 |
| Three-node | 10 | -7.46896319E-5 | 4.98077515E-1 | 1.92248516E-3 |
| Legendre 8 | 6 | 2.41331298E-9 | 1.30851571E-1 | 5.85157112E-3 |
| Legendre 8 | 7 | 9.65325193E-9 | 4.76593716E-1 | 2.34062845E-2 |
| Legendre 8 | 8 | 3.86130077E-8 | 9.36251380E-2 | 3.11251380E-2 |
| Legendre 8 | 9 | 1.54452031E-7 | 3.74500552E-1 | 4.99448149E-4 |
| Legendre 8 | 10 | 6.17808124E-7 | 4.98002207E-1 | 1.99779260E-3 |
| Legendre 9 | 6 | 7.12751922E-11 | 1.30851573E-1 | 5.85157346E-3 |
| Legendre 9 | 7 | 2.85100769E-10 | 4.76593706E-1 | 2.34062939E-2 |
| Legendre 9 | 8 | 1.14040308E-9 | 9.36251754E-2 | 3.11251754E-2 |
| Legendre 9 | 9 | 4.56161230E-9 | 3.74500702E-1 | 4.99298258E-4 |
| Legendre 9 | 10 | 1.82464492E-8 | 4.98002807E-1 | 1.99719303E-3 |
| Legendre 10 | 6 | 2.10373492E-12 | 1.30851574E-1 | 5.85157353E-3 |
| Legendre 10 | 7 | 8.41493969E-12 | 4.76593706E-1 | 2.34062941E-2 |
| Legendre 10 | 8 | 3.36597588E-11 | 9.36251765E-2 | 3.11251765E-2 |
| Legendre 10 | 9 | 1.34639035E-10 | 3.74500706E-1 | 4.99293831E-4 |
| Legendre 10 | 10 | 5.38556140E-10 | 4.98002825E-1 | 1.99717533E-3 |
| Legendre 18 | 6 | 1.19926130E-24 | 1.30851574E-1 | 5.85157354E-3 |
| Legendre 18 | 7 | 4.79704521E-24 | 4.76593706E-1 | 2.34062941E-2 |
| Legendre 18 | 8 | 1.91881808E-23 | 9.36251766E-2 | 3.11251766E-2 |
| Legendre 18 | 9 | 7.67527234E-23 | 3.74500706E-1 | 4.99293697E-4 |
| Legendre 18 | 10 | 3.07010893E-22 | 4.98002825E-1 | 1.99717479E-3 |

### Level q = 27, p = 29, shifts 15–28

| Head | Reduced numerator | Reduced denominator | gcd with the three-node denominator |
|---|---:|---:|---:|
| Three-node | `1299216967414191881175426902270625682735440460487` | `1874373875927252594832406008718724713495836908400` | `1874373875927252594832406008718724713495836908400` |
| Legendre 26 | `9247483926630414665038090827` | `13341299201650097971317224200` | `78278200` |
| Legendre 27 | `129844410561229599436416626569` | `187325887203836489047256717400` | `171194423400` |
| Legendre 28 | `649038289689489988223622997` | `936364321882081635649306200` | `19021602600` |
| Legendre 54 | `88956363277588681458981791740374806381494660745400959284161` | `128336904156094285706605506084340423531661217462210554730800` | `156556400` |

| Head | Shift | Signed scaled error 4^n(ln 2 − R) | Digit boundary distance | Two-digit boundary distance |
|---|---:|---:|---:|---:|
| Three-node | 15 | -1.82620124E-19 | 4.51069821E-2 | 1.73930179E-2 |
| Three-node | 16 | -7.30480495E-19 | 1.80427929E-1 | 7.07207150E-3 |
| Three-node | 17 | -2.92192198E-18 | 2.78288286E-1 | 2.82882860E-2 |
| Three-node | 18 | -1.16876879E-17 | 1.13153144E-1 | 1.18468561E-2 |
| Three-node | 19 | -4.67507517E-17 | 4.52612576E-1 | 1.51125757E-2 |
| Three-node | 20 | -1.87003007E-16 | 1.89549697E-1 | 2.04969712E-3 |
| Three-node | 21 | -7.48012027E-16 | 2.41801212E-1 | 8.19878849E-3 |
| Three-node | 22 | -2.99204811E-15 | 3.27951540E-2 | 2.97048460E-2 |
| Three-node | 23 | -1.19681924E-14 | 1.31180616E-1 | 6.18061588E-3 |
| Three-node | 24 | -4.78727697E-14 | 4.75277536E-1 | 2.47224635E-2 |
| Three-node | 25 | -1.91491079E-13 | 9.88898541E-2 | 2.61101459E-2 |
| Three-node | 26 | -7.65964315E-13 | 3.95559416E-1 | 2.05594163E-2 |
| Three-node | 27 | -3.06385726E-12 | 4.17762335E-1 | 1.97376653E-2 |
| Three-node | 28 | -1.22554290E-11 | 3.28950661E-1 | 1.64506613E-2 |
| Legendre 26 | 15 | 1.78037422E-31 | 4.51069821E-2 | 1.73930179E-2 |
| Legendre 26 | 16 | 7.12149688E-31 | 1.80427929E-1 | 7.07207150E-3 |
| Legendre 26 | 17 | 2.84859875E-30 | 2.78288286E-1 | 2.82882860E-2 |
| Legendre 26 | 18 | 1.13943950E-29 | 1.13153144E-1 | 1.18468561E-2 |
| Legendre 26 | 19 | 4.55775800E-29 | 4.52612576E-1 | 1.51125757E-2 |
| Legendre 26 | 20 | 1.82310320E-28 | 1.89549697E-1 | 2.04969712E-3 |
| Legendre 26 | 21 | 7.29241280E-28 | 2.41801212E-1 | 8.19878849E-3 |
| Legendre 26 | 22 | 2.91696512E-27 | 3.27951540E-2 | 2.97048460E-2 |
| Legendre 26 | 23 | 1.16678605E-26 | 1.31180616E-1 | 6.18061588E-3 |
| Legendre 26 | 24 | 4.66714419E-26 | 4.75277536E-1 | 2.47224635E-2 |
| Legendre 26 | 25 | 1.86685768E-25 | 9.88898541E-2 | 2.61101459E-2 |
| Legendre 26 | 26 | 7.46743071E-25 | 3.95559416E-1 | 2.05594163E-2 |
| Legendre 26 | 27 | 2.98697228E-24 | 4.17762335E-1 | 1.97376653E-2 |
| Legendre 26 | 28 | 1.19478891E-23 | 3.28950661E-1 | 1.64506613E-2 |
| Legendre 27 | 15 | 5.24283988E-33 | 4.51069821E-2 | 1.73930179E-2 |
| Legendre 27 | 16 | 2.09713595E-32 | 1.80427929E-1 | 7.07207150E-3 |
| Legendre 27 | 17 | 8.38854381E-32 | 2.78288286E-1 | 2.82882860E-2 |
| Legendre 27 | 18 | 3.35541753E-31 | 1.13153144E-1 | 1.18468561E-2 |
| Legendre 27 | 19 | 1.34216701E-30 | 4.52612576E-1 | 1.51125757E-2 |
| Legendre 27 | 20 | 5.36866804E-30 | 1.89549697E-1 | 2.04969712E-3 |
| Legendre 27 | 21 | 2.14746722E-29 | 2.41801212E-1 | 8.19878849E-3 |
| Legendre 27 | 22 | 8.58986887E-29 | 3.27951540E-2 | 2.97048460E-2 |
| Legendre 27 | 23 | 3.43594755E-28 | 1.31180616E-1 | 6.18061588E-3 |
| Legendre 27 | 24 | 1.37437902E-27 | 4.75277536E-1 | 2.47224635E-2 |
| Legendre 27 | 25 | 5.49751607E-27 | 9.88898541E-2 | 2.61101459E-2 |
| Legendre 27 | 26 | 2.19900643E-26 | 3.95559416E-1 | 2.05594163E-2 |
| Legendre 27 | 27 | 8.79602572E-26 | 4.17762335E-1 | 1.97376653E-2 |
| Legendre 27 | 28 | 3.51841029E-25 | 3.28950661E-1 | 1.64506613E-2 |
| Legendre 28 | 15 | 1.54387026E-34 | 4.51069821E-2 | 1.73930179E-2 |
| Legendre 28 | 16 | 6.17548103E-34 | 1.80427929E-1 | 7.07207150E-3 |
| Legendre 28 | 17 | 2.47019241E-33 | 2.78288286E-1 | 2.82882860E-2 |
| Legendre 28 | 18 | 9.88076965E-33 | 1.13153144E-1 | 1.18468561E-2 |
| Legendre 28 | 19 | 3.95230786E-32 | 4.52612576E-1 | 1.51125757E-2 |
| Legendre 28 | 20 | 1.58092314E-31 | 1.89549697E-1 | 2.04969712E-3 |
| Legendre 28 | 21 | 6.32369258E-31 | 2.41801212E-1 | 8.19878849E-3 |
| Legendre 28 | 22 | 2.52947703E-30 | 3.27951540E-2 | 2.97048460E-2 |
| Legendre 28 | 23 | 1.01179081E-29 | 1.31180616E-1 | 6.18061588E-3 |
| Legendre 28 | 24 | 4.04716325E-29 | 4.75277536E-1 | 2.47224635E-2 |
| Legendre 28 | 25 | 1.61886530E-28 | 9.88898541E-2 | 2.61101459E-2 |
| Legendre 28 | 26 | 6.47546120E-28 | 3.95559416E-1 | 2.05594163E-2 |
| Legendre 28 | 27 | 2.59018448E-27 | 4.17762335E-1 | 1.97376653E-2 |
| Legendre 28 | 28 | 1.03607379E-26 | 3.28950661E-1 | 1.64506613E-2 |
| Legendre 54 | 15 | 2.40916916E-74 | 4.51069821E-2 | 1.73930179E-2 |
| Legendre 54 | 16 | 9.63667665E-74 | 1.80427929E-1 | 7.07207150E-3 |
| Legendre 54 | 17 | 3.85467066E-73 | 2.78288286E-1 | 2.82882860E-2 |
| Legendre 54 | 18 | 1.54186826E-72 | 1.13153144E-1 | 1.18468561E-2 |
| Legendre 54 | 19 | 6.16747306E-72 | 4.52612576E-1 | 1.51125757E-2 |
| Legendre 54 | 20 | 2.46698922E-71 | 1.89549697E-1 | 2.04969712E-3 |
| Legendre 54 | 21 | 9.86795689E-71 | 2.41801212E-1 | 8.19878849E-3 |
| Legendre 54 | 22 | 3.94718276E-70 | 3.27951540E-2 | 2.97048460E-2 |
| Legendre 54 | 23 | 1.57887310E-69 | 1.31180616E-1 | 6.18061588E-3 |
| Legendre 54 | 24 | 6.31549241E-69 | 4.75277536E-1 | 2.47224635E-2 |
| Legendre 54 | 25 | 2.52619696E-68 | 9.88898541E-2 | 2.61101459E-2 |
| Legendre 54 | 26 | 1.01047879E-67 | 3.95559416E-1 | 2.05594163E-2 |
| Legendre 54 | 27 | 4.04191514E-67 | 4.17762335E-1 | 1.97376653E-2 |
| Legendre 54 | 28 | 1.61676606E-66 | 3.28950661E-1 | 1.64506613E-2 |


<!-- END GENERATED LEGENDRE -->

## P54-Q-Sector-Opt

The worker uses SciPy HiGHS on numerical samples to propose nonnegative weights. Its staged search starts with the pinned support, adds the existing checker's valid projections and sector half-plane terms, and splits a failing prefix by its next eight-way coordinate up to depth 5. For compact candidates it tries ancestor replacement, quantizes weights on several integer grids, and tests common-factor reductions. Quadrant stages restrict upper terms to cap and tangent kinds 0 and 1, as in the existing compact checker. Eight-sector stages also admit kinds 4 and 5. Each accepted full candidate has a strictly negative exact `Fraction` bound on every row and passes the pinned checker's exhaustive `sector_cover`. The compact ranking compares row count, depth, maximum raw weight bit length, total raw weight bit length, and term count in that order.

The SQLite checkpoint advances in the same transaction as the stage configuration, all saved candidate attempts, the full exact evaluation and any improved witness. A file lock excludes a second writer, and a read-only status reports committed coverage. The heartbeat is published independently of the current stage. The worker's bounded schedule and recorded results describe the tested configurations. The search does not determine the optimal possible threshold. [Worker](../../scripts/phase54_hail_q_worker.py) · [Stage manifest](manifests/q-sector-opt.json)

<!-- BEGIN Q WORKER RESULTS -->

**Finite certificates.** The two failed rows at excess `149/1000` were repaired by reweighting their existing terms. The 85-row cover stayed at depth 4. At `3/20` and `31/200`, the richer projection dictionary and extra sector splits gave strict witnesses. By the Phase 52 transfer and compactness, the strongest replayed witness below gives `β₂ > 231/200`.

| Excess | Rows | Depth | Max raw weight bits | Terms | Ceiling in millionths | Replay input |
|---|---:|---:|---:|---:|---:|---|
| `149/1000` | 85 | 4 | 18 | 2631 | −56 | [85-row repaired witness](manifests/q-149_1000@8.json) |
| `31/200` | 148 | 5 | 18 | 3856 | −264 | [Strongest threshold at handoff](manifests/q-31_200@8.json) |
| `7/50` | 36 | 3 | 13 | 584 | −2 | [Reduced 1.14 witness](manifests/q-7_50@8.json) |
| `743/5000` | 85 | 4 | 16 | 1547 | 0 | [Reduced 1.1486 witness](manifests/q-743_5000@8.json) |
| `3/20` | 99 | 5 | 16 | 1843 | 0 | [Reduced 1.15 witness](manifests/q-3_20@8.json) |
| `14/125` | 7 | 2 | 10 | 97 | −1 | [Quadrant caps and tangents witness](manifests/q-14_125@4-lean-kinds.json) |

The ceiling rounds upward to whole millionths. A ceiling of 0 in the table has a strictly negative exact bound in its witness. The three reduced eight-sector witnesses use upper kinds 0, 1, 4 and 5. The separate six-stage quadrant probe produced a finite certificate for `β₂ > 139/125` using upper kinds 0 and 1, which are available in the existing Lean certificate. The probe used a 4-sector, 7-row cover and 10-bit maximum raw weights. The larger excesses `23/200`, `3/25`, `1/8`, `13/100` and `27/200` failed in the tested quadrant configurations, with prefix `(1,1)` controlling each trial.

Replay the six exported handoff witnesses on Hail with system Python and the pinned checkout.

~~~sh
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$HOME/.elan/bin:$HOME/.nvm/versions/node/v24.22.1/bin:$PATH"
root="$HOME/NormalityRuns/phase54"
worker="$root/manifests/phase54_hail_q_worker.py"
for f in "$root/receipts/q-handoff/"q-*.json; do
  case "$f" in *.verify.json) continue;; esac
  python3 -I -B "$worker" replay "$root/src-7e0812e9" "$f"
done
~~~

<!-- END Q WORKER RESULTS -->

## Wave II adapter and scoring hook

- **Euler moving modulus.** Add a bounded work-unit adapter keyed by the exact degree or index, coefficient branch, modulus and residue interval from W1-E's manifest. Put the recurrence definition and order-independent branch witness in the candidate payload. Evaluate recurrence and congruences with integers, and tag outcomes `excluded`, `surviving` or `unevaluated` with the exact obstruction, surviving coordinates or retry limit. The frontiers should score certified coverage and residual branches separately over matched domains. Include checks for the exceptional branch in the same manifest as the `|ab| ≥ 79` sweep so an incomplete or skipped branch remains in the coverage denominator. Add a strict replay before registering finite scope metadata.
- **Paired logarithm.** Group candidates by `(q,p,n,radix,word width)` and bind each candidate to the two exact numerators and reduced denominators, the signed shifted remainder intervals, and the exact difference between the heads. Score constraints on the same translation parameter `Δ = Pj/M`. Build the permissible residues induced by matched denominators, then intersect them with the anchored numerator residue constraints and with the joint carry or word cells admitted by each avoider. Record the first empty intersection with a finite modular or interval witness. Keep counts for each avoider, window, numerator anchor, and tested contrast, and record any unresolved cells on budget exhaustion. The primary score is exclusion of a surviving avoiding model at fixed anchor and shift coverage. Post-clearing window width remains a secondary diagnostic. An unbounded conclusion needs a paper argument controlling the tested constraints across levels.
