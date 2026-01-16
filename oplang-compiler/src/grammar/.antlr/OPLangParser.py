# Generated from d:/Downloads/OPLang/oplang-compiler/src/grammar/OPLang.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,64,511,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,33,
        7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,2,38,7,38,2,39,7,39,
        2,40,7,40,2,41,7,41,1,0,4,0,86,8,0,11,0,12,0,87,1,0,1,0,1,1,1,1,
        1,1,1,1,3,1,96,8,1,1,1,1,1,5,1,100,8,1,10,1,12,1,103,9,1,1,1,1,1,
        1,2,1,2,1,2,1,2,3,2,111,8,2,1,3,3,3,114,8,3,1,3,1,3,3,3,118,8,3,
        1,3,3,3,121,8,3,1,3,1,3,1,3,1,3,1,3,5,3,128,8,3,10,3,12,3,131,9,
        3,1,3,1,3,1,3,3,3,136,8,3,1,3,1,3,3,3,140,8,3,1,3,3,3,143,8,3,1,
        3,1,3,1,3,1,3,5,3,149,8,3,10,3,12,3,152,9,3,1,3,1,3,3,3,156,8,3,
        1,4,1,4,1,4,1,4,1,5,1,5,1,5,3,5,165,8,5,1,6,3,6,168,8,6,1,6,1,6,
        1,6,1,6,3,6,174,8,6,1,6,1,6,1,6,1,7,1,7,1,7,3,7,182,8,7,1,7,1,7,
        1,7,1,8,1,8,1,8,1,8,1,8,1,8,1,9,1,9,3,9,195,8,9,1,9,3,9,198,8,9,
        1,10,1,10,1,10,1,10,1,10,1,10,3,10,206,8,10,1,11,1,11,1,11,1,11,
        1,11,1,12,1,12,1,12,5,12,216,8,12,10,12,12,12,219,9,12,1,13,1,13,
        3,13,223,8,13,1,13,1,13,1,14,1,14,1,14,5,14,230,8,14,10,14,12,14,
        233,9,14,1,15,1,15,1,15,5,15,238,8,15,10,15,12,15,241,9,15,1,15,
        1,15,1,16,3,16,246,8,16,1,16,1,16,1,16,1,16,1,16,5,16,253,8,16,10,
        16,12,16,256,9,16,1,16,1,16,1,16,3,16,261,8,16,1,16,1,16,1,16,1,
        16,5,16,267,8,16,10,16,12,16,270,9,16,1,16,1,16,3,16,274,8,16,1,
        17,1,17,1,17,3,17,279,8,17,1,18,1,18,1,18,1,18,1,18,1,18,1,18,1,
        18,3,18,289,8,18,1,19,1,19,1,19,1,19,1,19,1,20,1,20,1,20,1,20,1,
        20,1,20,1,20,1,20,1,20,1,20,3,20,306,8,20,1,21,1,21,1,21,1,21,1,
        21,1,21,3,21,314,8,21,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,
        22,1,23,1,23,1,23,1,24,1,24,1,24,1,25,1,25,1,25,1,25,1,26,1,26,1,
        26,1,26,1,26,1,26,1,26,1,26,1,26,3,26,344,8,26,1,26,3,26,347,8,26,
        5,26,349,8,26,10,26,12,26,352,9,26,1,26,1,26,1,26,1,26,3,26,358,
        8,26,1,26,1,26,1,26,1,26,1,26,1,26,1,26,1,26,1,26,3,26,369,8,26,
        1,26,3,26,372,8,26,5,26,374,8,26,10,26,12,26,377,9,26,1,26,1,26,
        1,27,1,27,1,28,1,28,1,28,1,28,1,28,3,28,388,8,28,1,29,1,29,1,29,
        1,29,1,29,3,29,395,8,29,1,30,1,30,1,30,1,30,1,30,1,30,5,30,403,8,
        30,10,30,12,30,406,9,30,1,31,1,31,1,31,1,31,1,31,1,31,5,31,414,8,
        31,10,31,12,31,417,9,31,1,32,1,32,1,32,1,32,1,32,1,32,5,32,425,8,
        32,10,32,12,32,428,9,32,1,33,1,33,1,33,1,33,1,33,1,33,5,33,436,8,
        33,10,33,12,33,439,9,33,1,34,1,34,1,34,3,34,444,8,34,1,35,1,35,1,
        35,3,35,449,8,35,1,36,1,36,1,36,1,36,1,36,1,36,1,36,1,36,1,36,3,
        36,460,8,36,1,36,3,36,463,8,36,5,36,465,8,36,10,36,12,36,468,9,36,
        1,37,1,37,1,37,1,37,1,37,1,37,1,37,1,37,3,37,478,8,37,1,37,1,37,
        1,37,1,37,3,37,484,8,37,1,38,1,38,1,38,5,38,489,8,38,10,38,12,38,
        492,9,38,1,39,1,39,1,40,1,40,1,40,1,40,5,40,500,8,40,10,40,12,40,
        503,9,40,1,40,1,40,1,41,1,41,3,41,509,8,41,1,41,0,4,60,62,64,66,
        42,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,
        44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,0,8,
        2,0,7,10,58,58,1,0,15,16,1,0,34,37,1,0,32,33,1,0,38,39,1,0,26,27,
        1,0,28,31,3,0,1,1,23,23,55,57,546,0,85,1,0,0,0,2,91,1,0,0,0,4,110,
        1,0,0,0,6,155,1,0,0,0,8,157,1,0,0,0,10,161,1,0,0,0,12,167,1,0,0,
        0,14,178,1,0,0,0,16,186,1,0,0,0,18,197,1,0,0,0,20,205,1,0,0,0,22,
        207,1,0,0,0,24,212,1,0,0,0,26,220,1,0,0,0,28,226,1,0,0,0,30,234,
        1,0,0,0,32,273,1,0,0,0,34,275,1,0,0,0,36,288,1,0,0,0,38,290,1,0,
        0,0,40,305,1,0,0,0,42,307,1,0,0,0,44,315,1,0,0,0,46,324,1,0,0,0,
        48,327,1,0,0,0,50,330,1,0,0,0,52,334,1,0,0,0,54,380,1,0,0,0,56,387,
        1,0,0,0,58,394,1,0,0,0,60,396,1,0,0,0,62,407,1,0,0,0,64,418,1,0,
        0,0,66,429,1,0,0,0,68,443,1,0,0,0,70,448,1,0,0,0,72,450,1,0,0,0,
        74,483,1,0,0,0,76,485,1,0,0,0,78,493,1,0,0,0,80,495,1,0,0,0,82,508,
        1,0,0,0,84,86,3,2,1,0,85,84,1,0,0,0,86,87,1,0,0,0,87,85,1,0,0,0,
        87,88,1,0,0,0,88,89,1,0,0,0,89,90,5,0,0,1,90,1,1,0,0,0,91,92,5,2,
        0,0,92,95,5,58,0,0,93,94,5,3,0,0,94,96,5,58,0,0,95,93,1,0,0,0,95,
        96,1,0,0,0,96,97,1,0,0,0,97,101,5,47,0,0,98,100,3,4,2,0,99,98,1,
        0,0,0,100,103,1,0,0,0,101,99,1,0,0,0,101,102,1,0,0,0,102,104,1,0,
        0,0,103,101,1,0,0,0,104,105,5,48,0,0,105,3,1,0,0,0,106,111,3,6,3,
        0,107,111,3,12,6,0,108,111,3,14,7,0,109,111,3,16,8,0,110,106,1,0,
        0,0,110,107,1,0,0,0,110,108,1,0,0,0,110,109,1,0,0,0,111,5,1,0,0,
        0,112,114,5,4,0,0,113,112,1,0,0,0,113,114,1,0,0,0,114,115,1,0,0,
        0,115,121,5,5,0,0,116,118,5,5,0,0,117,116,1,0,0,0,117,118,1,0,0,
        0,118,119,1,0,0,0,119,121,5,4,0,0,120,113,1,0,0,0,120,117,1,0,0,
        0,120,121,1,0,0,0,121,122,1,0,0,0,122,123,3,20,10,0,123,124,5,43,
        0,0,124,129,3,10,5,0,125,126,5,54,0,0,126,128,3,10,5,0,127,125,1,
        0,0,0,128,131,1,0,0,0,129,127,1,0,0,0,129,130,1,0,0,0,130,132,1,
        0,0,0,131,129,1,0,0,0,132,133,5,51,0,0,133,156,1,0,0,0,134,136,5,
        4,0,0,135,134,1,0,0,0,135,136,1,0,0,0,136,137,1,0,0,0,137,143,5,
        5,0,0,138,140,5,5,0,0,139,138,1,0,0,0,139,140,1,0,0,0,140,141,1,
        0,0,0,141,143,5,4,0,0,142,135,1,0,0,0,142,139,1,0,0,0,142,143,1,
        0,0,0,143,144,1,0,0,0,144,145,3,20,10,0,145,150,3,10,5,0,146,147,
        5,54,0,0,147,149,3,10,5,0,148,146,1,0,0,0,149,152,1,0,0,0,150,148,
        1,0,0,0,150,151,1,0,0,0,151,153,1,0,0,0,152,150,1,0,0,0,153,154,
        5,51,0,0,154,156,1,0,0,0,155,120,1,0,0,0,155,142,1,0,0,0,156,7,1,
        0,0,0,157,158,5,58,0,0,158,159,5,42,0,0,159,160,3,54,27,0,160,9,
        1,0,0,0,161,164,5,58,0,0,162,163,5,42,0,0,163,165,3,54,27,0,164,
        162,1,0,0,0,164,165,1,0,0,0,165,11,1,0,0,0,166,168,5,4,0,0,167,166,
        1,0,0,0,167,168,1,0,0,0,168,169,1,0,0,0,169,170,3,18,9,0,170,171,
        5,58,0,0,171,173,5,45,0,0,172,174,3,24,12,0,173,172,1,0,0,0,173,
        174,1,0,0,0,174,175,1,0,0,0,175,176,5,46,0,0,176,177,3,30,15,0,177,
        13,1,0,0,0,178,179,5,58,0,0,179,181,5,45,0,0,180,182,3,24,12,0,181,
        180,1,0,0,0,181,182,1,0,0,0,182,183,1,0,0,0,183,184,5,46,0,0,184,
        185,3,30,15,0,185,15,1,0,0,0,186,187,5,44,0,0,187,188,5,58,0,0,188,
        189,5,45,0,0,189,190,5,46,0,0,190,191,3,30,15,0,191,17,1,0,0,0,192,
        194,3,20,10,0,193,195,5,43,0,0,194,193,1,0,0,0,194,195,1,0,0,0,195,
        198,1,0,0,0,196,198,5,6,0,0,197,192,1,0,0,0,197,196,1,0,0,0,198,
        19,1,0,0,0,199,206,5,7,0,0,200,206,5,8,0,0,201,206,5,9,0,0,202,206,
        5,10,0,0,203,206,5,58,0,0,204,206,3,22,11,0,205,199,1,0,0,0,205,
        200,1,0,0,0,205,201,1,0,0,0,205,202,1,0,0,0,205,203,1,0,0,0,205,
        204,1,0,0,0,206,21,1,0,0,0,207,208,7,0,0,0,208,209,5,49,0,0,209,
        210,5,56,0,0,210,211,5,50,0,0,211,23,1,0,0,0,212,217,3,26,13,0,213,
        214,5,51,0,0,214,216,3,26,13,0,215,213,1,0,0,0,216,219,1,0,0,0,217,
        215,1,0,0,0,217,218,1,0,0,0,218,25,1,0,0,0,219,217,1,0,0,0,220,222,
        3,20,10,0,221,223,5,43,0,0,222,221,1,0,0,0,222,223,1,0,0,0,223,224,
        1,0,0,0,224,225,3,28,14,0,225,27,1,0,0,0,226,231,5,58,0,0,227,228,
        5,54,0,0,228,230,5,58,0,0,229,227,1,0,0,0,230,233,1,0,0,0,231,229,
        1,0,0,0,231,232,1,0,0,0,232,29,1,0,0,0,233,231,1,0,0,0,234,239,5,
        47,0,0,235,238,3,32,16,0,236,238,3,36,18,0,237,235,1,0,0,0,237,236,
        1,0,0,0,238,241,1,0,0,0,239,237,1,0,0,0,239,240,1,0,0,0,240,242,
        1,0,0,0,241,239,1,0,0,0,242,243,5,48,0,0,243,31,1,0,0,0,244,246,
        5,5,0,0,245,244,1,0,0,0,245,246,1,0,0,0,246,247,1,0,0,0,247,248,
        3,20,10,0,248,249,5,43,0,0,249,254,3,8,4,0,250,251,5,54,0,0,251,
        253,3,8,4,0,252,250,1,0,0,0,253,256,1,0,0,0,254,252,1,0,0,0,254,
        255,1,0,0,0,255,257,1,0,0,0,256,254,1,0,0,0,257,258,5,51,0,0,258,
        274,1,0,0,0,259,261,5,5,0,0,260,259,1,0,0,0,260,261,1,0,0,0,261,
        262,1,0,0,0,262,263,3,20,10,0,263,268,3,34,17,0,264,265,5,54,0,0,
        265,267,3,34,17,0,266,264,1,0,0,0,267,270,1,0,0,0,268,266,1,0,0,
        0,268,269,1,0,0,0,269,271,1,0,0,0,270,268,1,0,0,0,271,272,5,51,0,
        0,272,274,1,0,0,0,273,245,1,0,0,0,273,260,1,0,0,0,274,33,1,0,0,0,
        275,278,5,58,0,0,276,277,5,42,0,0,277,279,3,54,27,0,278,276,1,0,
        0,0,278,279,1,0,0,0,279,35,1,0,0,0,280,289,3,38,19,0,281,289,3,42,
        21,0,282,289,3,44,22,0,283,289,3,46,23,0,284,289,3,48,24,0,285,289,
        3,50,25,0,286,289,3,52,26,0,287,289,3,30,15,0,288,280,1,0,0,0,288,
        281,1,0,0,0,288,282,1,0,0,0,288,283,1,0,0,0,288,284,1,0,0,0,288,
        285,1,0,0,0,288,286,1,0,0,0,288,287,1,0,0,0,289,37,1,0,0,0,290,291,
        3,40,20,0,291,292,5,42,0,0,292,293,3,54,27,0,293,294,5,51,0,0,294,
        39,1,0,0,0,295,306,5,58,0,0,296,297,3,72,36,0,297,298,5,53,0,0,298,
        299,5,58,0,0,299,306,1,0,0,0,300,301,3,72,36,0,301,302,5,49,0,0,
        302,303,3,54,27,0,303,304,5,50,0,0,304,306,1,0,0,0,305,295,1,0,0,
        0,305,296,1,0,0,0,305,300,1,0,0,0,306,41,1,0,0,0,307,308,5,11,0,
        0,308,309,3,54,27,0,309,310,5,12,0,0,310,313,3,36,18,0,311,312,5,
        13,0,0,312,314,3,36,18,0,313,311,1,0,0,0,313,314,1,0,0,0,314,43,
        1,0,0,0,315,316,5,14,0,0,316,317,5,58,0,0,317,318,5,42,0,0,318,319,
        3,54,27,0,319,320,7,1,0,0,320,321,3,54,27,0,321,322,5,17,0,0,322,
        323,3,36,18,0,323,45,1,0,0,0,324,325,5,18,0,0,325,326,5,51,0,0,326,
        47,1,0,0,0,327,328,5,19,0,0,328,329,5,51,0,0,329,49,1,0,0,0,330,
        331,5,20,0,0,331,332,3,54,27,0,332,333,5,51,0,0,333,51,1,0,0,0,334,
        350,3,74,37,0,335,336,5,49,0,0,336,337,3,54,27,0,337,338,5,50,0,
        0,338,349,1,0,0,0,339,340,5,53,0,0,340,346,5,58,0,0,341,343,5,45,
        0,0,342,344,3,76,38,0,343,342,1,0,0,0,343,344,1,0,0,0,344,345,1,
        0,0,0,345,347,5,46,0,0,346,341,1,0,0,0,346,347,1,0,0,0,347,349,1,
        0,0,0,348,335,1,0,0,0,348,339,1,0,0,0,349,352,1,0,0,0,350,348,1,
        0,0,0,350,351,1,0,0,0,351,353,1,0,0,0,352,350,1,0,0,0,353,354,5,
        53,0,0,354,355,5,58,0,0,355,357,5,45,0,0,356,358,3,76,38,0,357,356,
        1,0,0,0,357,358,1,0,0,0,358,359,1,0,0,0,359,375,5,46,0,0,360,361,
        5,49,0,0,361,362,3,54,27,0,362,363,5,50,0,0,363,374,1,0,0,0,364,
        365,5,53,0,0,365,371,5,58,0,0,366,368,5,45,0,0,367,369,3,76,38,0,
        368,367,1,0,0,0,368,369,1,0,0,0,369,370,1,0,0,0,370,372,5,46,0,0,
        371,366,1,0,0,0,371,372,1,0,0,0,372,374,1,0,0,0,373,360,1,0,0,0,
        373,364,1,0,0,0,374,377,1,0,0,0,375,373,1,0,0,0,375,376,1,0,0,0,
        376,378,1,0,0,0,377,375,1,0,0,0,378,379,5,51,0,0,379,53,1,0,0,0,
        380,381,3,56,28,0,381,55,1,0,0,0,382,383,3,58,29,0,383,384,7,2,0,
        0,384,385,3,58,29,0,385,388,1,0,0,0,386,388,3,58,29,0,387,382,1,
        0,0,0,387,386,1,0,0,0,388,57,1,0,0,0,389,390,3,60,30,0,390,391,7,
        3,0,0,391,392,3,60,30,0,392,395,1,0,0,0,393,395,3,60,30,0,394,389,
        1,0,0,0,394,393,1,0,0,0,395,59,1,0,0,0,396,397,6,30,-1,0,397,398,
        3,62,31,0,398,404,1,0,0,0,399,400,10,2,0,0,400,401,7,4,0,0,401,403,
        3,62,31,0,402,399,1,0,0,0,403,406,1,0,0,0,404,402,1,0,0,0,404,405,
        1,0,0,0,405,61,1,0,0,0,406,404,1,0,0,0,407,408,6,31,-1,0,408,409,
        3,64,32,0,409,415,1,0,0,0,410,411,10,2,0,0,411,412,7,5,0,0,412,414,
        3,64,32,0,413,410,1,0,0,0,414,417,1,0,0,0,415,413,1,0,0,0,415,416,
        1,0,0,0,416,63,1,0,0,0,417,415,1,0,0,0,418,419,6,32,-1,0,419,420,
        3,66,33,0,420,426,1,0,0,0,421,422,10,2,0,0,422,423,7,6,0,0,423,425,
        3,66,33,0,424,421,1,0,0,0,425,428,1,0,0,0,426,424,1,0,0,0,426,427,
        1,0,0,0,427,65,1,0,0,0,428,426,1,0,0,0,429,430,6,33,-1,0,430,431,
        3,68,34,0,431,437,1,0,0,0,432,433,10,2,0,0,433,434,5,41,0,0,434,
        436,3,68,34,0,435,432,1,0,0,0,436,439,1,0,0,0,437,435,1,0,0,0,437,
        438,1,0,0,0,438,67,1,0,0,0,439,437,1,0,0,0,440,441,5,40,0,0,441,
        444,3,68,34,0,442,444,3,70,35,0,443,440,1,0,0,0,443,442,1,0,0,0,
        444,69,1,0,0,0,445,446,7,5,0,0,446,449,3,70,35,0,447,449,3,72,36,
        0,448,445,1,0,0,0,448,447,1,0,0,0,449,71,1,0,0,0,450,466,3,74,37,
        0,451,452,5,49,0,0,452,453,3,54,27,0,453,454,5,50,0,0,454,465,1,
        0,0,0,455,456,5,53,0,0,456,462,5,58,0,0,457,459,5,45,0,0,458,460,
        3,76,38,0,459,458,1,0,0,0,459,460,1,0,0,0,460,461,1,0,0,0,461,463,
        5,46,0,0,462,457,1,0,0,0,462,463,1,0,0,0,463,465,1,0,0,0,464,451,
        1,0,0,0,464,455,1,0,0,0,465,468,1,0,0,0,466,464,1,0,0,0,466,467,
        1,0,0,0,467,73,1,0,0,0,468,466,1,0,0,0,469,470,5,45,0,0,470,471,
        3,54,27,0,471,472,5,46,0,0,472,484,1,0,0,0,473,474,5,21,0,0,474,
        475,5,58,0,0,475,477,5,45,0,0,476,478,3,76,38,0,477,476,1,0,0,0,
        477,478,1,0,0,0,478,479,1,0,0,0,479,484,5,46,0,0,480,484,5,58,0,
        0,481,484,5,22,0,0,482,484,3,82,41,0,483,469,1,0,0,0,483,473,1,0,
        0,0,483,480,1,0,0,0,483,481,1,0,0,0,483,482,1,0,0,0,484,75,1,0,0,
        0,485,490,3,54,27,0,486,487,5,54,0,0,487,489,3,54,27,0,488,486,1,
        0,0,0,489,492,1,0,0,0,490,488,1,0,0,0,490,491,1,0,0,0,491,77,1,0,
        0,0,492,490,1,0,0,0,493,494,7,7,0,0,494,79,1,0,0,0,495,496,5,47,
        0,0,496,501,3,78,39,0,497,498,5,54,0,0,498,500,3,78,39,0,499,497,
        1,0,0,0,500,503,1,0,0,0,501,499,1,0,0,0,501,502,1,0,0,0,502,504,
        1,0,0,0,503,501,1,0,0,0,504,505,5,48,0,0,505,81,1,0,0,0,506,509,
        3,78,39,0,507,509,3,80,40,0,508,506,1,0,0,0,508,507,1,0,0,0,509,
        83,1,0,0,0,60,87,95,101,110,113,117,120,129,135,139,142,150,155,
        164,167,173,181,194,197,205,217,222,231,237,239,245,254,260,268,
        273,278,288,305,313,343,346,348,350,357,368,371,373,375,387,394,
        404,415,426,437,443,448,459,462,464,466,477,483,490,501,508
    ]

