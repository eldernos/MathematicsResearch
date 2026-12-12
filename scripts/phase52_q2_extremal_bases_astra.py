"""Exact replay of Phase 52 W1-Q2. Run with python -I -B, optionally adding -O."""

import ast
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil, comb, factorial
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def audit_source():
    tree = ast.parse(Path(__file__).read_bytes())
    for node in ast.walk(tree):
        require(not isinstance(node, (ast.Assert, ast.Div)), "assertion or true division")
        if isinstance(node, ast.Constant):
            require(type(node.value).__name__ not in ("float", "complex"), "inexact literal")
        if isinstance(node, ast.Name):
            require(node.id not in ("float", "complex", "eval", "exec", "__debug__"),
                    "forbidden name or optimization-dependent code")
        if isinstance(node, ast.Attribute):
            require(node.attr not in ("__truediv__", "__rtruediv__"), "true division")


MESH = 1024
DEN = 4 * MESH
SCALE = 10**12
PI_LOW = Q(3141592653589793, 10**15)
PI_HIGH = PI_LOW + Q(1, 10**15)
SEC_NUM, SEC_DEN = 10824, 10000


def atan_sum(inverse, length):
    return sum(Q((-1)**j, (2*j + 1)*inverse**(2*j+1)) for j in range(length))


