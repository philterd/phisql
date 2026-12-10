# Generated from spec/v1.0/grammar/PhiSQL.g4 by ANTLR 4.13.2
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
        4,1,101,522,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,
        7,6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,
        13,2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,
        20,7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,
        26,2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,
        33,7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,2,38,7,38,2,39,7,
        39,2,40,7,40,2,41,7,41,2,42,7,42,2,43,7,43,1,0,1,0,1,0,5,0,92,8,
        0,10,0,12,0,95,9,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,3,1,110,8,1,1,2,1,2,1,2,1,2,3,2,116,8,2,1,3,1,3,1,3,1,3,1,
        3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,
        3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,3,3,151,8,3,1,
        3,1,3,1,3,1,3,3,3,157,8,3,1,4,1,4,1,4,5,4,162,8,4,10,4,12,4,165,
        9,4,1,5,1,5,1,5,1,5,1,6,1,6,1,7,1,7,1,7,3,7,176,8,7,1,8,1,8,1,8,
        1,8,1,9,1,9,1,9,1,9,5,9,186,8,9,10,9,12,9,189,9,9,3,9,191,8,9,1,
        9,1,9,1,10,1,10,1,10,1,10,1,10,1,11,1,11,1,11,1,11,3,11,204,8,11,
        1,11,1,11,3,11,208,8,11,1,11,3,11,211,8,11,1,12,1,12,1,12,1,12,5,
        12,217,8,12,10,12,12,12,220,9,12,1,13,1,13,1,13,1,13,3,13,226,8,
        13,1,14,1,14,1,14,1,14,1,14,3,14,233,8,14,1,14,1,14,3,14,237,8,14,
        1,14,3,14,240,8,14,1,15,1,15,1,15,1,15,1,15,1,15,1,15,3,15,249,8,
        15,1,15,1,15,3,15,253,8,15,1,15,1,15,1,15,1,15,3,15,259,8,15,1,15,
        3,15,262,8,15,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,3,16,272,8,
        16,3,16,274,8,16,1,16,3,16,277,8,16,1,16,1,16,1,16,3,16,282,8,16,
        1,17,1,17,1,17,1,17,1,17,1,17,1,17,1,17,1,17,3,17,293,8,17,1,18,
        1,18,1,18,1,18,1,18,1,18,1,18,1,19,1,19,1,19,1,19,3,19,306,8,19,
        1,19,1,19,3,19,310,8,19,1,19,1,19,3,19,314,8,19,1,19,1,19,1,19,1,
        19,3,19,320,8,19,1,19,3,19,323,8,19,1,20,1,20,1,20,1,20,3,20,329,
        8,20,1,20,1,20,1,20,1,20,3,20,335,8,20,1,20,1,20,1,20,3,20,340,8,
        20,1,20,1,20,1,20,1,20,1,20,3,20,347,8,20,1,20,3,20,350,8,20,1,20,
        3,20,353,8,20,3,20,355,8,20,1,21,1,21,1,21,1,22,1,22,1,22,1,23,1,
        23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,3,23,376,
        8,23,1,23,1,23,1,23,5,23,381,8,23,10,23,12,23,384,9,23,1,24,1,24,
        1,24,5,24,389,8,24,10,24,12,24,392,9,24,1,25,1,25,1,25,3,25,397,
        8,25,1,26,1,26,1,26,1,26,1,26,1,27,1,27,3,27,406,8,27,1,28,1,28,
        1,29,1,29,3,29,412,8,29,1,29,1,29,1,30,1,30,1,30,1,30,1,30,5,30,
        421,8,30,10,30,12,30,424,9,30,1,31,1,31,1,31,1,32,1,32,1,32,5,32,
        432,8,32,10,32,12,32,435,9,32,1,33,1,33,1,33,1,33,1,33,3,33,442,
        8,33,1,34,1,34,1,34,1,34,1,34,3,34,449,8,34,1,35,1,35,1,36,1,36,
        1,36,5,36,456,8,36,10,36,12,36,459,9,36,1,37,1,37,1,37,1,37,1,38,
        1,38,1,38,1,38,1,38,1,38,1,38,1,38,1,38,1,38,1,38,1,38,3,38,477,
        8,38,1,38,1,38,1,38,1,38,1,38,3,38,484,8,38,1,38,1,38,1,38,5,38,
        489,8,38,10,38,12,38,492,9,38,1,39,1,39,1,39,3,39,497,8,39,1,40,
        1,40,1,40,5,40,502,8,40,10,40,12,40,505,9,40,1,41,1,41,1,42,1,42,
        1,42,1,42,5,42,513,8,42,10,42,12,42,516,9,42,1,42,1,42,1,43,1,43,
        1,43,0,2,46,76,44,0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,
        34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,
        78,80,82,84,86,0,12,1,0,25,28,1,0,96,97,1,0,47,48,2,0,95,95,97,98,
        1,0,40,41,1,0,73,77,2,0,42,42,96,96,2,0,31,31,79,94,3,0,21,21,56,
        57,96,96,1,0,97,98,2,0,5,5,11,14,2,0,31,31,95,98,553,0,93,1,0,0,
        0,2,109,1,0,0,0,4,111,1,0,0,0,6,117,1,0,0,0,8,158,1,0,0,0,10,166,
        1,0,0,0,12,170,1,0,0,0,14,175,1,0,0,0,16,177,1,0,0,0,18,181,1,0,
        0,0,20,194,1,0,0,0,22,199,1,0,0,0,24,212,1,0,0,0,26,221,1,0,0,0,
        28,227,1,0,0,0,30,241,1,0,0,0,32,263,1,0,0,0,34,283,1,0,0,0,36,294,
        1,0,0,0,38,301,1,0,0,0,40,354,1,0,0,0,42,356,1,0,0,0,44,359,1,0,
        0,0,46,375,1,0,0,0,48,385,1,0,0,0,50,396,1,0,0,0,52,398,1,0,0,0,
        54,405,1,0,0,0,56,407,1,0,0,0,58,411,1,0,0,0,60,415,1,0,0,0,62,425,
        1,0,0,0,64,428,1,0,0,0,66,441,1,0,0,0,68,443,1,0,0,0,70,450,1,0,
        0,0,72,452,1,0,0,0,74,460,1,0,0,0,76,483,1,0,0,0,78,496,1,0,0,0,
        80,498,1,0,0,0,82,506,1,0,0,0,84,508,1,0,0,0,86,519,1,0,0,0,88,89,
        3,2,1,0,89,90,5,1,0,0,90,92,1,0,0,0,91,88,1,0,0,0,92,95,1,0,0,0,
        93,91,1,0,0,0,93,94,1,0,0,0,94,96,1,0,0,0,95,93,1,0,0,0,96,97,5,
        0,0,1,97,1,1,0,0,0,98,110,3,4,2,0,99,110,3,6,3,0,100,110,3,22,11,
        0,101,110,3,24,12,0,102,110,3,28,14,0,103,110,3,30,15,0,104,110,
        3,32,16,0,105,110,3,34,17,0,106,110,3,36,18,0,107,110,3,38,19,0,
        108,110,3,40,20,0,109,98,1,0,0,0,109,99,1,0,0,0,109,100,1,0,0,0,
        109,101,1,0,0,0,109,102,1,0,0,0,109,103,1,0,0,0,109,104,1,0,0,0,
        109,105,1,0,0,0,109,106,1,0,0,0,109,107,1,0,0,0,109,108,1,0,0,0,
        110,3,1,0,0,0,111,112,5,15,0,0,112,115,5,96,0,0,113,114,5,16,0,0,
        114,116,5,97,0,0,115,113,1,0,0,0,115,116,1,0,0,0,116,5,1,0,0,0,117,
        156,5,17,0,0,118,119,5,18,0,0,119,120,5,21,0,0,120,121,5,23,0,0,
        121,122,5,24,0,0,122,157,5,97,0,0,123,124,5,19,0,0,124,125,5,21,
        0,0,125,126,5,23,0,0,126,127,5,24,0,0,127,128,5,97,0,0,128,129,5,
        22,0,0,129,130,5,23,0,0,130,131,5,24,0,0,131,157,5,97,0,0,132,133,
        5,20,0,0,133,134,5,21,0,0,134,135,5,23,0,0,135,136,5,24,0,0,136,
        157,5,97,0,0,137,138,7,0,0,0,138,139,5,2,0,0,139,140,3,8,4,0,140,
        141,5,3,0,0,141,157,1,0,0,0,142,143,5,29,0,0,143,144,5,30,0,0,144,
        145,5,2,0,0,145,146,3,8,4,0,146,147,5,3,0,0,147,157,1,0,0,0,148,
        150,5,96,0,0,149,151,5,96,0,0,150,149,1,0,0,0,150,151,1,0,0,0,151,
        152,1,0,0,0,152,153,5,2,0,0,153,154,3,8,4,0,154,155,5,3,0,0,155,
        157,1,0,0,0,156,118,1,0,0,0,156,123,1,0,0,0,156,132,1,0,0,0,156,
        137,1,0,0,0,156,142,1,0,0,0,156,148,1,0,0,0,157,7,1,0,0,0,158,163,
        3,10,5,0,159,160,5,4,0,0,160,162,3,10,5,0,161,159,1,0,0,0,162,165,
        1,0,0,0,163,161,1,0,0,0,163,164,1,0,0,0,164,9,1,0,0,0,165,163,1,
        0,0,0,166,167,3,12,6,0,167,168,5,5,0,0,168,169,3,14,7,0,169,11,1,
        0,0,0,170,171,7,1,0,0,171,13,1,0,0,0,172,176,3,86,43,0,173,176,3,
        16,8,0,174,176,3,18,9,0,175,172,1,0,0,0,175,173,1,0,0,0,175,174,
        1,0,0,0,176,15,1,0,0,0,177,178,5,2,0,0,178,179,3,8,4,0,179,180,5,
        3,0,0,180,17,1,0,0,0,181,190,5,6,0,0,182,187,3,14,7,0,183,184,5,
        4,0,0,184,186,3,14,7,0,185,183,1,0,0,0,186,189,1,0,0,0,187,185,1,
        0,0,0,187,188,1,0,0,0,188,191,1,0,0,0,189,187,1,0,0,0,190,182,1,
        0,0,0,190,191,1,0,0,0,191,192,1,0,0,0,192,193,5,7,0,0,193,19,1,0,
        0,0,194,195,5,58,0,0,195,196,5,2,0,0,196,197,3,8,4,0,197,198,5,3,
        0,0,198,21,1,0,0,0,199,200,5,31,0,0,200,203,3,64,32,0,201,202,5,
        37,0,0,202,204,3,68,34,0,203,201,1,0,0,0,203,204,1,0,0,0,204,207,
        1,0,0,0,205,206,5,38,0,0,206,208,3,76,38,0,207,205,1,0,0,0,207,208,
        1,0,0,0,208,210,1,0,0,0,209,211,3,20,10,0,210,209,1,0,0,0,210,211,
        1,0,0,0,211,23,1,0,0,0,212,213,5,32,0,0,213,218,3,26,13,0,214,215,
        5,4,0,0,215,217,3,26,13,0,216,214,1,0,0,0,217,220,1,0,0,0,218,216,
        1,0,0,0,218,219,1,0,0,0,219,25,1,0,0,0,220,218,1,0,0,0,221,222,3,
        66,33,0,222,223,5,39,0,0,223,225,3,68,34,0,224,226,3,20,10,0,225,
        224,1,0,0,0,225,226,1,0,0,0,226,27,1,0,0,0,227,232,5,33,0,0,228,
        229,5,34,0,0,229,233,3,84,42,0,230,231,5,35,0,0,231,233,5,97,0,0,
        232,228,1,0,0,0,232,230,1,0,0,0,233,236,1,0,0,0,234,235,5,36,0,0,
        235,237,3,64,32,0,236,234,1,0,0,0,236,237,1,0,0,0,237,239,1,0,0,
        0,238,240,3,20,10,0,239,238,1,0,0,0,239,240,1,0,0,0,240,29,1,0,0,
        0,241,242,5,43,0,0,242,243,5,78,0,0,243,244,5,97,0,0,244,245,5,44,
        0,0,245,248,5,97,0,0,246,247,5,45,0,0,247,249,5,98,0,0,248,246,1,
        0,0,0,248,249,1,0,0,0,249,252,1,0,0,0,250,251,5,46,0,0,251,253,7,
        2,0,0,252,250,1,0,0,0,252,253,1,0,0,0,253,254,1,0,0,0,254,255,5,
        37,0,0,255,258,3,68,34,0,256,257,5,38,0,0,257,259,3,76,38,0,258,
        256,1,0,0,0,258,259,1,0,0,0,259,261,1,0,0,0,260,262,3,20,10,0,261,
        260,1,0,0,0,261,262,1,0,0,0,262,31,1,0,0,0,263,264,5,43,0,0,264,
        265,5,49,0,0,265,266,5,97,0,0,266,267,5,34,0,0,267,273,3,84,42,0,
        268,271,5,53,0,0,269,270,5,54,0,0,270,272,5,96,0,0,271,269,1,0,0,
        0,271,272,1,0,0,0,272,274,1,0,0,0,273,268,1,0,0,0,273,274,1,0,0,
        0,274,276,1,0,0,0,275,277,5,55,0,0,276,275,1,0,0,0,276,277,1,0,0,
        0,277,278,1,0,0,0,278,279,5,37,0,0,279,281,3,68,34,0,280,282,3,20,
        10,0,281,280,1,0,0,0,281,282,1,0,0,0,282,33,1,0,0,0,283,284,5,43,
        0,0,284,285,5,50,0,0,285,286,5,51,0,0,286,287,5,97,0,0,287,288,5,
        52,0,0,288,289,5,97,0,0,289,290,5,37,0,0,290,292,3,68,34,0,291,293,
        3,20,10,0,292,291,1,0,0,0,292,293,1,0,0,0,293,35,1,0,0,0,294,295,
        5,43,0,0,295,296,5,56,0,0,296,297,5,97,0,0,297,298,5,57,0,0,298,
        299,5,97,0,0,299,300,3,20,10,0,300,37,1,0,0,0,301,302,5,59,0,0,302,
        305,5,60,0,0,303,304,5,61,0,0,304,306,3,84,42,0,305,303,1,0,0,0,
        305,306,1,0,0,0,306,309,1,0,0,0,307,308,5,62,0,0,308,310,5,97,0,
        0,309,307,1,0,0,0,309,310,1,0,0,0,310,313,1,0,0,0,311,312,5,63,0,
        0,312,314,5,97,0,0,313,311,1,0,0,0,313,314,1,0,0,0,314,315,1,0,0,
        0,315,316,5,37,0,0,316,319,3,68,34,0,317,318,5,38,0,0,318,320,3,
        76,38,0,319,317,1,0,0,0,319,320,1,0,0,0,320,322,1,0,0,0,321,323,
        3,20,10,0,322,321,1,0,0,0,322,323,1,0,0,0,323,39,1,0,0,0,324,325,
        5,64,0,0,325,326,5,65,0,0,326,328,3,42,21,0,327,329,3,44,22,0,328,
        327,1,0,0,0,328,329,1,0,0,0,329,355,1,0,0,0,330,331,5,66,0,0,331,
        332,5,67,0,0,332,334,3,42,21,0,333,335,3,44,22,0,334,333,1,0,0,0,
        334,335,1,0,0,0,335,355,1,0,0,0,336,337,5,68,0,0,337,339,3,42,21,
        0,338,340,3,44,22,0,339,338,1,0,0,0,339,340,1,0,0,0,340,355,1,0,
        0,0,341,342,5,70,0,0,342,343,3,48,24,0,343,344,5,23,0,0,344,346,
        3,58,29,0,345,347,3,44,22,0,346,345,1,0,0,0,346,347,1,0,0,0,347,
        349,1,0,0,0,348,350,3,60,30,0,349,348,1,0,0,0,349,350,1,0,0,0,350,
        352,1,0,0,0,351,353,3,62,31,0,352,351,1,0,0,0,352,353,1,0,0,0,353,
        355,1,0,0,0,354,324,1,0,0,0,354,330,1,0,0,0,354,336,1,0,0,0,354,
        341,1,0,0,0,355,41,1,0,0,0,356,357,5,69,0,0,357,358,5,97,0,0,358,
        43,1,0,0,0,359,360,5,38,0,0,360,361,3,46,23,0,361,45,1,0,0,0,362,
        363,6,23,-1,0,363,364,3,56,28,0,364,365,5,69,0,0,365,366,3,84,42,
        0,366,376,1,0,0,0,367,368,3,56,28,0,368,369,3,82,41,0,369,370,7,
        3,0,0,370,376,1,0,0,0,371,372,5,2,0,0,372,373,3,46,23,0,373,374,
        5,3,0,0,374,376,1,0,0,0,375,362,1,0,0,0,375,367,1,0,0,0,375,371,
        1,0,0,0,376,382,1,0,0,0,377,378,10,1,0,0,378,379,7,4,0,0,379,381,
        3,46,23,2,380,377,1,0,0,0,381,384,1,0,0,0,382,380,1,0,0,0,382,383,
        1,0,0,0,383,47,1,0,0,0,384,382,1,0,0,0,385,390,3,50,25,0,386,387,
        5,4,0,0,387,389,3,50,25,0,388,386,1,0,0,0,389,392,1,0,0,0,390,388,
        1,0,0,0,390,391,1,0,0,0,391,49,1,0,0,0,392,390,1,0,0,0,393,397,5,
        8,0,0,394,397,3,52,26,0,395,397,3,56,28,0,396,393,1,0,0,0,396,394,
        1,0,0,0,396,395,1,0,0,0,397,51,1,0,0,0,398,399,7,5,0,0,399,400,5,
        2,0,0,400,401,3,54,27,0,401,402,5,3,0,0,402,53,1,0,0,0,403,406,5,
        8,0,0,404,406,3,56,28,0,405,403,1,0,0,0,405,404,1,0,0,0,406,55,1,
        0,0,0,407,408,7,6,0,0,408,57,1,0,0,0,409,410,5,96,0,0,410,412,5,
        9,0,0,411,409,1,0,0,0,411,412,1,0,0,0,412,413,1,0,0,0,413,414,5,
        96,0,0,414,59,1,0,0,0,415,416,5,45,0,0,416,417,5,71,0,0,417,422,
        3,56,28,0,418,419,5,4,0,0,419,421,3,56,28,0,420,418,1,0,0,0,421,
        424,1,0,0,0,422,420,1,0,0,0,422,423,1,0,0,0,423,61,1,0,0,0,424,422,
        1,0,0,0,425,426,5,72,0,0,426,427,5,98,0,0,427,63,1,0,0,0,428,433,
        3,66,33,0,429,430,5,4,0,0,430,432,3,66,33,0,431,429,1,0,0,0,432,
        435,1,0,0,0,433,431,1,0,0,0,433,434,1,0,0,0,434,65,1,0,0,0,435,433,
        1,0,0,0,436,442,5,96,0,0,437,438,5,78,0,0,438,439,5,2,0,0,439,440,
        5,97,0,0,440,442,5,3,0,0,441,436,1,0,0,0,441,437,1,0,0,0,442,67,
        1,0,0,0,443,448,3,70,35,0,444,445,5,2,0,0,445,446,3,72,36,0,446,
        447,5,3,0,0,447,449,1,0,0,0,448,444,1,0,0,0,448,449,1,0,0,0,449,
        69,1,0,0,0,450,451,7,7,0,0,451,71,1,0,0,0,452,457,3,74,37,0,453,
        454,5,4,0,0,454,456,3,74,37,0,455,453,1,0,0,0,456,459,1,0,0,0,457,
        455,1,0,0,0,457,458,1,0,0,0,458,73,1,0,0,0,459,457,1,0,0,0,460,461,
        7,8,0,0,461,462,5,5,0,0,462,463,3,14,7,0,463,75,1,0,0,0,464,465,
        6,38,-1,0,465,466,5,42,0,0,466,467,3,82,41,0,467,468,5,98,0,0,468,
        484,1,0,0,0,469,470,5,96,0,0,470,471,3,78,39,0,471,472,7,9,0,0,472,
        484,1,0,0,0,473,474,5,96,0,0,474,476,5,96,0,0,475,477,5,96,0,0,476,
        475,1,0,0,0,476,477,1,0,0,0,477,478,1,0,0,0,478,484,3,80,40,0,479,
        480,5,2,0,0,480,481,3,76,38,0,481,482,5,3,0,0,482,484,1,0,0,0,483,
        464,1,0,0,0,483,469,1,0,0,0,483,473,1,0,0,0,483,479,1,0,0,0,484,
        490,1,0,0,0,485,486,10,1,0,0,486,487,7,4,0,0,487,489,3,76,38,2,488,
        485,1,0,0,0,489,492,1,0,0,0,490,488,1,0,0,0,490,491,1,0,0,0,491,
        77,1,0,0,0,492,490,1,0,0,0,493,497,3,82,41,0,494,497,5,10,0,0,495,
        497,5,96,0,0,496,493,1,0,0,0,496,494,1,0,0,0,496,495,1,0,0,0,497,
        79,1,0,0,0,498,503,5,96,0,0,499,500,5,41,0,0,500,502,5,96,0,0,501,
        499,1,0,0,0,502,505,1,0,0,0,503,501,1,0,0,0,503,504,1,0,0,0,504,
        81,1,0,0,0,505,503,1,0,0,0,506,507,7,10,0,0,507,83,1,0,0,0,508,509,
        5,2,0,0,509,514,5,97,0,0,510,511,5,4,0,0,511,513,5,97,0,0,512,510,
        1,0,0,0,513,516,1,0,0,0,514,512,1,0,0,0,514,515,1,0,0,0,515,517,
        1,0,0,0,516,514,1,0,0,0,517,518,5,3,0,0,518,85,1,0,0,0,519,520,7,
        11,0,0,520,87,1,0,0,0,55,93,109,115,150,156,163,175,187,190,203,
        207,210,218,225,232,236,239,248,252,258,261,271,273,276,281,292,
        305,309,313,319,322,328,334,339,346,349,352,354,375,382,390,396,
        405,411,422,433,441,448,457,476,483,490,496,503,514
    ]