class OPLangParser ( Parser ):

    grammarFileName = "OPLang.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "'class'", "'extends'", "'static'", 
                     "'final'", "'void'", "'int'", "'float'", "'boolean'", 
                     "'string'", "'if'", "'then'", "'else'", "'for'", "'to'", 
                     "'downto'", "'do'", "'break'", "'continue'", "'return'", 
                     "'new'", "'this'", "'nil'", "'true'", "'false'", "'+'", 
                     "'-'", "'*'", "'/'", "'\\'", "'%'", "'=='", "'!='", 
                     "'<'", "'<='", "'>'", "'>='", "'&&'", "'||'", "'!'", 
                     "'^'", "':='", "'&'", "'~'", "'('", "')'", "'{'", "'}'", 
                     "'['", "']'", "';'", "':'", "'.'", "','" ]

    symbolicNames = [ "<INVALID>", "BOOLLIT", "CLASS", "EXTENDS", "STATIC", 
                      "FINAL", "VOID", "INT", "FLOAT", "BOOLEAN", "STRING", 
                      "IF", "THEN", "ELSE", "FOR", "TO", "DOWNTO", "DO", 
                      "BREAK", "CONTINUE", "RETURN", "NEW", "THIS", "NIL", 
                      "TRUE", "FALSE", "ADD", "SUB", "MUL", "DIV", "INTDIV", 
                      "MOD", "EQ", "NEQ", "LT", "LE", "GT", "GE", "AND", 
                      "OR", "NOT", "CONCAT", "ASSIGN", "AMPERSAND", "TILDE", 
                      "LP", "RP", "LB", "RB", "LSB", "RSB", "SEMICOLON", 
                      "COLON", "DOT", "COMMA", "FLOATLIT", "INTLIT", "STRINGLIT", 
                      "ID", "BLOCK_COMMENT", "LINE_COMMENT", "WS", "UNCLOSE_STRING", 
                      "ILLEGAL_ESCAPE", "ERROR_CHAR" ]

    RULE_program = 0
    RULE_classDecl = 1
    RULE_memberDecl = 2
    RULE_attributeDecl = 3
    RULE_refInitMust = 4
    RULE_attrInit = 5
    RULE_methodDecl = 6
    RULE_constructorDecl = 7
    RULE_destructorDecl = 8
    RULE_returnType = 9
    RULE_varType = 10
    RULE_arrayType = 11
    RULE_paramList = 12
    RULE_param = 13
    RULE_idList = 14
    RULE_blockStmt = 15
    RULE_varDecl = 16
    RULE_varInit = 17
    RULE_stmt = 18
    RULE_assignStmt = 19
    RULE_lhs = 20
    RULE_ifStmt = 21
    RULE_forStmt = 22
    RULE_breakStmt = 23
    RULE_continueStmt = 24
    RULE_returnStmt = 25
    RULE_methodInvokeStmt = 26
    RULE_expr = 27
    RULE_relExpr = 28
    RULE_eqExpr = 29
    RULE_andOrExpr = 30
    RULE_addExpr = 31
    RULE_mulExpr = 32
    RULE_concatExpr = 33
    RULE_unaryNot = 34
    RULE_unarySign = 35
    RULE_postfixExpr = 36
    RULE_primary = 37
    RULE_argList = 38
    RULE_literalNoArray = 39
    RULE_arrayLit = 40
    RULE_literal = 41

    ruleNames =  [ "program", "classDecl", "memberDecl", "attributeDecl", 
                   "refInitMust", "attrInit", "methodDecl", "constructorDecl", 
                   "destructorDecl", "returnType", "varType", "arrayType", 
                   "paramList", "param", "idList", "blockStmt", "varDecl", 
                   "varInit", "stmt", "assignStmt", "lhs", "ifStmt", "forStmt", 
                   "breakStmt", "continueStmt", "returnStmt", "methodInvokeStmt", 
                   "expr", "relExpr", "eqExpr", "andOrExpr", "addExpr", 
                   "mulExpr", "concatExpr", "unaryNot", "unarySign", "postfixExpr", 
                   "primary", "argList", "literalNoArray", "arrayLit", "literal" ]

    EOF = Token.EOF
    BOOLLIT=1
    CLASS=2
    EXTENDS=3
    STATIC=4
    FINAL=5
    VOID=6
    INT=7
    FLOAT=8
    BOOLEAN=9
    STRING=10
    IF=11
    THEN=12
    ELSE=13
    FOR=14
    TO=15
    DOWNTO=16
    DO=17
    BREAK=18
    CONTINUE=19
    RETURN=20
    NEW=21
    THIS=22
    NIL=23
    TRUE=24
    FALSE=25
    ADD=26
    SUB=27
    MUL=28
    DIV=29
    INTDIV=30
    MOD=31
    EQ=32
    NEQ=33
    LT=34
    LE=35
    GT=36
    GE=37
    AND=38
    OR=39
    NOT=40
    CONCAT=41
    ASSIGN=42
    AMPERSAND=43
    TILDE=44
    LP=45
    RP=46
    LB=47
    RB=48
    LSB=49
    RSB=50
    SEMICOLON=51
    COLON=52
    DOT=53
    COMMA=54
    FLOATLIT=55
    INTLIT=56
    STRINGLIT=57
    ID=58
    BLOCK_COMMENT=59
    LINE_COMMENT=60
    WS=61
    UNCLOSE_STRING=62
    ILLEGAL_ESCAPE=63
    ERROR_CHAR=64

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(OPLangParser.EOF, 0)

        def classDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ClassDeclContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ClassDeclContext,i)


        def getRuleIndex(self):
            return OPLangParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)




    def program(self):

        localctx = OPLangParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 85 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 84
                self.classDecl()
                self.state = 87 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==2):
                    break

            self.state = 89
            self.match(OPLangParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClassDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CLASS(self):
            return self.getToken(OPLangParser.CLASS, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.ID)
            else:
                return self.getToken(OPLangParser.ID, i)

        def LB(self):
            return self.getToken(OPLangParser.LB, 0)

        def RB(self):
            return self.getToken(OPLangParser.RB, 0)

        def EXTENDS(self):
            return self.getToken(OPLangParser.EXTENDS, 0)

        def memberDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.MemberDeclContext)
            else:
                return self.getTypedRuleContext(OPLangParser.MemberDeclContext,i)


        def getRuleIndex(self):
            return OPLangParser.RULE_classDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClassDecl" ):
                listener.enterClassDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClassDecl" ):
                listener.exitClassDecl(self)




    def classDecl(self):

        localctx = OPLangParser.ClassDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_classDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 91
            self.match(OPLangParser.CLASS)
            self.state = 92
            self.match(OPLangParser.ID)
            self.state = 95
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==3:
                self.state = 93
                self.match(OPLangParser.EXTENDS)
                self.state = 94
                self.match(OPLangParser.ID)


            self.state = 97
            self.match(OPLangParser.LB)
            self.state = 101
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 288247968337758192) != 0):
                self.state = 98
                self.memberDecl()
                self.state = 103
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 104
            self.match(OPLangParser.RB)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MemberDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def attributeDecl(self):
            return self.getTypedRuleContext(OPLangParser.AttributeDeclContext,0)


        def methodDecl(self):
            return self.getTypedRuleContext(OPLangParser.MethodDeclContext,0)


        def constructorDecl(self):
            return self.getTypedRuleContext(OPLangParser.ConstructorDeclContext,0)


        def destructorDecl(self):
            return self.getTypedRuleContext(OPLangParser.DestructorDeclContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_memberDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMemberDecl" ):
                listener.enterMemberDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMemberDecl" ):
                listener.exitMemberDecl(self)




    def memberDecl(self):

        localctx = OPLangParser.MemberDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_memberDecl)
        try:
            self.state = 110
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 106
                self.attributeDecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 107
                self.methodDecl()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 108
                self.constructorDecl()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 109
                self.destructorDecl()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AttributeDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def varType(self):
            return self.getTypedRuleContext(OPLangParser.VarTypeContext,0)


        def AMPERSAND(self):
            return self.getToken(OPLangParser.AMPERSAND, 0)

        def attrInit(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.AttrInitContext)
            else:
                return self.getTypedRuleContext(OPLangParser.AttrInitContext,i)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def FINAL(self):
            return self.getToken(OPLangParser.FINAL, 0)

        def STATIC(self):
            return self.getToken(OPLangParser.STATIC, 0)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.COMMA)
            else:
                return self.getToken(OPLangParser.COMMA, i)

        def getRuleIndex(self):
            return OPLangParser.RULE_attributeDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAttributeDecl" ):
                listener.enterAttributeDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAttributeDecl" ):
                listener.exitAttributeDecl(self)




    def attributeDecl(self):

        localctx = OPLangParser.AttributeDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_attributeDecl)
        self._la = 0 # Token type
        try:
            self.state = 155
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,12,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 120
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
                if la_ == 1:
                    self.state = 113
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==4:
                        self.state = 112
                        self.match(OPLangParser.STATIC)


                    self.state = 115
                    self.match(OPLangParser.FINAL)

                elif la_ == 2:
                    self.state = 117
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==5:
                        self.state = 116
                        self.match(OPLangParser.FINAL)


                    self.state = 119
                    self.match(OPLangParser.STATIC)


                self.state = 122
                self.varType()
                self.state = 123
                self.match(OPLangParser.AMPERSAND)
                self.state = 124
                self.attrInit()
                self.state = 129
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==54:
                    self.state = 125
                    self.match(OPLangParser.COMMA)
                    self.state = 126
                    self.attrInit()
                    self.state = 131
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 132
                self.match(OPLangParser.SEMICOLON)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 142
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                if la_ == 1:
                    self.state = 135
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==4:
                        self.state = 134
                        self.match(OPLangParser.STATIC)


                    self.state = 137
                    self.match(OPLangParser.FINAL)

                elif la_ == 2:
                    self.state = 139
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==5:
                        self.state = 138
                        self.match(OPLangParser.FINAL)


                    self.state = 141
                    self.match(OPLangParser.STATIC)


                self.state = 144
                self.varType()
                self.state = 145
                self.attrInit()
                self.state = 150
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==54:
                    self.state = 146
                    self.match(OPLangParser.COMMA)
                    self.state = 147
                    self.attrInit()
                    self.state = 152
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 153
                self.match(OPLangParser.SEMICOLON)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RefInitMustContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def ASSIGN(self):
            return self.getToken(OPLangParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(OPLangParser.ExprContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_refInitMust

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRefInitMust" ):
                listener.enterRefInitMust(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRefInitMust" ):
                listener.exitRefInitMust(self)




    def refInitMust(self):

        localctx = OPLangParser.RefInitMustContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_refInitMust)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 157
            self.match(OPLangParser.ID)
            self.state = 158
            self.match(OPLangParser.ASSIGN)
            self.state = 159
            self.expr()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AttrInitContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def ASSIGN(self):
            return self.getToken(OPLangParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(OPLangParser.ExprContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_attrInit

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAttrInit" ):
                listener.enterAttrInit(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAttrInit" ):
                listener.exitAttrInit(self)




    def attrInit(self):

        localctx = OPLangParser.AttrInitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_attrInit)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 161
            self.match(OPLangParser.ID)
            self.state = 164
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==42:
                self.state = 162
                self.match(OPLangParser.ASSIGN)
                self.state = 163
                self.expr()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MethodDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def returnType(self):
            return self.getTypedRuleContext(OPLangParser.ReturnTypeContext,0)


        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LP(self):
            return self.getToken(OPLangParser.LP, 0)

        def RP(self):
            return self.getToken(OPLangParser.RP, 0)

        def blockStmt(self):
            return self.getTypedRuleContext(OPLangParser.BlockStmtContext,0)


        def STATIC(self):
            return self.getToken(OPLangParser.STATIC, 0)

        def paramList(self):
            return self.getTypedRuleContext(OPLangParser.ParamListContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_methodDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMethodDecl" ):
                listener.enterMethodDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMethodDecl" ):
                listener.exitMethodDecl(self)




    def methodDecl(self):

        localctx = OPLangParser.MethodDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_methodDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 167
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==4:
                self.state = 166
                self.match(OPLangParser.STATIC)


            self.state = 169
            self.returnType()
            self.state = 170
            self.match(OPLangParser.ID)
            self.state = 171
            self.match(OPLangParser.LP)
            self.state = 173
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 288230376151713664) != 0):
                self.state = 172
                self.paramList()


            self.state = 175
            self.match(OPLangParser.RP)
            self.state = 176
            self.blockStmt()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConstructorDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LP(self):
            return self.getToken(OPLangParser.LP, 0)

        def RP(self):
            return self.getToken(OPLangParser.RP, 0)

        def blockStmt(self):
            return self.getTypedRuleContext(OPLangParser.BlockStmtContext,0)


        def paramList(self):
            return self.getTypedRuleContext(OPLangParser.ParamListContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_constructorDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConstructorDecl" ):
                listener.enterConstructorDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConstructorDecl" ):
                listener.exitConstructorDecl(self)




    def constructorDecl(self):

        localctx = OPLangParser.ConstructorDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_constructorDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 178
            self.match(OPLangParser.ID)
            self.state = 179
            self.match(OPLangParser.LP)
            self.state = 181
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 288230376151713664) != 0):
                self.state = 180
                self.paramList()


            self.state = 183
            self.match(OPLangParser.RP)
            self.state = 184
            self.blockStmt()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DestructorDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def TILDE(self):
            return self.getToken(OPLangParser.TILDE, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def LP(self):
            return self.getToken(OPLangParser.LP, 0)

        def RP(self):
            return self.getToken(OPLangParser.RP, 0)

        def blockStmt(self):
            return self.getTypedRuleContext(OPLangParser.BlockStmtContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_destructorDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDestructorDecl" ):
                listener.enterDestructorDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDestructorDecl" ):
                listener.exitDestructorDecl(self)




    def destructorDecl(self):

        localctx = OPLangParser.DestructorDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_destructorDecl)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 186
            self.match(OPLangParser.TILDE)
            self.state = 187
            self.match(OPLangParser.ID)
            self.state = 188
            self.match(OPLangParser.LP)
            self.state = 189
            self.match(OPLangParser.RP)
            self.state = 190
            self.blockStmt()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReturnTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def varType(self):
            return self.getTypedRuleContext(OPLangParser.VarTypeContext,0)


        def AMPERSAND(self):
            return self.getToken(OPLangParser.AMPERSAND, 0)

        def VOID(self):
            return self.getToken(OPLangParser.VOID, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_returnType

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReturnType" ):
                listener.enterReturnType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReturnType" ):
                listener.exitReturnType(self)




    def returnType(self):

        localctx = OPLangParser.ReturnTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_returnType)
        self._la = 0 # Token type
        try:
            self.state = 197
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7, 8, 9, 10, 58]:
                self.enterOuterAlt(localctx, 1)
                self.state = 192
                self.varType()
                self.state = 194
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==43:
                    self.state = 193
                    self.match(OPLangParser.AMPERSAND)


                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 2)
                self.state = 196
                self.match(OPLangParser.VOID)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VarTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INT(self):
            return self.getToken(OPLangParser.INT, 0)

        def FLOAT(self):
            return self.getToken(OPLangParser.FLOAT, 0)

        def BOOLEAN(self):
            return self.getToken(OPLangParser.BOOLEAN, 0)

        def STRING(self):
            return self.getToken(OPLangParser.STRING, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def arrayType(self):
            return self.getTypedRuleContext(OPLangParser.ArrayTypeContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_varType

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarType" ):
                listener.enterVarType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarType" ):
                listener.exitVarType(self)




    def varType(self):

        localctx = OPLangParser.VarTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_varType)
        try:
            self.state = 205
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,19,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 199
                self.match(OPLangParser.INT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 200
                self.match(OPLangParser.FLOAT)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 201
                self.match(OPLangParser.BOOLEAN)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 202
                self.match(OPLangParser.STRING)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 203
                self.match(OPLangParser.ID)
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 204
                self.arrayType()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LSB(self):
            return self.getToken(OPLangParser.LSB, 0)

        def INTLIT(self):
            return self.getToken(OPLangParser.INTLIT, 0)

        def RSB(self):
            return self.getToken(OPLangParser.RSB, 0)

        def INT(self):
            return self.getToken(OPLangParser.INT, 0)

        def FLOAT(self):
            return self.getToken(OPLangParser.FLOAT, 0)

        def BOOLEAN(self):
            return self.getToken(OPLangParser.BOOLEAN, 0)

        def STRING(self):
            return self.getToken(OPLangParser.STRING, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_arrayType

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArrayType" ):
                listener.enterArrayType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArrayType" ):
                listener.exitArrayType(self)




    def arrayType(self):

        localctx = OPLangParser.ArrayTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_arrayType)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 207
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 288230376151713664) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 208
            self.match(OPLangParser.LSB)
            self.state = 209
            self.match(OPLangParser.INTLIT)
            self.state = 210
            self.match(OPLangParser.RSB)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def param(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ParamContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ParamContext,i)


        def SEMICOLON(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.SEMICOLON)
            else:
                return self.getToken(OPLangParser.SEMICOLON, i)

        def getRuleIndex(self):
            return OPLangParser.RULE_paramList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParamList" ):
                listener.enterParamList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParamList" ):
                listener.exitParamList(self)




    def paramList(self):

        localctx = OPLangParser.ParamListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_paramList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 212
            self.param()
            self.state = 217
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==51:
                self.state = 213
                self.match(OPLangParser.SEMICOLON)
                self.state = 214
                self.param()
                self.state = 219
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParamContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def varType(self):
            return self.getTypedRuleContext(OPLangParser.VarTypeContext,0)


        def idList(self):
            return self.getTypedRuleContext(OPLangParser.IdListContext,0)


        def AMPERSAND(self):
            return self.getToken(OPLangParser.AMPERSAND, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_param

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParam" ):
                listener.enterParam(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParam" ):
                listener.exitParam(self)




    def param(self):

        localctx = OPLangParser.ParamContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_param)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 220
            self.varType()
            self.state = 222
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==43:
                self.state = 221
                self.match(OPLangParser.AMPERSAND)


            self.state = 224
            self.idList()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.ID)
            else:
                return self.getToken(OPLangParser.ID, i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.COMMA)
            else:
                return self.getToken(OPLangParser.COMMA, i)

        def getRuleIndex(self):
            return OPLangParser.RULE_idList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdList" ):
                listener.enterIdList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdList" ):
                listener.exitIdList(self)




    def idList(self):

        localctx = OPLangParser.IdListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_idList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 226
            self.match(OPLangParser.ID)
            self.state = 231
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==54:
                self.state = 227
                self.match(OPLangParser.COMMA)
                self.state = 228
                self.match(OPLangParser.ID)
                self.state = 233
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LB(self):
            return self.getToken(OPLangParser.LB, 0)

        def RB(self):
            return self.getToken(OPLangParser.RB, 0)

        def varDecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.VarDeclContext)
            else:
                return self.getTypedRuleContext(OPLangParser.VarDeclContext,i)


        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.StmtContext)
            else:
                return self.getTypedRuleContext(OPLangParser.StmtContext,i)


        def getRuleIndex(self):
            return OPLangParser.RULE_blockStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBlockStmt" ):
                listener.enterBlockStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBlockStmt" ):
                listener.exitBlockStmt(self)




    def blockStmt(self):

        localctx = OPLangParser.BlockStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_blockStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 234
            self.match(OPLangParser.LB)
            self.state = 239
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 540607877161439138) != 0):
                self.state = 237
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,23,self._ctx)
                if la_ == 1:
                    self.state = 235
                    self.varDecl()
                    pass

                elif la_ == 2:
                    self.state = 236
                    self.stmt()
                    pass


                self.state = 241
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 242
            self.match(OPLangParser.RB)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VarDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def varType(self):
            return self.getTypedRuleContext(OPLangParser.VarTypeContext,0)


        def AMPERSAND(self):
            return self.getToken(OPLangParser.AMPERSAND, 0)

        def refInitMust(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.RefInitMustContext)
            else:
                return self.getTypedRuleContext(OPLangParser.RefInitMustContext,i)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def FINAL(self):
            return self.getToken(OPLangParser.FINAL, 0)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.COMMA)
            else:
                return self.getToken(OPLangParser.COMMA, i)

        def varInit(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.VarInitContext)
            else:
                return self.getTypedRuleContext(OPLangParser.VarInitContext,i)


        def getRuleIndex(self):
            return OPLangParser.RULE_varDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarDecl" ):
                listener.enterVarDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarDecl" ):
                listener.exitVarDecl(self)




    def varDecl(self):

        localctx = OPLangParser.VarDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_varDecl)
        self._la = 0 # Token type
        try:
            self.state = 273
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,29,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 245
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==5:
                    self.state = 244
                    self.match(OPLangParser.FINAL)


                self.state = 247
                self.varType()
                self.state = 248
                self.match(OPLangParser.AMPERSAND)
                self.state = 249
                self.refInitMust()
                self.state = 254
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==54:
                    self.state = 250
                    self.match(OPLangParser.COMMA)
                    self.state = 251
                    self.refInitMust()
                    self.state = 256
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 257
                self.match(OPLangParser.SEMICOLON)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 260
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==5:
                    self.state = 259
                    self.match(OPLangParser.FINAL)


                self.state = 262
                self.varType()
                self.state = 263
                self.varInit()
                self.state = 268
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==54:
                    self.state = 264
                    self.match(OPLangParser.COMMA)
                    self.state = 265
                    self.varInit()
                    self.state = 270
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 271
                self.match(OPLangParser.SEMICOLON)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VarInitContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def ASSIGN(self):
            return self.getToken(OPLangParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(OPLangParser.ExprContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_varInit

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarInit" ):
                listener.enterVarInit(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarInit" ):
                listener.exitVarInit(self)




    def varInit(self):

        localctx = OPLangParser.VarInitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_varInit)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 275
            self.match(OPLangParser.ID)
            self.state = 278
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==42:
                self.state = 276
                self.match(OPLangParser.ASSIGN)
                self.state = 277
                self.expr()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def assignStmt(self):
            return self.getTypedRuleContext(OPLangParser.AssignStmtContext,0)


        def ifStmt(self):
            return self.getTypedRuleContext(OPLangParser.IfStmtContext,0)


        def forStmt(self):
            return self.getTypedRuleContext(OPLangParser.ForStmtContext,0)


        def breakStmt(self):
            return self.getTypedRuleContext(OPLangParser.BreakStmtContext,0)


        def continueStmt(self):
            return self.getTypedRuleContext(OPLangParser.ContinueStmtContext,0)


        def returnStmt(self):
            return self.getTypedRuleContext(OPLangParser.ReturnStmtContext,0)


        def methodInvokeStmt(self):
            return self.getTypedRuleContext(OPLangParser.MethodInvokeStmtContext,0)


        def blockStmt(self):
            return self.getTypedRuleContext(OPLangParser.BlockStmtContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_stmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStmt" ):
                listener.enterStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStmt" ):
                listener.exitStmt(self)




    def stmt(self):

        localctx = OPLangParser.StmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_stmt)
        try:
            self.state = 288
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,31,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 280
                self.assignStmt()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 281
                self.ifStmt()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 282
                self.forStmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 283
                self.breakStmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 284
                self.continueStmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 285
                self.returnStmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 286
                self.methodInvokeStmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 287
                self.blockStmt()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def lhs(self):
            return self.getTypedRuleContext(OPLangParser.LhsContext,0)


        def ASSIGN(self):
            return self.getToken(OPLangParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(OPLangParser.ExprContext,0)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_assignStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAssignStmt" ):
                listener.enterAssignStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAssignStmt" ):
                listener.exitAssignStmt(self)




    def assignStmt(self):

        localctx = OPLangParser.AssignStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_assignStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 290
            self.lhs()
            self.state = 291
            self.match(OPLangParser.ASSIGN)
            self.state = 292
            self.expr()
            self.state = 293
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LhsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def postfixExpr(self):
            return self.getTypedRuleContext(OPLangParser.PostfixExprContext,0)


        def DOT(self):
            return self.getToken(OPLangParser.DOT, 0)

        def LSB(self):
            return self.getToken(OPLangParser.LSB, 0)

        def expr(self):
            return self.getTypedRuleContext(OPLangParser.ExprContext,0)


        def RSB(self):
            return self.getToken(OPLangParser.RSB, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_lhs

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLhs" ):
                listener.enterLhs(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLhs" ):
                listener.exitLhs(self)




    def lhs(self):

        localctx = OPLangParser.LhsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_lhs)
        try:
            self.state = 305
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,32,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 295
                self.match(OPLangParser.ID)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 296
                self.postfixExpr()
                self.state = 297
                self.match(OPLangParser.DOT)
                self.state = 298
                self.match(OPLangParser.ID)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 300
                self.postfixExpr()
                self.state = 301
                self.match(OPLangParser.LSB)
                self.state = 302
                self.expr()
                self.state = 303
                self.match(OPLangParser.RSB)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(OPLangParser.IF, 0)

        def expr(self):
            return self.getTypedRuleContext(OPLangParser.ExprContext,0)


        def THEN(self):
            return self.getToken(OPLangParser.THEN, 0)

        def stmt(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.StmtContext)
            else:
                return self.getTypedRuleContext(OPLangParser.StmtContext,i)


        def ELSE(self):
            return self.getToken(OPLangParser.ELSE, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_ifStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfStmt" ):
                listener.enterIfStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfStmt" ):
                listener.exitIfStmt(self)




    def ifStmt(self):

        localctx = OPLangParser.IfStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_ifStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 307
            self.match(OPLangParser.IF)
            self.state = 308
            self.expr()
            self.state = 309
            self.match(OPLangParser.THEN)
            self.state = 310
            self.stmt()
            self.state = 313
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,33,self._ctx)
            if la_ == 1:
                self.state = 311
                self.match(OPLangParser.ELSE)
                self.state = 312
                self.stmt()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FOR(self):
            return self.getToken(OPLangParser.FOR, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def ASSIGN(self):
            return self.getToken(OPLangParser.ASSIGN, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ExprContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ExprContext,i)


        def DO(self):
            return self.getToken(OPLangParser.DO, 0)

        def stmt(self):
            return self.getTypedRuleContext(OPLangParser.StmtContext,0)


        def TO(self):
            return self.getToken(OPLangParser.TO, 0)

        def DOWNTO(self):
            return self.getToken(OPLangParser.DOWNTO, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_forStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterForStmt" ):
                listener.enterForStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitForStmt" ):
                listener.exitForStmt(self)




    def forStmt(self):

        localctx = OPLangParser.ForStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_forStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 315
            self.match(OPLangParser.FOR)
            self.state = 316
            self.match(OPLangParser.ID)
            self.state = 317
            self.match(OPLangParser.ASSIGN)
            self.state = 318
            self.expr()
            self.state = 319
            _la = self._input.LA(1)
            if not(_la==15 or _la==16):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 320
            self.expr()
            self.state = 321
            self.match(OPLangParser.DO)
            self.state = 322
            self.stmt()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BreakStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def BREAK(self):
            return self.getToken(OPLangParser.BREAK, 0)

        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_breakStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBreakStmt" ):
                listener.enterBreakStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBreakStmt" ):
                listener.exitBreakStmt(self)




    def breakStmt(self):

        localctx = OPLangParser.BreakStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_breakStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 324
            self.match(OPLangParser.BREAK)
            self.state = 325
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ContinueStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CONTINUE(self):
            return self.getToken(OPLangParser.CONTINUE, 0)

        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_continueStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterContinueStmt" ):
                listener.enterContinueStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitContinueStmt" ):
                listener.exitContinueStmt(self)




    def continueStmt(self):

        localctx = OPLangParser.ContinueStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_continueStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 327
            self.match(OPLangParser.CONTINUE)
            self.state = 328
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReturnStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETURN(self):
            return self.getToken(OPLangParser.RETURN, 0)

        def expr(self):
            return self.getTypedRuleContext(OPLangParser.ExprContext,0)


        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_returnStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReturnStmt" ):
                listener.enterReturnStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReturnStmt" ):
                listener.exitReturnStmt(self)




    def returnStmt(self):

        localctx = OPLangParser.ReturnStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_returnStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 330
            self.match(OPLangParser.RETURN)
            self.state = 331
            self.expr()
            self.state = 332
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MethodInvokeStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primary(self):
            return self.getTypedRuleContext(OPLangParser.PrimaryContext,0)


        def DOT(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.DOT)
            else:
                return self.getToken(OPLangParser.DOT, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.ID)
            else:
                return self.getToken(OPLangParser.ID, i)

        def LP(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.LP)
            else:
                return self.getToken(OPLangParser.LP, i)

        def RP(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.RP)
            else:
                return self.getToken(OPLangParser.RP, i)

        def SEMICOLON(self):
            return self.getToken(OPLangParser.SEMICOLON, 0)

        def LSB(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.LSB)
            else:
                return self.getToken(OPLangParser.LSB, i)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ExprContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ExprContext,i)


        def RSB(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.RSB)
            else:
                return self.getToken(OPLangParser.RSB, i)

        def argList(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ArgListContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ArgListContext,i)


        def getRuleIndex(self):
            return OPLangParser.RULE_methodInvokeStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMethodInvokeStmt" ):
                listener.enterMethodInvokeStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMethodInvokeStmt" ):
                listener.exitMethodInvokeStmt(self)




    def methodInvokeStmt(self):

        localctx = OPLangParser.MethodInvokeStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_methodInvokeStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 334
            self.primary()
            self.state = 350
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,37,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 348
                    self._errHandler.sync(self)
                    token = self._input.LA(1)
                    if token in [49]:
                        self.state = 335
                        self.match(OPLangParser.LSB)
                        self.state = 336
                        self.expr()
                        self.state = 337
                        self.match(OPLangParser.RSB)
                        pass
                    elif token in [53]:
                        self.state = 339
                        self.match(OPLangParser.DOT)
                        self.state = 340
                        self.match(OPLangParser.ID)
                        self.state = 346
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        if _la==45:
                            self.state = 341
                            self.match(OPLangParser.LP)
                            self.state = 343
                            self._errHandler.sync(self)
                            _la = self._input.LA(1)
                            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 540608976872538114) != 0):
                                self.state = 342
                                self.argList()


                            self.state = 345
                            self.match(OPLangParser.RP)


                        pass
                    else:
                        raise NoViableAltException(self)
             
                self.state = 352
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,37,self._ctx)

            self.state = 353
            self.match(OPLangParser.DOT)
            self.state = 354
            self.match(OPLangParser.ID)
            self.state = 355
            self.match(OPLangParser.LP)
            self.state = 357
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 540608976872538114) != 0):
                self.state = 356
                self.argList()


            self.state = 359
            self.match(OPLangParser.RP)
            self.state = 375
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==49 or _la==53:
                self.state = 373
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [49]:
                    self.state = 360
                    self.match(OPLangParser.LSB)
                    self.state = 361
                    self.expr()
                    self.state = 362
                    self.match(OPLangParser.RSB)
                    pass
                elif token in [53]:
                    self.state = 364
                    self.match(OPLangParser.DOT)
                    self.state = 365
                    self.match(OPLangParser.ID)
                    self.state = 371
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==45:
                        self.state = 366
                        self.match(OPLangParser.LP)
                        self.state = 368
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)
                        if (((_la) & ~0x3f) == 0 and ((1 << _la) & 540608976872538114) != 0):
                            self.state = 367
                            self.argList()


                        self.state = 370
                        self.match(OPLangParser.RP)


                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 377
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 378
            self.match(OPLangParser.SEMICOLON)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def relExpr(self):
            return self.getTypedRuleContext(OPLangParser.RelExprContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)




    def expr(self):

        localctx = OPLangParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 380
            self.relExpr()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RelExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def eqExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.EqExprContext)
            else:
                return self.getTypedRuleContext(OPLangParser.EqExprContext,i)


        def LT(self):
            return self.getToken(OPLangParser.LT, 0)

        def LE(self):
            return self.getToken(OPLangParser.LE, 0)

        def GT(self):
            return self.getToken(OPLangParser.GT, 0)

        def GE(self):
            return self.getToken(OPLangParser.GE, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_relExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRelExpr" ):
                listener.enterRelExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRelExpr" ):
                listener.exitRelExpr(self)




    def relExpr(self):

        localctx = OPLangParser.RelExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_relExpr)
        self._la = 0 # Token type
        try:
            self.state = 387
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,43,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 382
                self.eqExpr()
                self.state = 383
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 257698037760) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 384
                self.eqExpr()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 386
                self.eqExpr()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EqExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def andOrExpr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.AndOrExprContext)
            else:
                return self.getTypedRuleContext(OPLangParser.AndOrExprContext,i)


        def EQ(self):
            return self.getToken(OPLangParser.EQ, 0)

        def NEQ(self):
            return self.getToken(OPLangParser.NEQ, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_eqExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEqExpr" ):
                listener.enterEqExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEqExpr" ):
                listener.exitEqExpr(self)




    def eqExpr(self):

        localctx = OPLangParser.EqExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_eqExpr)
        self._la = 0 # Token type
        try:
            self.state = 394
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,44,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 389
                self.andOrExpr(0)
                self.state = 390
                _la = self._input.LA(1)
                if not(_la==32 or _la==33):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 391
                self.andOrExpr(0)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 393
                self.andOrExpr(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AndOrExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def addExpr(self):
            return self.getTypedRuleContext(OPLangParser.AddExprContext,0)


        def andOrExpr(self):
            return self.getTypedRuleContext(OPLangParser.AndOrExprContext,0)


        def AND(self):
            return self.getToken(OPLangParser.AND, 0)

        def OR(self):
            return self.getToken(OPLangParser.OR, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_andOrExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAndOrExpr" ):
                listener.enterAndOrExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAndOrExpr" ):
                listener.exitAndOrExpr(self)



    def andOrExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OPLangParser.AndOrExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 60
        self.enterRecursionRule(localctx, 60, self.RULE_andOrExpr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 397
            self.addExpr(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 404
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,45,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = OPLangParser.AndOrExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_andOrExpr)
                    self.state = 399
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 400
                    _la = self._input.LA(1)
                    if not(_la==38 or _la==39):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 401
                    self.addExpr(0) 
                self.state = 406
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,45,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class AddExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def mulExpr(self):
            return self.getTypedRuleContext(OPLangParser.MulExprContext,0)


        def addExpr(self):
            return self.getTypedRuleContext(OPLangParser.AddExprContext,0)


        def ADD(self):
            return self.getToken(OPLangParser.ADD, 0)

        def SUB(self):
            return self.getToken(OPLangParser.SUB, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_addExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAddExpr" ):
                listener.enterAddExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAddExpr" ):
                listener.exitAddExpr(self)



    def addExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OPLangParser.AddExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 62
        self.enterRecursionRule(localctx, 62, self.RULE_addExpr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 408
            self.mulExpr(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 415
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,46,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = OPLangParser.AddExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_addExpr)
                    self.state = 410
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 411
                    _la = self._input.LA(1)
                    if not(_la==26 or _la==27):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 412
                    self.mulExpr(0) 
                self.state = 417
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,46,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class MulExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def concatExpr(self):
            return self.getTypedRuleContext(OPLangParser.ConcatExprContext,0)


        def mulExpr(self):
            return self.getTypedRuleContext(OPLangParser.MulExprContext,0)


        def MUL(self):
            return self.getToken(OPLangParser.MUL, 0)

        def DIV(self):
            return self.getToken(OPLangParser.DIV, 0)

        def INTDIV(self):
            return self.getToken(OPLangParser.INTDIV, 0)

        def MOD(self):
            return self.getToken(OPLangParser.MOD, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_mulExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMulExpr" ):
                listener.enterMulExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMulExpr" ):
                listener.exitMulExpr(self)



    def mulExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OPLangParser.MulExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 64
        self.enterRecursionRule(localctx, 64, self.RULE_mulExpr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 419
            self.concatExpr(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 426
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,47,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = OPLangParser.MulExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_mulExpr)
                    self.state = 421
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 422
                    _la = self._input.LA(1)
                    if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 4026531840) != 0)):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 423
                    self.concatExpr(0) 
                self.state = 428
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,47,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ConcatExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryNot(self):
            return self.getTypedRuleContext(OPLangParser.UnaryNotContext,0)


        def concatExpr(self):
            return self.getTypedRuleContext(OPLangParser.ConcatExprContext,0)


        def CONCAT(self):
            return self.getToken(OPLangParser.CONCAT, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_concatExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConcatExpr" ):
                listener.enterConcatExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConcatExpr" ):
                listener.exitConcatExpr(self)



    def concatExpr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = OPLangParser.ConcatExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 66
        self.enterRecursionRule(localctx, 66, self.RULE_concatExpr, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 430
            self.unaryNot()
            self._ctx.stop = self._input.LT(-1)
            self.state = 437
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,48,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = OPLangParser.ConcatExprContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_concatExpr)
                    self.state = 432
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 433
                    self.match(OPLangParser.CONCAT)
                    self.state = 434
                    self.unaryNot() 
                self.state = 439
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,48,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class UnaryNotContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NOT(self):
            return self.getToken(OPLangParser.NOT, 0)

        def unaryNot(self):
            return self.getTypedRuleContext(OPLangParser.UnaryNotContext,0)


        def unarySign(self):
            return self.getTypedRuleContext(OPLangParser.UnarySignContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_unaryNot

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnaryNot" ):
                listener.enterUnaryNot(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnaryNot" ):
                listener.exitUnaryNot(self)




    def unaryNot(self):

        localctx = OPLangParser.UnaryNotContext(self, self._ctx, self.state)
        self.enterRule(localctx, 68, self.RULE_unaryNot)
        try:
            self.state = 443
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [40]:
                self.enterOuterAlt(localctx, 1)
                self.state = 440
                self.match(OPLangParser.NOT)
                self.state = 441
                self.unaryNot()
                pass
            elif token in [1, 21, 22, 23, 26, 27, 45, 47, 55, 56, 57, 58]:
                self.enterOuterAlt(localctx, 2)
                self.state = 442
                self.unarySign()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnarySignContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unarySign(self):
            return self.getTypedRuleContext(OPLangParser.UnarySignContext,0)


        def ADD(self):
            return self.getToken(OPLangParser.ADD, 0)

        def SUB(self):
            return self.getToken(OPLangParser.SUB, 0)

        def postfixExpr(self):
            return self.getTypedRuleContext(OPLangParser.PostfixExprContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_unarySign

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnarySign" ):
                listener.enterUnarySign(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnarySign" ):
                listener.exitUnarySign(self)




    def unarySign(self):

        localctx = OPLangParser.UnarySignContext(self, self._ctx, self.state)
        self.enterRule(localctx, 70, self.RULE_unarySign)
        self._la = 0 # Token type
        try:
            self.state = 448
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [26, 27]:
                self.enterOuterAlt(localctx, 1)
                self.state = 445
                _la = self._input.LA(1)
                if not(_la==26 or _la==27):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 446
                self.unarySign()
                pass
            elif token in [1, 21, 22, 23, 45, 47, 55, 56, 57, 58]:
                self.enterOuterAlt(localctx, 2)
                self.state = 447
                self.postfixExpr()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PostfixExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primary(self):
            return self.getTypedRuleContext(OPLangParser.PrimaryContext,0)


        def LSB(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.LSB)
            else:
                return self.getToken(OPLangParser.LSB, i)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ExprContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ExprContext,i)


        def RSB(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.RSB)
            else:
                return self.getToken(OPLangParser.RSB, i)

        def DOT(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.DOT)
            else:
                return self.getToken(OPLangParser.DOT, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.ID)
            else:
                return self.getToken(OPLangParser.ID, i)

        def LP(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.LP)
            else:
                return self.getToken(OPLangParser.LP, i)

        def RP(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.RP)
            else:
                return self.getToken(OPLangParser.RP, i)

        def argList(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ArgListContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ArgListContext,i)


        def getRuleIndex(self):
            return OPLangParser.RULE_postfixExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPostfixExpr" ):
                listener.enterPostfixExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPostfixExpr" ):
                listener.exitPostfixExpr(self)




    def postfixExpr(self):

        localctx = OPLangParser.PostfixExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 72, self.RULE_postfixExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 450
            self.primary()
            self.state = 466
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,54,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 464
                    self._errHandler.sync(self)
                    token = self._input.LA(1)
                    if token in [49]:
                        self.state = 451
                        self.match(OPLangParser.LSB)
                        self.state = 452
                        self.expr()
                        self.state = 453
                        self.match(OPLangParser.RSB)
                        pass
                    elif token in [53]:
                        self.state = 455
                        self.match(OPLangParser.DOT)
                        self.state = 456
                        self.match(OPLangParser.ID)
                        self.state = 462
                        self._errHandler.sync(self)
                        la_ = self._interp.adaptivePredict(self._input,52,self._ctx)
                        if la_ == 1:
                            self.state = 457
                            self.match(OPLangParser.LP)
                            self.state = 459
                            self._errHandler.sync(self)
                            _la = self._input.LA(1)
                            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 540608976872538114) != 0):
                                self.state = 458
                                self.argList()


                            self.state = 461
                            self.match(OPLangParser.RP)


                        pass
                    else:
                        raise NoViableAltException(self)
             
                self.state = 468
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,54,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimaryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LP(self):
            return self.getToken(OPLangParser.LP, 0)

        def expr(self):
            return self.getTypedRuleContext(OPLangParser.ExprContext,0)


        def RP(self):
            return self.getToken(OPLangParser.RP, 0)

        def NEW(self):
            return self.getToken(OPLangParser.NEW, 0)

        def ID(self):
            return self.getToken(OPLangParser.ID, 0)

        def argList(self):
            return self.getTypedRuleContext(OPLangParser.ArgListContext,0)


        def THIS(self):
            return self.getToken(OPLangParser.THIS, 0)

        def literal(self):
            return self.getTypedRuleContext(OPLangParser.LiteralContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_primary

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrimary" ):
                listener.enterPrimary(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrimary" ):
                listener.exitPrimary(self)




    def primary(self):

        localctx = OPLangParser.PrimaryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 74, self.RULE_primary)
        self._la = 0 # Token type
        try:
            self.state = 483
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [45]:
                self.enterOuterAlt(localctx, 1)
                self.state = 469
                self.match(OPLangParser.LP)
                self.state = 470
                self.expr()
                self.state = 471
                self.match(OPLangParser.RP)
                pass
            elif token in [21]:
                self.enterOuterAlt(localctx, 2)
                self.state = 473
                self.match(OPLangParser.NEW)
                self.state = 474
                self.match(OPLangParser.ID)
                self.state = 475
                self.match(OPLangParser.LP)
                self.state = 477
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 540608976872538114) != 0):
                    self.state = 476
                    self.argList()


                self.state = 479
                self.match(OPLangParser.RP)
                pass
            elif token in [58]:
                self.enterOuterAlt(localctx, 3)
                self.state = 480
                self.match(OPLangParser.ID)
                pass
            elif token in [22]:
                self.enterOuterAlt(localctx, 4)
                self.state = 481
                self.match(OPLangParser.THIS)
                pass
            elif token in [1, 23, 47, 55, 56, 57]:
                self.enterOuterAlt(localctx, 5)
                self.state = 482
                self.literal()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.ExprContext)
            else:
                return self.getTypedRuleContext(OPLangParser.ExprContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.COMMA)
            else:
                return self.getToken(OPLangParser.COMMA, i)

        def getRuleIndex(self):
            return OPLangParser.RULE_argList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgList" ):
                listener.enterArgList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgList" ):
                listener.exitArgList(self)




    def argList(self):

        localctx = OPLangParser.ArgListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 76, self.RULE_argList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 485
            self.expr()
            self.state = 490
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==54:
                self.state = 486
                self.match(OPLangParser.COMMA)
                self.state = 487
                self.expr()
                self.state = 492
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LiteralNoArrayContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INTLIT(self):
            return self.getToken(OPLangParser.INTLIT, 0)

        def FLOATLIT(self):
            return self.getToken(OPLangParser.FLOATLIT, 0)

        def BOOLLIT(self):
            return self.getToken(OPLangParser.BOOLLIT, 0)

        def STRINGLIT(self):
            return self.getToken(OPLangParser.STRINGLIT, 0)

        def NIL(self):
            return self.getToken(OPLangParser.NIL, 0)

        def getRuleIndex(self):
            return OPLangParser.RULE_literalNoArray

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLiteralNoArray" ):
                listener.enterLiteralNoArray(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLiteralNoArray" ):
                listener.exitLiteralNoArray(self)




    def literalNoArray(self):

        localctx = OPLangParser.LiteralNoArrayContext(self, self._ctx, self.state)
        self.enterRule(localctx, 78, self.RULE_literalNoArray)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 493
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 252201579141136386) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayLitContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LB(self):
            return self.getToken(OPLangParser.LB, 0)

        def literalNoArray(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(OPLangParser.LiteralNoArrayContext)
            else:
                return self.getTypedRuleContext(OPLangParser.LiteralNoArrayContext,i)


        def RB(self):
            return self.getToken(OPLangParser.RB, 0)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(OPLangParser.COMMA)
            else:
                return self.getToken(OPLangParser.COMMA, i)

        def getRuleIndex(self):
            return OPLangParser.RULE_arrayLit

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArrayLit" ):
                listener.enterArrayLit(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArrayLit" ):
                listener.exitArrayLit(self)




    def arrayLit(self):

        localctx = OPLangParser.ArrayLitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 80, self.RULE_arrayLit)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 495
            self.match(OPLangParser.LB)
            self.state = 496
            self.literalNoArray()
            self.state = 501
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==54:
                self.state = 497
                self.match(OPLangParser.COMMA)
                self.state = 498
                self.literalNoArray()
                self.state = 503
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 504
            self.match(OPLangParser.RB)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def literalNoArray(self):
            return self.getTypedRuleContext(OPLangParser.LiteralNoArrayContext,0)


        def arrayLit(self):
            return self.getTypedRuleContext(OPLangParser.ArrayLitContext,0)


        def getRuleIndex(self):
            return OPLangParser.RULE_literal

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLiteral" ):
                listener.enterLiteral(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLiteral" ):
                listener.exitLiteral(self)




    def literal(self):

        localctx = OPLangParser.LiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 82, self.RULE_literal)
        try:
            self.state = 508
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 23, 55, 56, 57]:
                self.enterOuterAlt(localctx, 1)
                self.state = 506
                self.literalNoArray()
                pass
            elif token in [47]:
                self.enterOuterAlt(localctx, 2)
                self.state = 507
                self.arrayLit()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[30] = self.andOrExpr_sempred
        self._predicates[31] = self.addExpr_sempred
        self._predicates[32] = self.mulExpr_sempred
        self._predicates[33] = self.concatExpr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def andOrExpr_sempred(self, localctx:AndOrExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 2)
         

    def addExpr_sempred(self, localctx:AddExprContext, predIndex:int):
            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         

    def mulExpr_sempred(self, localctx:MulExprContext, predIndex:int):
            if predIndex == 2:
                return self.precpred(self._ctx, 2)
         

    def concatExpr_sempred(self, localctx:ConcatExprContext, predIndex:int):
            if predIndex == 3:
                return self.precpred(self._ctx, 2)
         