def calibrate():
    lo = 16*atan_sum(5, 12) - 4*atan_sum(239, 5)
    hi = 16*atan_sum(5, 13) - 4*atan_sum(239, 4)
    require(PI_LOW < lo < hi < PI_HIGH and PI_HIGH**2 < 10, "Machin bounds")
    require(Q(2**22, factorial(22)) + Q(PI_HIGH - PI_LOW, 2) < Q(1, SCALE),
            "cosine Taylor remainder before integer rounding")
    require(SEC_NUM*(cos_table(DEN//8)-2) > SEC_DEN*SCALE, "sector secant")


@cache
def reduced_cos(index):
    require(0 <= index <= DEN//2, "cosine reduction")
    x2 = (PI_LOW * Q(index, DEN))**2
    term = value = Q(1)
    for j in range(1, 11):
        term *= -x2 * Q(1, 2*j*(2*j-1))
        value += term
    return (SCALE*value) // 1


@cache
def cos_table(index):
    index = abs((index + DEN) % (2*DEN) - DEN)
    if index > DEN//2:
        return -reduced_cos(DEN-index)
    return reduced_cos(index)


@cache
def samples(four_f, eighth_phase, length):
    offset = eighth_phase * (DEN//8)
    return tuple(cos_table(four_f*j + offset) for j in range(length*MESH+1))


def extrema(terms, length):
    # Each triple gives four times the frequency, eight times the phase, weight.
    totals = [0] * (length*MESH+1)
    variation = curvature = 0
    for f, h, w in terms:
        totals = [a+w*b for a, b in zip(totals, samples(f, h, length))]
        variation += abs(w)
        curvature += abs(w)*f*f
    error = Q(2*variation, SCALE) + Q(10*curvature, 128*MESH*MESH)
    return Q(min(totals), SCALE)-error, Q(max(totals), SCALE)+error


def projection_integral(projections):
    total = Q(0)
    for f, phase, signed_weight in projections:
        orientation = 1 if signed_weight > 0 else -1
        signed_sine = orientation*cos_table((4-f)*(DEN//8))-2
        phase_cos = cos_table(phase*(DEN//8))-2
        require(signed_sine > 0 and phase_cos > 0, "positive centered integral")
        total += Q(8*abs(signed_weight)*signed_sine*phase_cos, SCALE**2*f) * Q(1, PI_HIGH)
    return total


def uncenter(projections):
    return [(f, h-f, w) for f, h, w in projections]


def audit_phase51():
    positive = [304807, 146944, 82277, 35120, 12637, 935]
    base = [(10,-1,-124769), (4,0,271088), (12,0,-69336), (18,0,15154),
            (20,0,104154), (12,1,-50540), (28,1,-56954), (36,1,16808),
            (38,1,5199), (44,1,-4229)]
    a, cap, extra = 135600, 1000200, 2260
    terms = [(8*i, 0, w) for i, w in enumerate(positive, 1)]
    terms += [(f, 0, -abs(w)) for f, _, w in base]
    require(extrema(terms, 1)[0] + a >= 0, "old W positivity")
    require(a+sum(positive)-extrema(uncenter(base), 2)[0] <= cap, "old envelope")
    integral = projection_integral(base)
    require(integral-a > cap*Q(103, 1000), "old unmodified integral")
    c = Q(cos_table(DEN//8)+2, SCALE)
    require((69336+extra)**2 + 50540**2 + 2*(69336+extra)*50540*c
            < (69336+50540)**2, "old combined projection")
    require(integral-a+Q(2*extra, 3*PI_HIGH) > (cap+extra)*Q(10369, 100000),
            "old strict quadratic bound")
    print("Phase 51: both continuous envelopes and the 110369/100000 bound pass")


# Sector digits for frequencies 2,4,... | six positive weights | F,h,weight
# for centered projections. Their signs are sign(sin(pi*F/8)), with f=F/4.
ROWS = """
0 | 12142,1145,482,181,21,0 | 4,0,5689 9,-1,9639 17,-1,95 18,0,121 20,2,728 28,2,50 29,2,256 37,2,59 47,1,1
10 | 8441,6935,547,289,127,25 | 3,0,3433 4,0,2001 9,-2,3006 9,-1,3152 13,1,1604 14,2,361 17,-2,2099 17,-1,3231 28,2,463 37,2,199 45,2,21 46,2,31
11 | 9626,4820,632,322,110,11 | 3,0,2668 4,-1,339 4,0,2035 9,-2,7922 15,2,1212 17,-2,3212 21,2,109 22,2,150 28,1,473 36,1,171 37,1,30 44,0,44
12 | 8705,1638,715,377,112,16 | 3,0,3736 4,0,1328 9,-2,7139 15,2,458 19,1,820 20,2,332 28,1,557 36,0,105 36,1,120 44,1,27 45,0,22
130 | 8703,4981,6939,405,168,31 | 3,0,5517 4,0,608 9,-2,6718 15,1,378 15,2,3100 20,0,1261 21,0,1514 21,1,607 25,-2,4800 25,-1,320 36,2,259 37,2,47 45,2,77
131 | 9628,4852,5697,467,381,28 | 3,-1,2105 4,-1,3011 9,-2,7664 15,2,2496 18,-1,1672 19,0,719 23,2,2044 25,-2,3348 30,2,214 37,1,212 37,2,195 43,1,171
132 | 8346,2942,1468,503,266,24 | 2,0,272 3,0,5565 9,-2,6749 15,2,1586 19,0,1168 20,1,237 23,2,632 28,2,708 29,2,97 37,1,362 44,1,97
133 | 8177,2541,2371,687,214,25 | 2,0,1876 3,0,4624 9,-2,6638 15,2,1337 19,0,876 20,1,204 23,2,1572 28,2,896 29,2,140 36,1,404 44,1,93
134 | 7385,3289,7058,1008,235,37 | 3,0,5538 4,0,181 9,-2,5568 15,2,2526 18,-2,94 23,1,5893 23,2,439 27,2,205 28,1,834 28,2,930 36,1,526 36,2,7 45,1,97
135 | 7316,3310,6271,958,184,21 | 2,0,685 3,0,5246 9,-2,5595 15,2,2486 22,0,2184 23,0,3020 27,1,2296 35,0,562 35,1,7 44,0,84
136 | 7242,4637,6870,699,133,49 | 3,0,3662 4,0,1519 9,-2,5255 15,1,3694 22,-1,997 22,0,3782 26,1,2534 26,2,887 35,0,353 36,1,76 46,1,83
137 | 8280,4605,9589,425,205,61 | 3,0,4926 4,0,934 9,-2,6282 15,1,3377 15,2,10 21,0,2188 22,-1,2256 25,0,3460 25,1,3035 34,-2,51 37,2,296 46,1,105
14 | 5041,8596,1721,520,184,30 | 2,0,2261 3,0,4148 9,-2,3022 15,1,5060 15,2,2091 19,1,91 19,2,132 20,1,2682 28,1,1027 37,1,236 38,1,71 46,-1,59
15 | 8191,14680,1191,212,168,0 | 3,0,3381 4,0,1133 7,2,2471 9,-2,3635 15,0,11190 18,2,2780 19,2,2036 27,0,376 28,1,299 38,1,2 39,0,207 47,-2,6
16 | 9824,25822,1204,165,105,0 | 4,0,3132 5,0,516 7,2,2578 9,-2,4887 14,-1,1606 15,-2,6462 15,-1,5148 17,2,13328 18,2,333 26,-1,634 27,-1,188 38,-1,142 44,1,8 45,0,6
17 | 7048,12199,1062,289,53,11 | 3,0,1761 4,0,3746 9,-2,3581 13,0,2739 13,1,1099 14,0,767 17,0,7987 17,1,1058 26,-2,511 27,0,11 28,2,281 36,2,152 46,2,11 47,2,9
20 | 4949,9192,672,365,106,17 | 4,0,4299 10,-2,2304 13,0,3015 15,2,27 17,-2,2382 17,-1,4591 28,0,105 28,1,461 36,2,138 37,2,76 45,-1,23 46,-1,17
210 | 6907,6422,6024,414,194,46 | 4,0,4193 9,-2,4267 13,0,1817 13,1,273 14,1,660 17,-2,3775 21,1,1890 22,1,213 25,-2,4262 25,-1,259 36,2,307 37,2,28 45,2,103
211 | 7887,7674,3341,629,191,25 | 4,-1,2509 5,0,1454 9,-2,5374 13,0,1093 14,1,1394 17,-2,5601 23,2,1232 25,-2,1842 30,2,440 36,1,207 36,2,132 44,2,89
212 | 6701,6821,1278,515,202,22 | 4,0,3803 9,-2,4272 12,0,1275 13,0,247 15,2,1210 17,-2,4723 23,2,671 28,2,723 36,2,340 43,1,28 44,1,65
213 | 6539,5306,2350,662,235,33 | 4,0,3647 9,-2,4414 13,0,1626 15,2,293 17,-2,3663 23,2,1715 28,2,985 35,1,36 36,1,385 44,1,112
214 | 4953,2761,7390,1104,303,34 | 4,0,3761 9,-2,2166 12,0,1741 15,2,813 17,-2,591 23,1,1638 23,2,4754 27,2,797 28,1,1402 35,0,139 36,1,501 44,1,130
215 | 5324,3991,11476,805,224,27 | 5,0,3948 10,-1,2321 12,0,699 15,2,2666 17,-2,204 23,0,8830 23,1,479 26,2,1624 27,2,1791 35,-2,233 37,2,262 45,2,77
216 | 5785,6131,16721,601,84,20 | 5,0,4052 10,-1,2716 11,0,551 14,2,505 15,2,2859 17,-2,1865 22,-1,2220 23,-1,6500 25,2,8925 34,-2,326 37,2,72 46,2,37
217 | 6098,5252,10266,546,213,54 | 4,0,4416 9,-2,2901 12,0,1422 13,0,786 14,1,529 15,2,730 17,-2,1973 21,0,1450 22,-1,1157 22,0,1694 25,0,7039 34,-2,131 36,2,24 37,2,278 45,2,3 46,2,96
220 | 6875,4067,7421,445,187,39 | 4,0,4045 9,-2,4561 14,0,2433 14,1,217 15,1,36 18,-2,761 21,0,1137 21,1,1873 22,1,72 25,-2,5434 36,2,321 37,2,20 45,2,92
221 | 7134,4347,4058,674,202,27 | 4,0,2586 5,0,894 9,-2,5195 14,1,1204 15,2,1076 18,-1,2261 23,2,1630 25,-2,2155 30,2,472 36,1,184 36,2,177 44,1,95
2220 | 7658,4375,3662,5897,309,66 | 4,-1,3389 4,0,935 9,-2,5247 13,0,550 14,1,1833 18,-2,559 18,-1,1656 22,1,812 23,2,1705 28,0,1678 29,0,217 30,2,1064 33,-2,4220 44,2,198
2221 | 6837,4422,3405,2264,451,46 | 3,0,2642 4,0,1705 9,-2,5108 14,1,1828 17,-2,1385 18,-1,1286 23,2,2132 26,-1,902 27,0,383 31,2,1102 33,-2,951 38,2,418 44,2,162
2222 | 6917,3920,2721,1297,399,44 | 3,0,1708 4,0,2442 9,-2,5098 14,1,1779 17,-2,689 18,-1,1551 23,2,1747 26,-1,523 27,0,370 31,2,1007 37,2,537 44,2,158
2223 | 6938,3441,2518,2175,488,38 | 4,0,3668 9,-2,5031 14,1,1686 17,-2,223 18,-1,1620 23,2,1676 26,-2,618 31,2,1920 36,2,287 37,2,421 43,2,147 44,1,56
2224 | 6895,3163,1928,3936,589,41 | 4,0,2599 5,0,1019 9,-2,4775 14,1,1767 18,-1,1334 19,0,186 23,2,1509 31,1,3303 31,2,295 36,2,1062 43,1,260 44,1,5
2225 | 6324,4354,3566,8388,706,62 | 4,0,1006 5,0,2410 9,-2,3922 14,1,2300 17,-2,1715 18,-2,376 23,2,3176 31,0,6912 34,2,834 35,1,147 35,2,1488 43,1,365
2226 | 7011,4459,4281,10082,316,44 | 4,0,2051 5,0,1899 9,-2,4364 14,1,2562 15,2,359 18,-2,1602 18,-1,83 23,2,3658 30,0,2640 31,-1,3460 33,2,3772 34,1,1181 44,2,160
2227 | 7122,4161,3847,7832,279,73 | 4,0,4102 9,-2,4853 13,0,73 14,1,2332 18,-2,337 18,-1,1404 19,-1,239 23,1,1092 23,2,1835 29,0,1314 30,0,2385 33,-1,53 33,0,5117 44,2,64 45,2,112
2230 | 6687,5043,5213,5648,274,58 | 3,0,3288 4,0,1417 9,-2,4803 13,0,209 14,1,1890 17,-2,2817 23,1,4312 28,0,360 28,1,212 29,0,231 29,1,2065 33,-2,4050 44,2,174
2231 | 6539,4529,4992,2874,534,55 | 3,0,2574 4,0,1737 9,-2,4778 14,1,1850 17,-2,2506 23,2,3959 27,0,1370 28,1,158 31,2,1155 33,-2,1326 38,2,485 44,2,194
2232 | 6510,4302,4276,1489,489,53 | 3,0,3238 4,0,1315 9,-2,4737 14,1,1883 17,-2,1987 18,-1,313 23,2,3438 27,1,1009 28,1,138 31,2,1023 36,2,13 37,2,649 44,2,193
2233 | 6687,3481,3546,2640,538,54 | 4,0,3741 9,-2,4683 14,1,1808 17,-2,903 18,-1,685 23,2,3006 27,0,197 27,1,342 31,2,2372 36,2,141 37,2,676 44,1,203
2234 | 6448,3373,3285,5384,701,52 | 4,0,3675 9,-2,4467 14,1,1798 17,-2,945 18,-1,520 23,2,2989 31,1,4895 35,2,363 36,2,1061 43,1,306 44,1,16
2235 | 5993,3685,3971,3414,709,40 | 3,0,2514 4,0,1716 9,-2,4140 13,1,624 14,1,1080 17,-2,1895 23,2,3538 30,1,2919 35,1,1520 42,1,339 43,0,66
2236 | 5127,2620,5641,5447,352,48 | 4,0,3805 9,-2,2529 12,0,262 13,0,1742 14,1,231 18,-2,686 23,1,2586 23,2,2536 30,0,4089 34,1,283 34,2,2228 44,2,175
2237 | 5906,2910,4859,8098,309,59 | 3,0,2439 4,0,2057 9,-2,3654 13,0,1877 18,-2,1311 23,1,4028 29,0,1614 30,-1,2302 33,0,2348 33,1,3000 44,2,185
224 | 5358,1933,7049,1143,286,34 | 4,0,3614 9,-2,3119 13,0,1101 14,1,672 23,1,4673 23,2,1657 28,1,1920 28,2,103 35,1,114 36,1,512 44,1,95 45,1,25
225 | 4643,4154,8319,810,174,13 | 4,0,1580 5,0,2067 10,-1,2484 15,2,3355 22,0,967 23,0,6166 27,1,1074 27,2,1374 35,1,190 36,1,263 44,0,62
226 | 4964,4646,7616,522,236,69 | 4,0,4035 5,0,183 10,-1,2950 15,1,1486 15,2,2052 22,0,4423 23,-1,1052 26,1,2998 26,2,463 37,2,381 46,2,88 47,2,26
227 | 6022,4690,9748,420,184,46 | 4,0,4197 9,-2,2775 11,-1,1484 13,0,28 15,1,2936 18,-2,445 21,0,1571 22,-1,1428 22,0,1354 25,0,4742 25,1,1814 36,2,160 37,2,162 45,1,18 46,1,70
230 | 6676,5384,6119,436,186,22 | 4,0,3756 9,-2,4602 10,-2,48 14,0,631 15,1,3352 20,0,2762 23,2,741 25,-2,136 25,-1,4116 29,2,90 36,1,321 44,-1,83
231 | 6287,7090,5019,850,234,29 | 4,0,3274 5,0,211 9,-2,4374 15,2,5044 18,-1,761 19,0,1849 23,2,1783 25,-2,2704 30,2,620 36,1,228 36,2,205 44,1,106
232 | 6377,6203,2284,735,288,28 | 4,0,2866 5,0,656 9,-2,4357 15,2,4597 18,-1,291 19,0,1712 23,2,1372 28,2,718 29,2,370 36,2,212 37,1,244 44,1,112
2330 | 6423,5260,6044,5267,239,46 | 3,0,3297 4,0,1480 9,-2,4449 14,1,1339 15,1,2326 18,-2,1042 19,-2,574 19,-1,5 23,1,4831 28,2,1441 29,1,1154 29,2,373 33,-2,3637 33,-1,146 44,2,144
2331 | 6046,7127,6235,3272,619,58 | 3,0,2979 4,0,1460 9,-2,4247 15,2,4995 17,-2,353 18,-1,1655 23,2,4966 27,0,1553 28,1,316 31,2,1314 33,-2,1457 38,2,584 44,2,213
2332 | 6735,7676,5904,1970,624,66 | 3,0,1120 4,-1,3245 9,-2,4575 15,2,5625 18,-1,1952 19,0,14 23,2,4870 27,0,915 28,1,618 31,2,1298 37,2,861 44,2,235 45,1,6
2333 | 5613,7306,5863,4034,764,70 | 3,0,3945 4,0,815 9,-2,3774 15,2,5282 17,-2,820 18,-1,1009 23,2,5054 26,-1,550 27,0,301 31,2,3754 36,2,155 37,2,1019 44,1,7 44,2,271
2334 | 6018,6327,4138,6139,742,48 | 4,0,3724 9,-2,3959 15,2,4893 18,-1,1100 19,0,227 22,1,113 23,2,3699 31,1,5673 35,2,301 36,2,1242 43,1,323 44,1,3
2335 | 5872,6458,4245,3482,705,31 | 3,0,1374 4,0,2512 9,-2,4038 15,2,4702 18,-2,1668 23,1,1138 23,2,2584 30,0,459 30,1,2569 35,1,1513 42,1,401
2336 | 5605,3715,5624,5235,374,34 | 4,0,2130 5,0,1440 9,-2,3129 14,1,2805 18,-2,937 23,1,5117 29,1,63 30,0,3889 34,2,2419 43,1,139 44,1,49
2337 | 6189,3732,5167,6488,273,53 | 3,0,1681 4,0,2580 9,-2,4099 14,1,2470 18,-2,733 19,-1,685 23,1,4158 29,0,2883 29,1,11 30,0,343 33,0,177 33,1,4325 44,2,166
234 | 5190,2751,6796,1114,236,22 | 3,0,3116 4,0,1318 9,-2,3231 14,1,2231 18,-2,271 22,1,119 23,1,5977 28,1,1960 35,1,231 36,1,358 44,1,93
235 | 5303,2551,5227,990,244,18 | 4,0,3392 9,-2,3256 10,-1,67 14,1,2061 22,0,3100 23,0,1179 27,1,1687 27,2,531 35,0,617 43,-1,81 43,0,38
236 | 3776,5520,7576,784,142,51 | 4,0,3444 9,-2,49 10,-1,1925 15,1,4546 22,-1,4463 22,0,834 26,2,3769 35,0,212 35,1,225 36,1,45 46,1,87
237 | 5696,5766,8308,405,235,40 | 4,0,3960 9,-2,2166 10,-2,1538 15,1,4412 21,-1,1878 21,0,2069 25,1,5323 25,2,612 36,1,75 37,1,273 45,-1,99
240 | 4791,8129,4754,500,345,41 | 3,0,1842 4,0,2264 9,-2,2107 10,-2,727 15,0,6488 20,0,2236 20,1,1152 25,0,3228 29,2,369 37,0,169 38,0,271 45,-2,108
241 | 5049,9826,2563,722,293,38 | 3,0,3794 4,0,955 9,-2,2990 15,0,3175 15,1,4681 19,1,1809 20,1,1674 25,-1,1006 28,2,424 29,2,519 37,0,454 45,-1,102
242 | 4803,10836,1895,861,340,48 | 3,0,4486 4,0,501 9,-2,2693 15,0,568 15,1,8124 19,1,2508 20,1,789 20,2,99 21,2,346 28,2,1083 29,2,268 36,0,94 37,0,453 45,0,125
243 | 4194,11399,4469,1220,336,60 | 3,0,4161 4,0,673 9,-2,2003 15,1,6883 15,2,2532 19,0,2223 20,1,985 23,2,2680 28,2,1728 29,2,223 36,1,615 37,1,73 45,0,148
244 | 4109,9815,6013,1282,207,28 | 3,0,2418 4,0,2114 9,-2,1694 15,1,8673 18,-2,255 19,-2,602 22,1,3479 23,0,2028 28,2,2277 35,1,308 36,1,327 45,0,78
245 | 3284,6711,5740,1126,128,10 | 3,0,4675 4,0,167 10,-1,1499 15,1,5808 21,0,186 22,-1,2280 22,0,2497 27,2,2537 34,0,376 35,0,277 44,-1,50
246 | 2860,6912,4873,1039,72,26 | 3,0,3640 4,0,368 10,-1,1316 15,0,5760 21,-1,360 21,0,3369 26,2,2927 33,0,305 34,-1,220 34,0,195 46,1,45
247 | 3560,8437,5748,459,36,13 | 4,0,3278 6,1,96 10,-2,1609 15,0,6743 20,0,3572 25,2,4326 34,-2,297 46,-2,13 47,-2,9
25 | 2905,9033,1623,263,144,6 | 3,0,1376 4,0,2824 14,0,5096 15,-1,2173 19,2,3821 27,1,941 38,-1,54 38,0,145 45,-2,25
26 | 4372,12610,1135,375,76,0 | 4,0,4160 7,2,952 13,-1,190 14,-1,7932 17,2,1367 18,2,5259 26,-2,388 29,1,195 30,1,264 38,-2,138 47,2,3
27 | 4148,12832,681,452,110,34 | 3,0,1209 4,0,3642 10,-2,513 13,-1,4933 14,-1,493 17,0,1073 17,1,8217 28,0,83 29,0,141 29,1,401 37,2,216 46,0,5 47,0,44
30 | 5081,7745,645,468,82,8 | 5,0,3904 11,-1,2257 12,0,1719 14,2,452 17,-1,2665 17,0,3388 28,0,586 35,1,260 36,1,7 44,-2,34
31 | 6588,6787,910,361,83,11 | 5,0,2866 7,1,1747 10,-1,2688 12,0,1176 15,2,1755 17,-2,4174 21,1,171 22,1,346 28,1,581 36,0,196 45,-2,30
32 | 12866,2736,1188,504,134,11 | 5,0,677 7,1,3023 7,2,4530 9,-2,4501 13,1,2347 18,-1,270 20,1,1582 28,1,808 36,-1,143 36,0,138 44,0,50
33 | 15322,6533,1599,601,131,17 | 7,2,10084 9,-2,4936 12,1,740 13,1,413 15,2,4701 18,-2,67 20,1,2434 21,1,28 28,1,1018 36,-1,47 36,0,266 45,-1,48
34 | 9723,9849,2154,501,175,14 | 1,0,10907 7,2,5565 9,-2,3523 15,0,5751 15,1,2451 19,2,1059 20,1,2283 27,1,1310 36,0,231 37,0,89 44,-2,62
35 | 5850,7287,1812,243,118,0 | 3,0,3352 4,0,137 7,2,3494 13,0,1924 14,0,4123 19,2,3708 26,0,426 26,1,15 27,1,650 38,-1,174 45,-2,12
36 | 5918,10115,1509,381,64,0 | 6,1,4704 7,1,394 13,-1,2410 14,-1,4595 18,2,5520 26,-2,853 29,0,17 30,0,265 37,-2,150 47,2,6
37 | 7116,10751,654,446,92,5 | 5,0,2498 7,1,3543 12,-1,2306 13,-1,2952 17,1,5342 17,2,2645 28,-2,276 29,-1,321 36,2,218 44,-2,29
4 | 10241,2348,687,57,0,1 | 6,0,3936 7,1,4527 11,0,1318 12,1,2959 20,0,1389 28,-1,173 28,2,85 42,-2,4
5 | 27351,2500,688,0,78,7 | 7,-1,22496 11,2,7935 17,-2,448 21,-2,522 22,-2,645 31,2,78 41,0,2 41,1,22 42,0,42
6 | 22724,1034,0,128,264,42 | 6,-1,15794 10,1,10611 20,-2,20 20,2,114 23,2,100 25,-2,35 37,0,55 38,0,241 46,2,89
7 | 21827,1315,313,0,50,11 | 5,-1,4079 5,0,5115 9,0,9853 9,1,6154 18,1,287 20,2,426 21,2,177 29,2,34 30,2,34 42,-1,29 42,0,23
"""


def sector_certificates():
    paths = set()
    bounds = {}
    finite_errors = []
    for row in ROWS.strip().splitlines():
        tag, pos_field, neg_field = row.split(" | ")
        path = tuple(map(int, tag))
        require(1 <= len(path) <= 4 and max(path) < 8 and path not in paths, "sector key")
        paths.add(path)
        positives = [int(w) for w in pos_field.split(",")]
        require(len(positives) == 6 and min(positives) >= 0, "even modes")
        differences = [(8*i, 0, SEC_DEN*w) for i, w in enumerate(positives, 1)]
        projections = []
        for item in neg_field.split():
            f, h, w = map(int, item.split(","))
            require(1 <= f < 48 and f % 8 and abs(h) <= 2 and w > 0, "mode domain")
            sign = (-1)**(f//8)
            projections.append((f, h, SEC_DEN*sign*w))
            differences.append((f, 0, -SEC_DEN*w))
        a = max(0, ceil(-extrema(differences, 1)[0]))
        gamma = uncenter(projections)
        for i, digit in enumerate(path):
            gamma.append((8*(i+1), -2*digit, -SEC_NUM*positives[i]))
        p = SEC_DEN*sum(positives[len(path):])
        lower, upper = extrema(gamma, 2)
        cap = ceil(a+p-lower)
        require(cap > 0, "positive denominator")
        bound = 1 + Q(projection_integral(projections)-a, cap)
        error = Q(p-a+cap+upper, cap)
        require(bound > Q(8, 7) and error > 0, f"sector {tag} failed: {bound}")
        bounds[tag] = bound
        finite_errors.append(error)
    # Full 8-ary product, including zero transforms and phase ties.
    for full in product(range(8), repeat=4):
        require(sum(full[:j] in paths for j in range(1, 5)) == 1, "partition")
    require(len(paths) == 85, "sector leaf count")
    weakest = min(bounds, key=bounds.get)
    b = Q(bounds[weakest]*100000//1, 100000)
    c = ceil(max(finite_errors))
    require(b > Q(8, 7) and bounds[weakest] > b, "rounded strict common separation")
    print(f"Sectors: {len(paths)} leaves cover 4096 boxes; weakest {weakest}; beta_2 > {b}")
    print(f"Finite Fourier bound: n+1 < ({Q(1, 2*b)})*(k^2+{c}*k) for n+1 >= 7")
    return b, c

def endpoint_pairs(c, atom):
    """Uniform mesh, unit interval. Consecutive cells use distinct atom cross terms."""
    n = len(c)
    knots = [0] + [sum(c[i]*c[j-i] for i in range(j+1)) for j in range(n)]
    return [(2*atom*v+Q(knots[i], n), 2*atom*v+Q(knots[i+1], n))
            for i, v in enumerate(c)]


def interval_oracle(edges, heights, atom):
    """Arbitrary rational mesh. Compute convolution of intervals by overlap length."""
    require(edges[0] == 0 and edges[-1] == 1 and len(edges) == len(heights)+1,
            "step partition")
    require(all(x < y for x, y in zip(edges, edges[1:])) and min(heights) >= 0
            and atom >= 0, "positive step measure")
    knots = sorted(set(edges) | {x+y for x in edges for y in edges if x+y <= 1})
    pieces = list(zip(edges, edges[1:], heights))

    def overlap_sum(t):
        return sum(v*w*max(0, min(r, t-s)-max(l, t-u))
                   for l, r, v in pieces for s, u, w in pieces)

    pairs = []
    for l, r in zip(knots, knots[1:]):
        height = next(v for x, y, v in pieces if x <= l < y)
        pairs.append((2*atom*height + overlap_sum(l), 2*atom*height + overlap_sum(r)))
    return knots, pairs, atom*atom


def step_search():
    # Rays are optimized over all real common scales. Only comparisons are squared.
    searched = covered = finite = 0
    best = None
    for n, maximum in ((3, 12), (4, 8), (5, 6)):
        for v in product(range(maximum+1), repeat=n):
            searched += maximum
            if all(x >= y for x, y in zip(v, v[1:])):
                continue
            covered += maximum
            knots = [0] + [sum(v[i]*v[j-i] for i in range(j+1)) for j in range(n)]
            for atom_units in range(1, maximum+1):
                # Both one-sided densities on each cell, multiplied by n.
                minimum = min(2*atom_units*v[i]+min(knots[i:i+2]) for i in range(n))
                if minimum <= 0:
                    continue
                finite += 1
                m2 = Q((atom_units+sum(v))**2, n*minimum)
                if best is None or m2 < best[0]:
                    best = (m2, n, atom_units, v)
    m2, n, a, v = best
    require(m2*PI_LOW > 4 and searched == 12*13**3+8*9**4+6*7**5,
            "finite step exclusion or shape count")
    witness = endpoint_pairs(v, Q(a, n))
    require(m2*min(min(p) for p in witness) == Q((a+sum(v))**2, n*n),
            "independent winner check")
    edges = [Q(i, n) for i in range(n+1)]
    require(interval_oracle(edges, v, Q(a, n))[1] == witness, "overlap cross-check")
    print(f"Step rays: {searched} total, {covered} with a rise, {finite} scalable; "
          f"best squared mass {m2} at n={n}, a*n={a}, heights={v}")
    edges = [Q(0), Q(1, 3), Q(3, 4), Q(1)]
    knots, values, atom2 = interval_oracle(edges, [1, Q(7, 8), 1], Q(1, 2))
    require(atom2 == Q(1, 4) and len(knots) == 5 and min(map(min, values)) == 1,
            "unequal mesh positive example")
    v = (1, Q(3, 2), 0)
    pairs = endpoint_pairs(v, Q(1, 2))
    require(min(x for x, _ in pairs) == 1 and pairs[-1][1] == Q(3, 4),
            "left-endpoint-only false positive")
    pairs = endpoint_pairs((1, Q(3, 2), Q(1, 2)), Q(1, 3))
    require(min(y for _, y in pairs) == 1 and pairs[0][0] == Q(2, 3),
            "right-endpoint-only false positive")
    n = 128
    heights = [Q(8*comb(2*j, j), 4**j) for j in ((i+1)//2 for i in range(n))]
    heights[2] += Q(1, 1024)
    atom = Q(1, 16)
    values = endpoint_pairs(heights, atom)
    m2 = (atom+Q(sum(heights), n))**2
    require(heights[0] > heights[1] < heights[2] and min(map(min, values)) == 1
            and m2*PI_LOW > 4 and 1278220 < m2*10**6 < 1278221,
            "128-cell nonmonotone feasible density and strict enclosure")
    print(f"128-cell witness: atom squared {atom**2}; minimum 1; "
          f"squared mass in ({m2*10**6//1},{m2*10**6//1+1})/1000000")


def basis_checks(b, c):
    require(b == Q(28621, 25000) and c == 4, "claimed universal coefficients")
    require(Q(1, 2*b) < Q(7, 16) < Q(50000, 110369), "comparison")
    # For N<=6, k=1,2 use the unordered-pair count; k>=3 use monotonicity.
    for k in (1, 2, 3):
        cap = (k*k+k)//2 if k < 3 else 6
        require(2*b*cap < k*k+c*k, "small interval")
    count = 0
    for mask in range(1 << 10):
        basis = [0]+[i+1 for i in range(10) if mask & (1 << i)]
        counts = [0]*21
        for x, y in product(basis, repeat=2):
            counts[x+y] += 1
        n = next((i-1 for i, v in enumerate(counts) if v == 0), 20)
        active = [x for x in basis if x <= n]
        diagonals = {2*x for x in active if 2*x <= n}
        require(all(counts[j]+(j in diagonals) >= 2 for j in range(n+1)),
                "ordered-pair diagonal correction")
        k = len(active)
        require(2*b*(n+1) < k*k+c*k, "finite-basis small regression")
        count += 1
    print(f"Finite basis checks: N<=6 algebra, {count} subsets including endpoints")


def thesis_arithmetic():
    b, h = Q("0.6412020796"), Q("0.0910416766417302")
    require(b > Q(1, 4) and Q(b, 2) > h, "sine average rules out the printed cap")
    # The right side of (6.6) is increasing in M. Evaluate at M=B/2.
    lower = Q(Q(34, 9)+b, 2*(Q(34, 9)+2*b-Q(1, 4)))
    require(lower > Q(45933, 100000) > Q("0.4550452314") > Q("0.45504"),
            "thesis numerical comparison")


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="\n")
    audit_source()
    calibrate()
    audit_phase51()
    bound, coefficient = sector_certificates()
    step_search()
    basis_checks(bound, coefficient)
    thesis_arithmetic()