class PhiSQLParser ( Parser ):

    grammarFileName = "PhiSQL.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "';'", "'('", "')'", "','", "'='", "'['", 
                     "']'", "'*'", "'.'", "'!='", "'>'", "'>='", "'<'", 
                     "'<='", "'POLICY'", "'DESCRIPTION'", "'CONFIGURE'", 
                     "'CRYPTO'", "'FPE'", "'HMAC'", "'KEY'", "'TWEAK'", 
                     "'FROM'", "'ENV'", "'SPLITTING'", "'PDF'", "'POSTFILTERS'", 
                     "'ANALYSIS'", "'GRAPHICAL'", "'BOX'", "'REDACT'", "'DEIDENTIFY'", 
                     "'IGNORE'", "'TERMS'", "'PATTERN'", "'FOR'", "'WITH'", 
                     "'WHERE'", "'AS'", "'AND'", "'OR'", "'CONFIDENCE'", 
                     "'DEFINE'", "'MATCHING'", "'GROUP'", "'CASE'", "'SENSITIVE'", 
                     "'INSENSITIVE'", "'DICTIONARY'", "'SECTION'", "'START'", 
                     "'END'", "'FUZZY'", "'SENSITIVITY'", "'CAPITALIZED'", 
                     "'GENERATOR'", "'TYPE'", "'OPTIONS'", "'DETECT'", "'PHEYE'", 
                     "'LABELS'", "'ENDPOINT'", "'MODEL'", "'FIND'", "'PII'", 
                     "'DISCOVER'", "'ENTITIES'", "'SCAN'", "'IN'", "'SELECT'", 
                     "'BY'", "'LIMIT'", "'COUNT'", "'AVG'", "'SUM'", "'MIN'", 
                     "'MAX'", "'IDENTIFIER'", "'MASK'", "'ENCRYPT'", "'FPE_ENCRYPT'", 
                     "'HASH_SHA256'", "'HMAC_SHA256'", "'RANDOM_REPLACE'", 
                     "'STATIC_REPLACE'", "'LAST_4'", "'TRUNCATE_TO_YEAR'", 
                     "'TRUNCATE'", "'SHIFT'", "'RELATIVE'", "'ABBREVIATE'", 
                     "'MAP_REPLACE'", "'ZERO_LEADING'", "'SAFE_HARBOR'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "POLICY", "DESCRIPTION", 
                      "CONFIGURE", "CRYPTO", "FPE", "HMAC", "KEY", "TWEAK", 
                      "FROM", "ENV", "SPLITTING", "PDF", "POSTFILTERS", 
                      "ANALYSIS", "GRAPHICAL", "BOX", "REDACT", "DEIDENTIFY", 
                      "IGNORE", "TERMS", "PATTERN", "FOR", "WITH", "WHERE", 
                      "AS", "AND", "OR", "CONFIDENCE", "DEFINE", "MATCHING", 
                      "GROUP", "CASE", "SENSITIVE", "INSENSITIVE", "DICTIONARY", 
                      "SECTION", "START", "END", "FUZZY", "SENSITIVITY", 
                      "CAPITALIZED", "GENERATOR", "TYPE", "OPTIONS", "DETECT", 
                      "PHEYE", "LABELS", "ENDPOINT", "MODEL", "FIND", "PII", 
                      "DISCOVER", "ENTITIES", "SCAN", "IN", "SELECT", "BY", 
                      "LIMIT", "COUNT", "AVG", "SUM", "MIN", "MAX", "IDENTIFIER_KW", 
                      "MASK", "ENCRYPT", "FPE_ENCRYPT", "HASH_SHA256", "HMAC_SHA256", 
                      "RANDOM_REPLACE", "STATIC_REPLACE", "LAST_4", "TRUNCATE_TO_YEAR", 
                      "TRUNCATE", "SHIFT", "RELATIVE", "ABBREVIATE", "MAP_REPLACE", 
                      "ZERO_LEADING", "SAFE_HARBOR", "BOOLEAN_LITERAL", 
                      "ID", "STRING_LITERAL", "NUMERIC_LITERAL", "LINE_COMMENT", 
                      "BLOCK_COMMENT", "WS" ]

    RULE_document = 0
    RULE_statement = 1
    RULE_policyDecl = 2
    RULE_configureStmt = 3
    RULE_settingList = 4
    RULE_setting = 5
    RULE_settingKey = 6
    RULE_settingValue = 7
    RULE_objectValue = 8
    RULE_arrayValue = 9
    RULE_optionsClause = 10
    RULE_redactStmt = 11
    RULE_deidentifyStmt = 12
    RULE_entityAssignment = 13
    RULE_ignoreStmt = 14
    RULE_defineIdentifierStmt = 15
    RULE_defineDictionaryStmt = 16
    RULE_defineSectionStmt = 17
    RULE_defineGeneratorStmt = 18
    RULE_detectStmt = 19
    RULE_discoveryStmt = 20
    RULE_inClause = 21
    RULE_whereDiscovery = 22
    RULE_discoveryPredicate = 23
    RULE_projectionList = 24
    RULE_projection = 25
    RULE_aggregate = 26
    RULE_aggArg = 27
    RULE_columnRef = 28
    RULE_findingsRef = 29
    RULE_groupByClause = 30
    RULE_limitClause = 31
    RULE_entityList = 32
    RULE_entityType = 33
    RULE_strategyExpr = 34
    RULE_strategyName = 35
    RULE_strategyArgs = 36
    RULE_namedArg = 37
    RULE_predicate = 38
    RULE_fieldOp = 39
    RULE_conditionClass = 40
    RULE_compareOp = 41
    RULE_stringList = 42
    RULE_literal = 43

    ruleNames =  [ "document", "statement", "policyDecl", "configureStmt", 
                   "settingList", "setting", "settingKey", "settingValue", 
                   "objectValue", "arrayValue", "optionsClause", "redactStmt", 
                   "deidentifyStmt", "entityAssignment", "ignoreStmt", "defineIdentifierStmt", 
                   "defineDictionaryStmt", "defineSectionStmt", "defineGeneratorStmt", 
                   "detectStmt", "discoveryStmt", "inClause", "whereDiscovery", 
                   "discoveryPredicate", "projectionList", "projection", 
                   "aggregate", "aggArg", "columnRef", "findingsRef", "groupByClause", 
                   "limitClause", "entityList", "entityType", "strategyExpr", 
                   "strategyName", "strategyArgs", "namedArg", "predicate", 
                   "fieldOp", "conditionClass", "compareOp", "stringList", 
                   "literal" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    POLICY=15
    DESCRIPTION=16
    CONFIGURE=17
    CRYPTO=18
    FPE=19
    HMAC=20
    KEY=21
    TWEAK=22
    FROM=23
    ENV=24
    SPLITTING=25
    PDF=26
    POSTFILTERS=27
    ANALYSIS=28
    GRAPHICAL=29
    BOX=30
    REDACT=31
    DEIDENTIFY=32
    IGNORE=33
    TERMS=34
    PATTERN=35
    FOR=36
    WITH=37
    WHERE=38
    AS=39
    AND=40
    OR=41
    CONFIDENCE=42
    DEFINE=43
    MATCHING=44
    GROUP=45
    CASE=46
    SENSITIVE=47
    INSENSITIVE=48
    DICTIONARY=49
    SECTION=50
    START=51
    END=52
    FUZZY=53
    SENSITIVITY=54
    CAPITALIZED=55
    GENERATOR=56
    TYPE=57
    OPTIONS=58
    DETECT=59
    PHEYE=60
    LABELS=61
    ENDPOINT=62
    MODEL=63
    FIND=64
    PII=65
    DISCOVER=66
    ENTITIES=67
    SCAN=68
    IN=69
    SELECT=70
    BY=71
    LIMIT=72
    COUNT=73
    AVG=74
    SUM=75
    MIN=76
    MAX=77
    IDENTIFIER_KW=78
    MASK=79
    ENCRYPT=80
    FPE_ENCRYPT=81
    HASH_SHA256=82
    HMAC_SHA256=83
    RANDOM_REPLACE=84
    STATIC_REPLACE=85
    LAST_4=86
    TRUNCATE_TO_YEAR=87
    TRUNCATE=88
    SHIFT=89
    RELATIVE=90
    ABBREVIATE=91
    MAP_REPLACE=92
    ZERO_LEADING=93
    SAFE_HARBOR=94
    BOOLEAN_LITERAL=95
    ID=96
    STRING_LITERAL=97
    NUMERIC_LITERAL=98
    LINE_COMMENT=99
    BLOCK_COMMENT=100
    WS=101

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class DocumentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(PhiSQLParser.EOF, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.StatementContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.StatementContext,i)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_document

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDocument" ):
                listener.enterDocument(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDocument" ):
                listener.exitDocument(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDocument" ):
                return visitor.visitDocument(self)
            else:
                return visitor.visitChildren(self)




    def document(self):

        localctx = PhiSQLParser.DocumentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_document)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 93
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while ((((_la - 15)) & ~0x3f) == 0 and ((1 << (_la - 15)) & 47868338495750149) != 0):
                self.state = 88
                self.statement()
                self.state = 89
                self.match(PhiSQLParser.T__0)
                self.state = 95
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 96
            self.match(PhiSQLParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def policyDecl(self):
            return self.getTypedRuleContext(PhiSQLParser.PolicyDeclContext,0)


        def configureStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.ConfigureStmtContext,0)


        def redactStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.RedactStmtContext,0)


        def deidentifyStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.DeidentifyStmtContext,0)


        def ignoreStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.IgnoreStmtContext,0)


        def defineIdentifierStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.DefineIdentifierStmtContext,0)


        def defineDictionaryStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.DefineDictionaryStmtContext,0)


        def defineSectionStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.DefineSectionStmtContext,0)


        def defineGeneratorStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.DefineGeneratorStmtContext,0)


        def detectStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.DetectStmtContext,0)


        def discoveryStmt(self):
            return self.getTypedRuleContext(PhiSQLParser.DiscoveryStmtContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = PhiSQLParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 109
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 98
                self.policyDecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 99
                self.configureStmt()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 100
                self.redactStmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 101
                self.deidentifyStmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 102
                self.ignoreStmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 103
                self.defineIdentifierStmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 104
                self.defineDictionaryStmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 105
                self.defineSectionStmt()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 106
                self.defineGeneratorStmt()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 107
                self.detectStmt()
                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 108
                self.discoveryStmt()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PolicyDeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.policyName = None # Token
            self.description = None # Token

        def POLICY(self):
            return self.getToken(PhiSQLParser.POLICY, 0)

        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)

        def DESCRIPTION(self):
            return self.getToken(PhiSQLParser.DESCRIPTION, 0)

        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_policyDecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPolicyDecl" ):
                listener.enterPolicyDecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPolicyDecl" ):
                listener.exitPolicyDecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPolicyDecl" ):
                return visitor.visitPolicyDecl(self)
            else:
                return visitor.visitChildren(self)




    def policyDecl(self):

        localctx = PhiSQLParser.PolicyDeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_policyDecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 111
            self.match(PhiSQLParser.POLICY)
            self.state = 112
            localctx.policyName = self.match(PhiSQLParser.ID)
            self.state = 115
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==16:
                self.state = 113
                self.match(PhiSQLParser.DESCRIPTION)
                self.state = 114
                localctx.description = self.match(PhiSQLParser.STRING_LITERAL)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConfigureStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.cryptoKeyEnv = None # Token
            self.fpeKeyEnv = None # Token
            self.fpeTweakEnv = None # Token
            self.hmacKeyEnv = None # Token
            self.configBlock = None # Token
            self.blockName = None # Token
            self.subName = None # Token

        def CONFIGURE(self):
            return self.getToken(PhiSQLParser.CONFIGURE, 0)

        def CRYPTO(self):
            return self.getToken(PhiSQLParser.CRYPTO, 0)

        def KEY(self):
            return self.getToken(PhiSQLParser.KEY, 0)

        def FROM(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.FROM)
            else:
                return self.getToken(PhiSQLParser.FROM, i)

        def ENV(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.ENV)
            else:
                return self.getToken(PhiSQLParser.ENV, i)

        def FPE(self):
            return self.getToken(PhiSQLParser.FPE, 0)

        def TWEAK(self):
            return self.getToken(PhiSQLParser.TWEAK, 0)

        def HMAC(self):
            return self.getToken(PhiSQLParser.HMAC, 0)

        def settingList(self):
            return self.getTypedRuleContext(PhiSQLParser.SettingListContext,0)


        def GRAPHICAL(self):
            return self.getToken(PhiSQLParser.GRAPHICAL, 0)

        def BOX(self):
            return self.getToken(PhiSQLParser.BOX, 0)

        def STRING_LITERAL(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.STRING_LITERAL)
            else:
                return self.getToken(PhiSQLParser.STRING_LITERAL, i)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.ID)
            else:
                return self.getToken(PhiSQLParser.ID, i)

        def SPLITTING(self):
            return self.getToken(PhiSQLParser.SPLITTING, 0)

        def PDF(self):
            return self.getToken(PhiSQLParser.PDF, 0)

        def POSTFILTERS(self):
            return self.getToken(PhiSQLParser.POSTFILTERS, 0)

        def ANALYSIS(self):
            return self.getToken(PhiSQLParser.ANALYSIS, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_configureStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConfigureStmt" ):
                listener.enterConfigureStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConfigureStmt" ):
                listener.exitConfigureStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConfigureStmt" ):
                return visitor.visitConfigureStmt(self)
            else:
                return visitor.visitChildren(self)




    def configureStmt(self):

        localctx = PhiSQLParser.ConfigureStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_configureStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 117
            self.match(PhiSQLParser.CONFIGURE)
            self.state = 156
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [18]:
                self.state = 118
                self.match(PhiSQLParser.CRYPTO)
                self.state = 119
                self.match(PhiSQLParser.KEY)
                self.state = 120
                self.match(PhiSQLParser.FROM)
                self.state = 121
                self.match(PhiSQLParser.ENV)
                self.state = 122
                localctx.cryptoKeyEnv = self.match(PhiSQLParser.STRING_LITERAL)
                pass
            elif token in [19]:
                self.state = 123
                self.match(PhiSQLParser.FPE)
                self.state = 124
                self.match(PhiSQLParser.KEY)
                self.state = 125
                self.match(PhiSQLParser.FROM)
                self.state = 126
                self.match(PhiSQLParser.ENV)
                self.state = 127
                localctx.fpeKeyEnv = self.match(PhiSQLParser.STRING_LITERAL)
                self.state = 128
                self.match(PhiSQLParser.TWEAK)
                self.state = 129
                self.match(PhiSQLParser.FROM)
                self.state = 130
                self.match(PhiSQLParser.ENV)
                self.state = 131
                localctx.fpeTweakEnv = self.match(PhiSQLParser.STRING_LITERAL)
                pass
            elif token in [20]:
                self.state = 132
                self.match(PhiSQLParser.HMAC)
                self.state = 133
                self.match(PhiSQLParser.KEY)
                self.state = 134
                self.match(PhiSQLParser.FROM)
                self.state = 135
                self.match(PhiSQLParser.ENV)
                self.state = 136
                localctx.hmacKeyEnv = self.match(PhiSQLParser.STRING_LITERAL)
                pass
            elif token in [25, 26, 27, 28]:
                self.state = 137
                localctx.configBlock = self._input.LT(1)
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 503316480) != 0)):
                    localctx.configBlock = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 138
                self.match(PhiSQLParser.T__1)
                self.state = 139
                self.settingList()
                self.state = 140
                self.match(PhiSQLParser.T__2)
                pass
            elif token in [29]:
                self.state = 142
                self.match(PhiSQLParser.GRAPHICAL)
                self.state = 143
                self.match(PhiSQLParser.BOX)
                self.state = 144
                self.match(PhiSQLParser.T__1)
                self.state = 145
                self.settingList()
                self.state = 146
                self.match(PhiSQLParser.T__2)
                pass
            elif token in [96]:
                self.state = 148
                localctx.blockName = self.match(PhiSQLParser.ID)
                self.state = 150
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==96:
                    self.state = 149
                    localctx.subName = self.match(PhiSQLParser.ID)


                self.state = 152
                self.match(PhiSQLParser.T__1)
                self.state = 153
                self.settingList()
                self.state = 154
                self.match(PhiSQLParser.T__2)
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


    class SettingListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def setting(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.SettingContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.SettingContext,i)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_settingList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSettingList" ):
                listener.enterSettingList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSettingList" ):
                listener.exitSettingList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSettingList" ):
                return visitor.visitSettingList(self)
            else:
                return visitor.visitChildren(self)




    def settingList(self):

        localctx = PhiSQLParser.SettingListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_settingList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 158
            self.setting()
            self.state = 163
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 159
                self.match(PhiSQLParser.T__3)
                self.state = 160
                self.setting()
                self.state = 165
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SettingContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def settingKey(self):
            return self.getTypedRuleContext(PhiSQLParser.SettingKeyContext,0)


        def settingValue(self):
            return self.getTypedRuleContext(PhiSQLParser.SettingValueContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_setting

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSetting" ):
                listener.enterSetting(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSetting" ):
                listener.exitSetting(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSetting" ):
                return visitor.visitSetting(self)
            else:
                return visitor.visitChildren(self)




    def setting(self):

        localctx = PhiSQLParser.SettingContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_setting)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 166
            self.settingKey()
            self.state = 167
            self.match(PhiSQLParser.T__4)
            self.state = 168
            self.settingValue()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SettingKeyContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)

        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_settingKey

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSettingKey" ):
                listener.enterSettingKey(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSettingKey" ):
                listener.exitSettingKey(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSettingKey" ):
                return visitor.visitSettingKey(self)
            else:
                return visitor.visitChildren(self)




    def settingKey(self):

        localctx = PhiSQLParser.SettingKeyContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_settingKey)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 170
            _la = self._input.LA(1)
            if not(_la==96 or _la==97):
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


    class SettingValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def literal(self):
            return self.getTypedRuleContext(PhiSQLParser.LiteralContext,0)


        def objectValue(self):
            return self.getTypedRuleContext(PhiSQLParser.ObjectValueContext,0)


        def arrayValue(self):
            return self.getTypedRuleContext(PhiSQLParser.ArrayValueContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_settingValue

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSettingValue" ):
                listener.enterSettingValue(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSettingValue" ):
                listener.exitSettingValue(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSettingValue" ):
                return visitor.visitSettingValue(self)
            else:
                return visitor.visitChildren(self)




    def settingValue(self):

        localctx = PhiSQLParser.SettingValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_settingValue)
        try:
            self.state = 175
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [31, 95, 96, 97, 98]:
                self.enterOuterAlt(localctx, 1)
                self.state = 172
                self.literal()
                pass
            elif token in [2]:
                self.enterOuterAlt(localctx, 2)
                self.state = 173
                self.objectValue()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 3)
                self.state = 174
                self.arrayValue()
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


    class ObjectValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def settingList(self):
            return self.getTypedRuleContext(PhiSQLParser.SettingListContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_objectValue

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterObjectValue" ):
                listener.enterObjectValue(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitObjectValue" ):
                listener.exitObjectValue(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitObjectValue" ):
                return visitor.visitObjectValue(self)
            else:
                return visitor.visitChildren(self)




    def objectValue(self):

        localctx = PhiSQLParser.ObjectValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_objectValue)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 177
            self.match(PhiSQLParser.T__1)
            self.state = 178
            self.settingList()
            self.state = 179
            self.match(PhiSQLParser.T__2)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArrayValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def settingValue(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.SettingValueContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.SettingValueContext,i)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_arrayValue

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArrayValue" ):
                listener.enterArrayValue(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArrayValue" ):
                listener.exitArrayValue(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArrayValue" ):
                return visitor.visitArrayValue(self)
            else:
                return visitor.visitChildren(self)




    def arrayValue(self):

        localctx = PhiSQLParser.ArrayValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_arrayValue)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 181
            self.match(PhiSQLParser.T__5)
            self.state = 190
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 2147483716) != 0) or ((((_la - 95)) & ~0x3f) == 0 and ((1 << (_la - 95)) & 15) != 0):
                self.state = 182
                self.settingValue()
                self.state = 187
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==4:
                    self.state = 183
                    self.match(PhiSQLParser.T__3)
                    self.state = 184
                    self.settingValue()
                    self.state = 189
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 192
            self.match(PhiSQLParser.T__6)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OptionsClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OPTIONS(self):
            return self.getToken(PhiSQLParser.OPTIONS, 0)

        def settingList(self):
            return self.getTypedRuleContext(PhiSQLParser.SettingListContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_optionsClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOptionsClause" ):
                listener.enterOptionsClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOptionsClause" ):
                listener.exitOptionsClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOptionsClause" ):
                return visitor.visitOptionsClause(self)
            else:
                return visitor.visitChildren(self)




    def optionsClause(self):

        localctx = PhiSQLParser.OptionsClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_optionsClause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 194
            self.match(PhiSQLParser.OPTIONS)
            self.state = 195
            self.match(PhiSQLParser.T__1)
            self.state = 196
            self.settingList()
            self.state = 197
            self.match(PhiSQLParser.T__2)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RedactStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def REDACT(self):
            return self.getToken(PhiSQLParser.REDACT, 0)

        def entityList(self):
            return self.getTypedRuleContext(PhiSQLParser.EntityListContext,0)


        def WITH(self):
            return self.getToken(PhiSQLParser.WITH, 0)

        def strategyExpr(self):
            return self.getTypedRuleContext(PhiSQLParser.StrategyExprContext,0)


        def WHERE(self):
            return self.getToken(PhiSQLParser.WHERE, 0)

        def predicate(self):
            return self.getTypedRuleContext(PhiSQLParser.PredicateContext,0)


        def optionsClause(self):
            return self.getTypedRuleContext(PhiSQLParser.OptionsClauseContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_redactStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRedactStmt" ):
                listener.enterRedactStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRedactStmt" ):
                listener.exitRedactStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRedactStmt" ):
                return visitor.visitRedactStmt(self)
            else:
                return visitor.visitChildren(self)




    def redactStmt(self):

        localctx = PhiSQLParser.RedactStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_redactStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 199
            self.match(PhiSQLParser.REDACT)
            self.state = 200
            self.entityList()
            self.state = 203
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==37:
                self.state = 201
                self.match(PhiSQLParser.WITH)
                self.state = 202
                self.strategyExpr()


            self.state = 207
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==38:
                self.state = 205
                self.match(PhiSQLParser.WHERE)
                self.state = 206
                self.predicate(0)


            self.state = 210
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==58:
                self.state = 209
                self.optionsClause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeidentifyStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DEIDENTIFY(self):
            return self.getToken(PhiSQLParser.DEIDENTIFY, 0)

        def entityAssignment(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.EntityAssignmentContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.EntityAssignmentContext,i)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_deidentifyStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeidentifyStmt" ):
                listener.enterDeidentifyStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeidentifyStmt" ):
                listener.exitDeidentifyStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeidentifyStmt" ):
                return visitor.visitDeidentifyStmt(self)
            else:
                return visitor.visitChildren(self)




    def deidentifyStmt(self):

        localctx = PhiSQLParser.DeidentifyStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_deidentifyStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 212
            self.match(PhiSQLParser.DEIDENTIFY)
            self.state = 213
            self.entityAssignment()
            self.state = 218
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 214
                self.match(PhiSQLParser.T__3)
                self.state = 215
                self.entityAssignment()
                self.state = 220
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntityAssignmentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entityType(self):
            return self.getTypedRuleContext(PhiSQLParser.EntityTypeContext,0)


        def AS(self):
            return self.getToken(PhiSQLParser.AS, 0)

        def strategyExpr(self):
            return self.getTypedRuleContext(PhiSQLParser.StrategyExprContext,0)


        def optionsClause(self):
            return self.getTypedRuleContext(PhiSQLParser.OptionsClauseContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_entityAssignment

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEntityAssignment" ):
                listener.enterEntityAssignment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEntityAssignment" ):
                listener.exitEntityAssignment(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntityAssignment" ):
                return visitor.visitEntityAssignment(self)
            else:
                return visitor.visitChildren(self)




    def entityAssignment(self):

        localctx = PhiSQLParser.EntityAssignmentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_entityAssignment)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 221
            self.entityType()
            self.state = 222
            self.match(PhiSQLParser.AS)
            self.state = 223
            self.strategyExpr()
            self.state = 225
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==58:
                self.state = 224
                self.optionsClause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IgnoreStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IGNORE(self):
            return self.getToken(PhiSQLParser.IGNORE, 0)

        def TERMS(self):
            return self.getToken(PhiSQLParser.TERMS, 0)

        def stringList(self):
            return self.getTypedRuleContext(PhiSQLParser.StringListContext,0)


        def PATTERN(self):
            return self.getToken(PhiSQLParser.PATTERN, 0)

        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)

        def FOR(self):
            return self.getToken(PhiSQLParser.FOR, 0)

        def entityList(self):
            return self.getTypedRuleContext(PhiSQLParser.EntityListContext,0)


        def optionsClause(self):
            return self.getTypedRuleContext(PhiSQLParser.OptionsClauseContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_ignoreStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIgnoreStmt" ):
                listener.enterIgnoreStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIgnoreStmt" ):
                listener.exitIgnoreStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIgnoreStmt" ):
                return visitor.visitIgnoreStmt(self)
            else:
                return visitor.visitChildren(self)




    def ignoreStmt(self):

        localctx = PhiSQLParser.IgnoreStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_ignoreStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 227
            self.match(PhiSQLParser.IGNORE)
            self.state = 232
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [34]:
                self.state = 228
                self.match(PhiSQLParser.TERMS)
                self.state = 229
                self.stringList()
                pass
            elif token in [35]:
                self.state = 230
                self.match(PhiSQLParser.PATTERN)
                self.state = 231
                self.match(PhiSQLParser.STRING_LITERAL)
                pass
            else:
                raise NoViableAltException(self)

            self.state = 236
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==36:
                self.state = 234
                self.match(PhiSQLParser.FOR)
                self.state = 235
                self.entityList()


            self.state = 239
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==58:
                self.state = 238
                self.optionsClause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefineIdentifierStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.classification = None # Token
            self.pattern = None # Token
            self.groupNumber = None # Token
            self.sensitivity = None # Token

        def DEFINE(self):
            return self.getToken(PhiSQLParser.DEFINE, 0)

        def IDENTIFIER_KW(self):
            return self.getToken(PhiSQLParser.IDENTIFIER_KW, 0)

        def MATCHING(self):
            return self.getToken(PhiSQLParser.MATCHING, 0)

        def WITH(self):
            return self.getToken(PhiSQLParser.WITH, 0)

        def strategyExpr(self):
            return self.getTypedRuleContext(PhiSQLParser.StrategyExprContext,0)


        def STRING_LITERAL(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.STRING_LITERAL)
            else:
                return self.getToken(PhiSQLParser.STRING_LITERAL, i)

        def GROUP(self):
            return self.getToken(PhiSQLParser.GROUP, 0)

        def CASE(self):
            return self.getToken(PhiSQLParser.CASE, 0)

        def WHERE(self):
            return self.getToken(PhiSQLParser.WHERE, 0)

        def predicate(self):
            return self.getTypedRuleContext(PhiSQLParser.PredicateContext,0)


        def optionsClause(self):
            return self.getTypedRuleContext(PhiSQLParser.OptionsClauseContext,0)


        def NUMERIC_LITERAL(self):
            return self.getToken(PhiSQLParser.NUMERIC_LITERAL, 0)

        def SENSITIVE(self):
            return self.getToken(PhiSQLParser.SENSITIVE, 0)

        def INSENSITIVE(self):
            return self.getToken(PhiSQLParser.INSENSITIVE, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_defineIdentifierStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefineIdentifierStmt" ):
                listener.enterDefineIdentifierStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefineIdentifierStmt" ):
                listener.exitDefineIdentifierStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefineIdentifierStmt" ):
                return visitor.visitDefineIdentifierStmt(self)
            else:
                return visitor.visitChildren(self)




    def defineIdentifierStmt(self):

        localctx = PhiSQLParser.DefineIdentifierStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_defineIdentifierStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 241
            self.match(PhiSQLParser.DEFINE)
            self.state = 242
            self.match(PhiSQLParser.IDENTIFIER_KW)
            self.state = 243
            localctx.classification = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 244
            self.match(PhiSQLParser.MATCHING)
            self.state = 245
            localctx.pattern = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 248
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==45:
                self.state = 246
                self.match(PhiSQLParser.GROUP)
                self.state = 247
                localctx.groupNumber = self.match(PhiSQLParser.NUMERIC_LITERAL)


            self.state = 252
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==46:
                self.state = 250
                self.match(PhiSQLParser.CASE)
                self.state = 251
                localctx.sensitivity = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==47 or _la==48):
                    localctx.sensitivity = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


            self.state = 254
            self.match(PhiSQLParser.WITH)
            self.state = 255
            self.strategyExpr()
            self.state = 258
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==38:
                self.state = 256
                self.match(PhiSQLParser.WHERE)
                self.state = 257
                self.predicate(0)


            self.state = 261
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==58:
                self.state = 260
                self.optionsClause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefineDictionaryStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.classification = None # Token
            self.sensitivity = None # Token
            self.capitalized = None # Token

        def DEFINE(self):
            return self.getToken(PhiSQLParser.DEFINE, 0)

        def DICTIONARY(self):
            return self.getToken(PhiSQLParser.DICTIONARY, 0)

        def TERMS(self):
            return self.getToken(PhiSQLParser.TERMS, 0)

        def stringList(self):
            return self.getTypedRuleContext(PhiSQLParser.StringListContext,0)


        def WITH(self):
            return self.getToken(PhiSQLParser.WITH, 0)

        def strategyExpr(self):
            return self.getTypedRuleContext(PhiSQLParser.StrategyExprContext,0)


        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)

        def FUZZY(self):
            return self.getToken(PhiSQLParser.FUZZY, 0)

        def optionsClause(self):
            return self.getTypedRuleContext(PhiSQLParser.OptionsClauseContext,0)


        def CAPITALIZED(self):
            return self.getToken(PhiSQLParser.CAPITALIZED, 0)

        def SENSITIVITY(self):
            return self.getToken(PhiSQLParser.SENSITIVITY, 0)

        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_defineDictionaryStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefineDictionaryStmt" ):
                listener.enterDefineDictionaryStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefineDictionaryStmt" ):
                listener.exitDefineDictionaryStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefineDictionaryStmt" ):
                return visitor.visitDefineDictionaryStmt(self)
            else:
                return visitor.visitChildren(self)




    def defineDictionaryStmt(self):

        localctx = PhiSQLParser.DefineDictionaryStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_defineDictionaryStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 263
            self.match(PhiSQLParser.DEFINE)
            self.state = 264
            self.match(PhiSQLParser.DICTIONARY)
            self.state = 265
            localctx.classification = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 266
            self.match(PhiSQLParser.TERMS)
            self.state = 267
            self.stringList()
            self.state = 273
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==53:
                self.state = 268
                self.match(PhiSQLParser.FUZZY)
                self.state = 271
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==54:
                    self.state = 269
                    self.match(PhiSQLParser.SENSITIVITY)
                    self.state = 270
                    localctx.sensitivity = self.match(PhiSQLParser.ID)




            self.state = 276
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==55:
                self.state = 275
                localctx.capitalized = self.match(PhiSQLParser.CAPITALIZED)


            self.state = 278
            self.match(PhiSQLParser.WITH)
            self.state = 279
            self.strategyExpr()
            self.state = 281
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==58:
                self.state = 280
                self.optionsClause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefineSectionStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.startPattern = None # Token
            self.endPattern = None # Token

        def DEFINE(self):
            return self.getToken(PhiSQLParser.DEFINE, 0)

        def SECTION(self):
            return self.getToken(PhiSQLParser.SECTION, 0)

        def START(self):
            return self.getToken(PhiSQLParser.START, 0)

        def END(self):
            return self.getToken(PhiSQLParser.END, 0)

        def WITH(self):
            return self.getToken(PhiSQLParser.WITH, 0)

        def strategyExpr(self):
            return self.getTypedRuleContext(PhiSQLParser.StrategyExprContext,0)


        def STRING_LITERAL(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.STRING_LITERAL)
            else:
                return self.getToken(PhiSQLParser.STRING_LITERAL, i)

        def optionsClause(self):
            return self.getTypedRuleContext(PhiSQLParser.OptionsClauseContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_defineSectionStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefineSectionStmt" ):
                listener.enterDefineSectionStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefineSectionStmt" ):
                listener.exitDefineSectionStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefineSectionStmt" ):
                return visitor.visitDefineSectionStmt(self)
            else:
                return visitor.visitChildren(self)




    def defineSectionStmt(self):

        localctx = PhiSQLParser.DefineSectionStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_defineSectionStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 283
            self.match(PhiSQLParser.DEFINE)
            self.state = 284
            self.match(PhiSQLParser.SECTION)
            self.state = 285
            self.match(PhiSQLParser.START)
            self.state = 286
            localctx.startPattern = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 287
            self.match(PhiSQLParser.END)
            self.state = 288
            localctx.endPattern = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 289
            self.match(PhiSQLParser.WITH)
            self.state = 290
            self.strategyExpr()
            self.state = 292
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==58:
                self.state = 291
                self.optionsClause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefineGeneratorStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.generatorName = None # Token
            self.generatorType = None # Token

        def DEFINE(self):
            return self.getToken(PhiSQLParser.DEFINE, 0)

        def GENERATOR(self):
            return self.getToken(PhiSQLParser.GENERATOR, 0)

        def TYPE(self):
            return self.getToken(PhiSQLParser.TYPE, 0)

        def optionsClause(self):
            return self.getTypedRuleContext(PhiSQLParser.OptionsClauseContext,0)


        def STRING_LITERAL(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.STRING_LITERAL)
            else:
                return self.getToken(PhiSQLParser.STRING_LITERAL, i)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_defineGeneratorStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefineGeneratorStmt" ):
                listener.enterDefineGeneratorStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefineGeneratorStmt" ):
                listener.exitDefineGeneratorStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefineGeneratorStmt" ):
                return visitor.visitDefineGeneratorStmt(self)
            else:
                return visitor.visitChildren(self)




    def defineGeneratorStmt(self):

        localctx = PhiSQLParser.DefineGeneratorStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_defineGeneratorStmt)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 294
            self.match(PhiSQLParser.DEFINE)
            self.state = 295
            self.match(PhiSQLParser.GENERATOR)
            self.state = 296
            localctx.generatorName = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 297
            self.match(PhiSQLParser.TYPE)
            self.state = 298
            localctx.generatorType = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 299
            self.optionsClause()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DetectStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.endpoint = None # Token
            self.model = None # Token

        def DETECT(self):
            return self.getToken(PhiSQLParser.DETECT, 0)

        def PHEYE(self):
            return self.getToken(PhiSQLParser.PHEYE, 0)

        def WITH(self):
            return self.getToken(PhiSQLParser.WITH, 0)

        def strategyExpr(self):
            return self.getTypedRuleContext(PhiSQLParser.StrategyExprContext,0)


        def LABELS(self):
            return self.getToken(PhiSQLParser.LABELS, 0)

        def stringList(self):
            return self.getTypedRuleContext(PhiSQLParser.StringListContext,0)


        def ENDPOINT(self):
            return self.getToken(PhiSQLParser.ENDPOINT, 0)

        def MODEL(self):
            return self.getToken(PhiSQLParser.MODEL, 0)

        def WHERE(self):
            return self.getToken(PhiSQLParser.WHERE, 0)

        def predicate(self):
            return self.getTypedRuleContext(PhiSQLParser.PredicateContext,0)


        def optionsClause(self):
            return self.getTypedRuleContext(PhiSQLParser.OptionsClauseContext,0)


        def STRING_LITERAL(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.STRING_LITERAL)
            else:
                return self.getToken(PhiSQLParser.STRING_LITERAL, i)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_detectStmt

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDetectStmt" ):
                listener.enterDetectStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDetectStmt" ):
                listener.exitDetectStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDetectStmt" ):
                return visitor.visitDetectStmt(self)
            else:
                return visitor.visitChildren(self)




    def detectStmt(self):

        localctx = PhiSQLParser.DetectStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_detectStmt)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 301
            self.match(PhiSQLParser.DETECT)
            self.state = 302
            self.match(PhiSQLParser.PHEYE)
            self.state = 305
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==61:
                self.state = 303
                self.match(PhiSQLParser.LABELS)
                self.state = 304
                self.stringList()


            self.state = 309
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==62:
                self.state = 307
                self.match(PhiSQLParser.ENDPOINT)
                self.state = 308
                localctx.endpoint = self.match(PhiSQLParser.STRING_LITERAL)


            self.state = 313
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==63:
                self.state = 311
                self.match(PhiSQLParser.MODEL)
                self.state = 312
                localctx.model = self.match(PhiSQLParser.STRING_LITERAL)


            self.state = 315
            self.match(PhiSQLParser.WITH)
            self.state = 316
            self.strategyExpr()
            self.state = 319
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==38:
                self.state = 317
                self.match(PhiSQLParser.WHERE)
                self.state = 318
                self.predicate(0)


            self.state = 322
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==58:
                self.state = 321
                self.optionsClause()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DiscoveryStmtContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PhiSQLParser.RULE_discoveryStmt

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class SelectFindingsStmtContext(DiscoveryStmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.DiscoveryStmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SELECT(self):
            return self.getToken(PhiSQLParser.SELECT, 0)
        def projectionList(self):
            return self.getTypedRuleContext(PhiSQLParser.ProjectionListContext,0)

        def FROM(self):
            return self.getToken(PhiSQLParser.FROM, 0)
        def findingsRef(self):
            return self.getTypedRuleContext(PhiSQLParser.FindingsRefContext,0)

        def whereDiscovery(self):
            return self.getTypedRuleContext(PhiSQLParser.WhereDiscoveryContext,0)

        def groupByClause(self):
            return self.getTypedRuleContext(PhiSQLParser.GroupByClauseContext,0)

        def limitClause(self):
            return self.getTypedRuleContext(PhiSQLParser.LimitClauseContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSelectFindingsStmt" ):
                listener.enterSelectFindingsStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSelectFindingsStmt" ):
                listener.exitSelectFindingsStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSelectFindingsStmt" ):
                return visitor.visitSelectFindingsStmt(self)
            else:
                return visitor.visitChildren(self)


    class FindPiiStmtContext(DiscoveryStmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.DiscoveryStmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FIND(self):
            return self.getToken(PhiSQLParser.FIND, 0)
        def PII(self):
            return self.getToken(PhiSQLParser.PII, 0)
        def inClause(self):
            return self.getTypedRuleContext(PhiSQLParser.InClauseContext,0)

        def whereDiscovery(self):
            return self.getTypedRuleContext(PhiSQLParser.WhereDiscoveryContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFindPiiStmt" ):
                listener.enterFindPiiStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFindPiiStmt" ):
                listener.exitFindPiiStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFindPiiStmt" ):
                return visitor.visitFindPiiStmt(self)
            else:
                return visitor.visitChildren(self)


    class DiscoverEntitiesStmtContext(DiscoveryStmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.DiscoveryStmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def DISCOVER(self):
            return self.getToken(PhiSQLParser.DISCOVER, 0)
        def ENTITIES(self):
            return self.getToken(PhiSQLParser.ENTITIES, 0)
        def inClause(self):
            return self.getTypedRuleContext(PhiSQLParser.InClauseContext,0)

        def whereDiscovery(self):
            return self.getTypedRuleContext(PhiSQLParser.WhereDiscoveryContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDiscoverEntitiesStmt" ):
                listener.enterDiscoverEntitiesStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDiscoverEntitiesStmt" ):
                listener.exitDiscoverEntitiesStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDiscoverEntitiesStmt" ):
                return visitor.visitDiscoverEntitiesStmt(self)
            else:
                return visitor.visitChildren(self)


    class ScanStmtContext(DiscoveryStmtContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.DiscoveryStmtContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SCAN(self):
            return self.getToken(PhiSQLParser.SCAN, 0)
        def inClause(self):
            return self.getTypedRuleContext(PhiSQLParser.InClauseContext,0)

        def whereDiscovery(self):
            return self.getTypedRuleContext(PhiSQLParser.WhereDiscoveryContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterScanStmt" ):
                listener.enterScanStmt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitScanStmt" ):
                listener.exitScanStmt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitScanStmt" ):
                return visitor.visitScanStmt(self)
            else:
                return visitor.visitChildren(self)



    def discoveryStmt(self):

        localctx = PhiSQLParser.DiscoveryStmtContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_discoveryStmt)
        self._la = 0 # Token type
        try:
            self.state = 354
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [64]:
                localctx = PhiSQLParser.FindPiiStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 324
                self.match(PhiSQLParser.FIND)
                self.state = 325
                self.match(PhiSQLParser.PII)
                self.state = 326
                self.inClause()
                self.state = 328
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==38:
                    self.state = 327
                    self.whereDiscovery()


                pass
            elif token in [66]:
                localctx = PhiSQLParser.DiscoverEntitiesStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 330
                self.match(PhiSQLParser.DISCOVER)
                self.state = 331
                self.match(PhiSQLParser.ENTITIES)
                self.state = 332
                self.inClause()
                self.state = 334
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==38:
                    self.state = 333
                    self.whereDiscovery()


                pass
            elif token in [68]:
                localctx = PhiSQLParser.ScanStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 336
                self.match(PhiSQLParser.SCAN)
                self.state = 337
                self.inClause()
                self.state = 339
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==38:
                    self.state = 338
                    self.whereDiscovery()


                pass
            elif token in [70]:
                localctx = PhiSQLParser.SelectFindingsStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 341
                self.match(PhiSQLParser.SELECT)
                self.state = 342
                self.projectionList()
                self.state = 343
                self.match(PhiSQLParser.FROM)
                self.state = 344
                self.findingsRef()
                self.state = 346
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==38:
                    self.state = 345
                    self.whereDiscovery()


                self.state = 349
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==45:
                    self.state = 348
                    self.groupByClause()


                self.state = 352
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==72:
                    self.state = 351
                    self.limitClause()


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


    class InClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.uri = None # Token

        def IN(self):
            return self.getToken(PhiSQLParser.IN, 0)

        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_inClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInClause" ):
                listener.enterInClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInClause" ):
                listener.exitInClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInClause" ):
                return visitor.visitInClause(self)
            else:
                return visitor.visitChildren(self)




    def inClause(self):

        localctx = PhiSQLParser.InClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_inClause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 356
            self.match(PhiSQLParser.IN)
            self.state = 357
            localctx.uri = self.match(PhiSQLParser.STRING_LITERAL)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhereDiscoveryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHERE(self):
            return self.getToken(PhiSQLParser.WHERE, 0)

        def discoveryPredicate(self):
            return self.getTypedRuleContext(PhiSQLParser.DiscoveryPredicateContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_whereDiscovery

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhereDiscovery" ):
                listener.enterWhereDiscovery(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhereDiscovery" ):
                listener.exitWhereDiscovery(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhereDiscovery" ):
                return visitor.visitWhereDiscovery(self)
            else:
                return visitor.visitChildren(self)




    def whereDiscovery(self):

        localctx = PhiSQLParser.WhereDiscoveryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_whereDiscovery)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 359
            self.match(PhiSQLParser.WHERE)
            self.state = 360
            self.discoveryPredicate(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DiscoveryPredicateContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PhiSQLParser.RULE_discoveryPredicate

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class ParenDiscoveryPredicateContext(DiscoveryPredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.DiscoveryPredicateContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def discoveryPredicate(self):
            return self.getTypedRuleContext(PhiSQLParser.DiscoveryPredicateContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParenDiscoveryPredicate" ):
                listener.enterParenDiscoveryPredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParenDiscoveryPredicate" ):
                listener.exitParenDiscoveryPredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenDiscoveryPredicate" ):
                return visitor.visitParenDiscoveryPredicate(self)
            else:
                return visitor.visitChildren(self)


    class InDiscoveryPredicateContext(DiscoveryPredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.DiscoveryPredicateContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def columnRef(self):
            return self.getTypedRuleContext(PhiSQLParser.ColumnRefContext,0)

        def IN(self):
            return self.getToken(PhiSQLParser.IN, 0)
        def stringList(self):
            return self.getTypedRuleContext(PhiSQLParser.StringListContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInDiscoveryPredicate" ):
                listener.enterInDiscoveryPredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInDiscoveryPredicate" ):
                listener.exitInDiscoveryPredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInDiscoveryPredicate" ):
                return visitor.visitInDiscoveryPredicate(self)
            else:
                return visitor.visitChildren(self)


    class CompareDiscoveryPredicateContext(DiscoveryPredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.DiscoveryPredicateContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def columnRef(self):
            return self.getTypedRuleContext(PhiSQLParser.ColumnRefContext,0)

        def compareOp(self):
            return self.getTypedRuleContext(PhiSQLParser.CompareOpContext,0)

        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)
        def NUMERIC_LITERAL(self):
            return self.getToken(PhiSQLParser.NUMERIC_LITERAL, 0)
        def BOOLEAN_LITERAL(self):
            return self.getToken(PhiSQLParser.BOOLEAN_LITERAL, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCompareDiscoveryPredicate" ):
                listener.enterCompareDiscoveryPredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCompareDiscoveryPredicate" ):
                listener.exitCompareDiscoveryPredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCompareDiscoveryPredicate" ):
                return visitor.visitCompareDiscoveryPredicate(self)
            else:
                return visitor.visitChildren(self)


    class LogicalDiscoveryPredicateContext(DiscoveryPredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.DiscoveryPredicateContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def discoveryPredicate(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.DiscoveryPredicateContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.DiscoveryPredicateContext,i)

        def AND(self):
            return self.getToken(PhiSQLParser.AND, 0)
        def OR(self):
            return self.getToken(PhiSQLParser.OR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLogicalDiscoveryPredicate" ):
                listener.enterLogicalDiscoveryPredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLogicalDiscoveryPredicate" ):
                listener.exitLogicalDiscoveryPredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogicalDiscoveryPredicate" ):
                return visitor.visitLogicalDiscoveryPredicate(self)
            else:
                return visitor.visitChildren(self)



    def discoveryPredicate(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PhiSQLParser.DiscoveryPredicateContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 46
        self.enterRecursionRule(localctx, 46, self.RULE_discoveryPredicate, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 375
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,38,self._ctx)
            if la_ == 1:
                localctx = PhiSQLParser.InDiscoveryPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 363
                self.columnRef()
                self.state = 364
                self.match(PhiSQLParser.IN)
                self.state = 365
                self.stringList()
                pass

            elif la_ == 2:
                localctx = PhiSQLParser.CompareDiscoveryPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 367
                self.columnRef()
                self.state = 368
                self.compareOp()
                self.state = 369
                _la = self._input.LA(1)
                if not(((((_la - 95)) & ~0x3f) == 0 and ((1 << (_la - 95)) & 13) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 3:
                localctx = PhiSQLParser.ParenDiscoveryPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 371
                self.match(PhiSQLParser.T__1)
                self.state = 372
                self.discoveryPredicate(0)
                self.state = 373
                self.match(PhiSQLParser.T__2)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 382
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,39,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = PhiSQLParser.LogicalDiscoveryPredicateContext(self, PhiSQLParser.DiscoveryPredicateContext(self, _parentctx, _parentState))
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_discoveryPredicate)
                    self.state = 377
                    if not self.precpred(self._ctx, 1):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                    self.state = 378
                    _la = self._input.LA(1)
                    if not(_la==40 or _la==41):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 379
                    self.discoveryPredicate(2) 
                self.state = 384
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,39,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ProjectionListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def projection(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.ProjectionContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.ProjectionContext,i)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_projectionList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProjectionList" ):
                listener.enterProjectionList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProjectionList" ):
                listener.exitProjectionList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProjectionList" ):
                return visitor.visitProjectionList(self)
            else:
                return visitor.visitChildren(self)




    def projectionList(self):

        localctx = PhiSQLParser.ProjectionListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_projectionList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 385
            self.projection()
            self.state = 390
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 386
                self.match(PhiSQLParser.T__3)
                self.state = 387
                self.projection()
                self.state = 392
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProjectionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PhiSQLParser.RULE_projection

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ColumnProjectionContext(ProjectionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.ProjectionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def columnRef(self):
            return self.getTypedRuleContext(PhiSQLParser.ColumnRefContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterColumnProjection" ):
                listener.enterColumnProjection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitColumnProjection" ):
                listener.exitColumnProjection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitColumnProjection" ):
                return visitor.visitColumnProjection(self)
            else:
                return visitor.visitChildren(self)


    class AggregateProjectionContext(ProjectionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.ProjectionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def aggregate(self):
            return self.getTypedRuleContext(PhiSQLParser.AggregateContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAggregateProjection" ):
                listener.enterAggregateProjection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAggregateProjection" ):
                listener.exitAggregateProjection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAggregateProjection" ):
                return visitor.visitAggregateProjection(self)
            else:
                return visitor.visitChildren(self)


    class StarProjectionContext(ProjectionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.ProjectionContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStarProjection" ):
                listener.enterStarProjection(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStarProjection" ):
                listener.exitStarProjection(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStarProjection" ):
                return visitor.visitStarProjection(self)
            else:
                return visitor.visitChildren(self)



    def projection(self):

        localctx = PhiSQLParser.ProjectionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_projection)
        try:
            self.state = 396
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [8]:
                localctx = PhiSQLParser.StarProjectionContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 393
                self.match(PhiSQLParser.T__7)
                pass
            elif token in [73, 74, 75, 76, 77]:
                localctx = PhiSQLParser.AggregateProjectionContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 394
                self.aggregate()
                pass
            elif token in [42, 96]:
                localctx = PhiSQLParser.ColumnProjectionContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 395
                self.columnRef()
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


    class AggregateContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.aggFn = None # Token

        def aggArg(self):
            return self.getTypedRuleContext(PhiSQLParser.AggArgContext,0)


        def COUNT(self):
            return self.getToken(PhiSQLParser.COUNT, 0)

        def AVG(self):
            return self.getToken(PhiSQLParser.AVG, 0)

        def SUM(self):
            return self.getToken(PhiSQLParser.SUM, 0)

        def MIN(self):
            return self.getToken(PhiSQLParser.MIN, 0)

        def MAX(self):
            return self.getToken(PhiSQLParser.MAX, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_aggregate

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAggregate" ):
                listener.enterAggregate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAggregate" ):
                listener.exitAggregate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAggregate" ):
                return visitor.visitAggregate(self)
            else:
                return visitor.visitChildren(self)




    def aggregate(self):

        localctx = PhiSQLParser.AggregateContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_aggregate)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 398
            localctx.aggFn = self._input.LT(1)
            _la = self._input.LA(1)
            if not(((((_la - 73)) & ~0x3f) == 0 and ((1 << (_la - 73)) & 31) != 0)):
                localctx.aggFn = self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 399
            self.match(PhiSQLParser.T__1)
            self.state = 400
            self.aggArg()
            self.state = 401
            self.match(PhiSQLParser.T__2)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AggArgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PhiSQLParser.RULE_aggArg

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class StarAggArgContext(AggArgContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.AggArgContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStarAggArg" ):
                listener.enterStarAggArg(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStarAggArg" ):
                listener.exitStarAggArg(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStarAggArg" ):
                return visitor.visitStarAggArg(self)
            else:
                return visitor.visitChildren(self)


    class ColumnAggArgContext(AggArgContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.AggArgContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def columnRef(self):
            return self.getTypedRuleContext(PhiSQLParser.ColumnRefContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterColumnAggArg" ):
                listener.enterColumnAggArg(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitColumnAggArg" ):
                listener.exitColumnAggArg(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitColumnAggArg" ):
                return visitor.visitColumnAggArg(self)
            else:
                return visitor.visitChildren(self)



    def aggArg(self):

        localctx = PhiSQLParser.AggArgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 54, self.RULE_aggArg)
        try:
            self.state = 405
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [8]:
                localctx = PhiSQLParser.StarAggArgContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 403
                self.match(PhiSQLParser.T__7)
                pass
            elif token in [42, 96]:
                localctx = PhiSQLParser.ColumnAggArgContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 404
                self.columnRef()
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


    class ColumnRefContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)

        def CONFIDENCE(self):
            return self.getToken(PhiSQLParser.CONFIDENCE, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_columnRef

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterColumnRef" ):
                listener.enterColumnRef(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitColumnRef" ):
                listener.exitColumnRef(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitColumnRef" ):
                return visitor.visitColumnRef(self)
            else:
                return visitor.visitChildren(self)




    def columnRef(self):

        localctx = PhiSQLParser.ColumnRefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 56, self.RULE_columnRef)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 407
            _la = self._input.LA(1)
            if not(_la==42 or _la==96):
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


    class FindingsRefContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.namespace = None # Token
            self.table = None # Token

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.ID)
            else:
                return self.getToken(PhiSQLParser.ID, i)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_findingsRef

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFindingsRef" ):
                listener.enterFindingsRef(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFindingsRef" ):
                listener.exitFindingsRef(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFindingsRef" ):
                return visitor.visitFindingsRef(self)
            else:
                return visitor.visitChildren(self)




    def findingsRef(self):

        localctx = PhiSQLParser.FindingsRefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 58, self.RULE_findingsRef)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 411
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,43,self._ctx)
            if la_ == 1:
                self.state = 409
                localctx.namespace = self.match(PhiSQLParser.ID)
                self.state = 410
                self.match(PhiSQLParser.T__8)


            self.state = 413
            localctx.table = self.match(PhiSQLParser.ID)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class GroupByClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def GROUP(self):
            return self.getToken(PhiSQLParser.GROUP, 0)

        def BY(self):
            return self.getToken(PhiSQLParser.BY, 0)

        def columnRef(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.ColumnRefContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.ColumnRefContext,i)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_groupByClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGroupByClause" ):
                listener.enterGroupByClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGroupByClause" ):
                listener.exitGroupByClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGroupByClause" ):
                return visitor.visitGroupByClause(self)
            else:
                return visitor.visitChildren(self)




    def groupByClause(self):

        localctx = PhiSQLParser.GroupByClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 60, self.RULE_groupByClause)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 415
            self.match(PhiSQLParser.GROUP)
            self.state = 416
            self.match(PhiSQLParser.BY)
            self.state = 417
            self.columnRef()
            self.state = 422
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 418
                self.match(PhiSQLParser.T__3)
                self.state = 419
                self.columnRef()
                self.state = 424
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LimitClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LIMIT(self):
            return self.getToken(PhiSQLParser.LIMIT, 0)

        def NUMERIC_LITERAL(self):
            return self.getToken(PhiSQLParser.NUMERIC_LITERAL, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_limitClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLimitClause" ):
                listener.enterLimitClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLimitClause" ):
                listener.exitLimitClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLimitClause" ):
                return visitor.visitLimitClause(self)
            else:
                return visitor.visitChildren(self)




    def limitClause(self):

        localctx = PhiSQLParser.LimitClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 62, self.RULE_limitClause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 425
            self.match(PhiSQLParser.LIMIT)
            self.state = 426
            self.match(PhiSQLParser.NUMERIC_LITERAL)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntityListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entityType(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.EntityTypeContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.EntityTypeContext,i)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_entityList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEntityList" ):
                listener.enterEntityList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEntityList" ):
                listener.exitEntityList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntityList" ):
                return visitor.visitEntityList(self)
            else:
                return visitor.visitChildren(self)




    def entityList(self):

        localctx = PhiSQLParser.EntityListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 64, self.RULE_entityList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 428
            self.entityType()
            self.state = 433
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 429
                self.match(PhiSQLParser.T__3)
                self.state = 430
                self.entityType()
                self.state = 435
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntityTypeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PhiSQLParser.RULE_entityType

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class CustomIdentifierContext(EntityTypeContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.EntityTypeContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENTIFIER_KW(self):
            return self.getToken(PhiSQLParser.IDENTIFIER_KW, 0)
        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCustomIdentifier" ):
                listener.enterCustomIdentifier(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCustomIdentifier" ):
                listener.exitCustomIdentifier(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCustomIdentifier" ):
                return visitor.visitCustomIdentifier(self)
            else:
                return visitor.visitChildren(self)


    class SimpleEntityTypeContext(EntityTypeContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.EntityTypeContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSimpleEntityType" ):
                listener.enterSimpleEntityType(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSimpleEntityType" ):
                listener.exitSimpleEntityType(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSimpleEntityType" ):
                return visitor.visitSimpleEntityType(self)
            else:
                return visitor.visitChildren(self)



    def entityType(self):

        localctx = PhiSQLParser.EntityTypeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 66, self.RULE_entityType)
        try:
            self.state = 441
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [96]:
                localctx = PhiSQLParser.SimpleEntityTypeContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 436
                self.match(PhiSQLParser.ID)
                pass
            elif token in [78]:
                localctx = PhiSQLParser.CustomIdentifierContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 437
                self.match(PhiSQLParser.IDENTIFIER_KW)
                self.state = 438
                self.match(PhiSQLParser.T__1)
                self.state = 439
                self.match(PhiSQLParser.STRING_LITERAL)
                self.state = 440
                self.match(PhiSQLParser.T__2)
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


    class StrategyExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def strategyName(self):
            return self.getTypedRuleContext(PhiSQLParser.StrategyNameContext,0)


        def strategyArgs(self):
            return self.getTypedRuleContext(PhiSQLParser.StrategyArgsContext,0)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_strategyExpr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStrategyExpr" ):
                listener.enterStrategyExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStrategyExpr" ):
                listener.exitStrategyExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStrategyExpr" ):
                return visitor.visitStrategyExpr(self)
            else:
                return visitor.visitChildren(self)




    def strategyExpr(self):

        localctx = PhiSQLParser.StrategyExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 68, self.RULE_strategyExpr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 443
            self.strategyName()
            self.state = 448
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==2:
                self.state = 444
                self.match(PhiSQLParser.T__1)
                self.state = 445
                self.strategyArgs()
                self.state = 446
                self.match(PhiSQLParser.T__2)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StrategyNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MASK(self):
            return self.getToken(PhiSQLParser.MASK, 0)

        def REDACT(self):
            return self.getToken(PhiSQLParser.REDACT, 0)

        def ENCRYPT(self):
            return self.getToken(PhiSQLParser.ENCRYPT, 0)

        def FPE_ENCRYPT(self):
            return self.getToken(PhiSQLParser.FPE_ENCRYPT, 0)

        def HASH_SHA256(self):
            return self.getToken(PhiSQLParser.HASH_SHA256, 0)

        def HMAC_SHA256(self):
            return self.getToken(PhiSQLParser.HMAC_SHA256, 0)

        def RANDOM_REPLACE(self):
            return self.getToken(PhiSQLParser.RANDOM_REPLACE, 0)

        def STATIC_REPLACE(self):
            return self.getToken(PhiSQLParser.STATIC_REPLACE, 0)

        def LAST_4(self):
            return self.getToken(PhiSQLParser.LAST_4, 0)

        def TRUNCATE(self):
            return self.getToken(PhiSQLParser.TRUNCATE, 0)

        def TRUNCATE_TO_YEAR(self):
            return self.getToken(PhiSQLParser.TRUNCATE_TO_YEAR, 0)

        def SHIFT(self):
            return self.getToken(PhiSQLParser.SHIFT, 0)

        def RELATIVE(self):
            return self.getToken(PhiSQLParser.RELATIVE, 0)

        def ABBREVIATE(self):
            return self.getToken(PhiSQLParser.ABBREVIATE, 0)

        def MAP_REPLACE(self):
            return self.getToken(PhiSQLParser.MAP_REPLACE, 0)

        def ZERO_LEADING(self):
            return self.getToken(PhiSQLParser.ZERO_LEADING, 0)

        def SAFE_HARBOR(self):
            return self.getToken(PhiSQLParser.SAFE_HARBOR, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_strategyName

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStrategyName" ):
                listener.enterStrategyName(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStrategyName" ):
                listener.exitStrategyName(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStrategyName" ):
                return visitor.visitStrategyName(self)
            else:
                return visitor.visitChildren(self)




    def strategyName(self):

        localctx = PhiSQLParser.StrategyNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 70, self.RULE_strategyName)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 450
            _la = self._input.LA(1)
            if not(((((_la - 31)) & ~0x3f) == 0 and ((1 << (_la - 31)) & -281474976710655) != 0)):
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


    class StrategyArgsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def namedArg(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.NamedArgContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.NamedArgContext,i)


        def getRuleIndex(self):
            return PhiSQLParser.RULE_strategyArgs

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStrategyArgs" ):
                listener.enterStrategyArgs(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStrategyArgs" ):
                listener.exitStrategyArgs(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStrategyArgs" ):
                return visitor.visitStrategyArgs(self)
            else:
                return visitor.visitChildren(self)




    def strategyArgs(self):

        localctx = PhiSQLParser.StrategyArgsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 72, self.RULE_strategyArgs)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 452
            self.namedArg()
            self.state = 457
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 453
                self.match(PhiSQLParser.T__3)
                self.state = 454
                self.namedArg()
                self.state = 459
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NamedArgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.argName = None # Token

        def settingValue(self):
            return self.getTypedRuleContext(PhiSQLParser.SettingValueContext,0)


        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)

        def GENERATOR(self):
            return self.getToken(PhiSQLParser.GENERATOR, 0)

        def TYPE(self):
            return self.getToken(PhiSQLParser.TYPE, 0)

        def KEY(self):
            return self.getToken(PhiSQLParser.KEY, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_namedArg

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNamedArg" ):
                listener.enterNamedArg(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNamedArg" ):
                listener.exitNamedArg(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNamedArg" ):
                return visitor.visitNamedArg(self)
            else:
                return visitor.visitChildren(self)




    def namedArg(self):

        localctx = PhiSQLParser.NamedArgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 74, self.RULE_namedArg)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 460
            localctx.argName = self._input.LT(1)
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 216172782115880960) != 0) or _la==96):
                localctx.argName = self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 461
            self.match(PhiSQLParser.T__4)
            self.state = 462
            self.settingValue()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PredicateContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PhiSQLParser.RULE_predicate

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class ConfidencePredicateContext(PredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.PredicateContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CONFIDENCE(self):
            return self.getToken(PhiSQLParser.CONFIDENCE, 0)
        def compareOp(self):
            return self.getTypedRuleContext(PhiSQLParser.CompareOpContext,0)

        def NUMERIC_LITERAL(self):
            return self.getToken(PhiSQLParser.NUMERIC_LITERAL, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConfidencePredicate" ):
                listener.enterConfidencePredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConfidencePredicate" ):
                listener.exitConfidencePredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConfidencePredicate" ):
                return visitor.visitConfidencePredicate(self)
            else:
                return visitor.visitChildren(self)


    class ClassPredicateContext(PredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.PredicateContext
            super().__init__(parser)
            self.field = None # Token
            self.isOp = None # Token
            self.notOp = None # Token
            self.copyFrom(ctx)

        def conditionClass(self):
            return self.getTypedRuleContext(PhiSQLParser.ConditionClassContext,0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.ID)
            else:
                return self.getToken(PhiSQLParser.ID, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClassPredicate" ):
                listener.enterClassPredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClassPredicate" ):
                listener.exitClassPredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClassPredicate" ):
                return visitor.visitClassPredicate(self)
            else:
                return visitor.visitChildren(self)


    class ParenPredicateContext(PredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.PredicateContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def predicate(self):
            return self.getTypedRuleContext(PhiSQLParser.PredicateContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParenPredicate" ):
                listener.enterParenPredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParenPredicate" ):
                listener.exitParenPredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenPredicate" ):
                return visitor.visitParenPredicate(self)
            else:
                return visitor.visitChildren(self)


    class FieldPredicateContext(PredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.PredicateContext
            super().__init__(parser)
            self.field = None # Token
            self.value = None # Token
            self.copyFrom(ctx)

        def fieldOp(self):
            return self.getTypedRuleContext(PhiSQLParser.FieldOpContext,0)

        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)
        def NUMERIC_LITERAL(self):
            return self.getToken(PhiSQLParser.NUMERIC_LITERAL, 0)
        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFieldPredicate" ):
                listener.enterFieldPredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFieldPredicate" ):
                listener.exitFieldPredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldPredicate" ):
                return visitor.visitFieldPredicate(self)
            else:
                return visitor.visitChildren(self)


    class LogicalPredicateContext(PredicateContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a PhiSQLParser.PredicateContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def predicate(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PhiSQLParser.PredicateContext)
            else:
                return self.getTypedRuleContext(PhiSQLParser.PredicateContext,i)

        def AND(self):
            return self.getToken(PhiSQLParser.AND, 0)
        def OR(self):
            return self.getToken(PhiSQLParser.OR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLogicalPredicate" ):
                listener.enterLogicalPredicate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLogicalPredicate" ):
                listener.exitLogicalPredicate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogicalPredicate" ):
                return visitor.visitLogicalPredicate(self)
            else:
                return visitor.visitChildren(self)



    def predicate(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PhiSQLParser.PredicateContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 76
        self.enterRecursionRule(localctx, 76, self.RULE_predicate, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 483
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,50,self._ctx)
            if la_ == 1:
                localctx = PhiSQLParser.ConfidencePredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 465
                self.match(PhiSQLParser.CONFIDENCE)
                self.state = 466
                self.compareOp()
                self.state = 467
                self.match(PhiSQLParser.NUMERIC_LITERAL)
                pass

            elif la_ == 2:
                localctx = PhiSQLParser.FieldPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 469
                localctx.field = self.match(PhiSQLParser.ID)
                self.state = 470
                self.fieldOp()
                self.state = 471
                localctx.value = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==97 or _la==98):
                    localctx.value = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 3:
                localctx = PhiSQLParser.ClassPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 473
                localctx.field = self.match(PhiSQLParser.ID)
                self.state = 474
                localctx.isOp = self.match(PhiSQLParser.ID)
                self.state = 476
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,49,self._ctx)
                if la_ == 1:
                    self.state = 475
                    localctx.notOp = self.match(PhiSQLParser.ID)


                self.state = 478
                self.conditionClass()
                pass

            elif la_ == 4:
                localctx = PhiSQLParser.ParenPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 479
                self.match(PhiSQLParser.T__1)
                self.state = 480
                self.predicate(0)
                self.state = 481
                self.match(PhiSQLParser.T__2)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 490
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,51,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = PhiSQLParser.LogicalPredicateContext(self, PhiSQLParser.PredicateContext(self, _parentctx, _parentState))
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_predicate)
                    self.state = 485
                    if not self.precpred(self._ctx, 1):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                    self.state = 486
                    _la = self._input.LA(1)
                    if not(_la==40 or _la==41):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 487
                    self.predicate(2) 
                self.state = 492
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,51,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class FieldOpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def compareOp(self):
            return self.getTypedRuleContext(PhiSQLParser.CompareOpContext,0)


        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_fieldOp

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFieldOp" ):
                listener.enterFieldOp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFieldOp" ):
                listener.exitFieldOp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFieldOp" ):
                return visitor.visitFieldOp(self)
            else:
                return visitor.visitChildren(self)




    def fieldOp(self):

        localctx = PhiSQLParser.FieldOpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 78, self.RULE_fieldOp)
        try:
            self.state = 496
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [5, 11, 12, 13, 14]:
                self.enterOuterAlt(localctx, 1)
                self.state = 493
                self.compareOp()
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 2)
                self.state = 494
                self.match(PhiSQLParser.T__9)
                pass
            elif token in [96]:
                self.enterOuterAlt(localctx, 3)
                self.state = 495
                self.match(PhiSQLParser.ID)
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


    class ConditionClassContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.ID)
            else:
                return self.getToken(PhiSQLParser.ID, i)

        def OR(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.OR)
            else:
                return self.getToken(PhiSQLParser.OR, i)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_conditionClass

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConditionClass" ):
                listener.enterConditionClass(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConditionClass" ):
                listener.exitConditionClass(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConditionClass" ):
                return visitor.visitConditionClass(self)
            else:
                return visitor.visitChildren(self)




    def conditionClass(self):

        localctx = PhiSQLParser.ConditionClassContext(self, self._ctx, self.state)
        self.enterRule(localctx, 80, self.RULE_conditionClass)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 498
            self.match(PhiSQLParser.ID)
            self.state = 503
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,53,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 499
                    self.match(PhiSQLParser.OR)
                    self.state = 500
                    self.match(PhiSQLParser.ID) 
                self.state = 505
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,53,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CompareOpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return PhiSQLParser.RULE_compareOp

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCompareOp" ):
                listener.enterCompareOp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCompareOp" ):
                listener.exitCompareOp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCompareOp" ):
                return visitor.visitCompareOp(self)
            else:
                return visitor.visitChildren(self)




    def compareOp(self):

        localctx = PhiSQLParser.CompareOpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 82, self.RULE_compareOp)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 506
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30752) != 0)):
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


    class StringListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING_LITERAL(self, i:int=None):
            if i is None:
                return self.getTokens(PhiSQLParser.STRING_LITERAL)
            else:
                return self.getToken(PhiSQLParser.STRING_LITERAL, i)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_stringList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStringList" ):
                listener.enterStringList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStringList" ):
                listener.exitStringList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStringList" ):
                return visitor.visitStringList(self)
            else:
                return visitor.visitChildren(self)




    def stringList(self):

        localctx = PhiSQLParser.StringListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 84, self.RULE_stringList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 508
            self.match(PhiSQLParser.T__1)
            self.state = 509
            self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 514
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 510
                self.match(PhiSQLParser.T__3)
                self.state = 511
                self.match(PhiSQLParser.STRING_LITERAL)
                self.state = 516
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 517
            self.match(PhiSQLParser.T__2)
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

        def STRING_LITERAL(self):
            return self.getToken(PhiSQLParser.STRING_LITERAL, 0)

        def NUMERIC_LITERAL(self):
            return self.getToken(PhiSQLParser.NUMERIC_LITERAL, 0)

        def BOOLEAN_LITERAL(self):
            return self.getToken(PhiSQLParser.BOOLEAN_LITERAL, 0)

        def ID(self):
            return self.getToken(PhiSQLParser.ID, 0)

        def REDACT(self):
            return self.getToken(PhiSQLParser.REDACT, 0)

        def getRuleIndex(self):
            return PhiSQLParser.RULE_literal

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLiteral" ):
                listener.enterLiteral(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLiteral" ):
                listener.exitLiteral(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLiteral" ):
                return visitor.visitLiteral(self)
            else:
                return visitor.visitChildren(self)




    def literal(self):

        localctx = PhiSQLParser.LiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 86, self.RULE_literal)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 519
            _la = self._input.LA(1)
            if not(_la==31 or ((((_la - 95)) & ~0x3f) == 0 and ((1 << (_la - 95)) & 15) != 0)):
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



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[23] = self.discoveryPredicate_sempred
        self._predicates[38] = self.predicate_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def discoveryPredicate_sempred(self, localctx:DiscoveryPredicateContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 1)
         

    def predicate_sempred(self, localctx:PredicateContext, predIndex:int):
            if predIndex == 1:
                return self.precpred(self._ctx, 1)
         




