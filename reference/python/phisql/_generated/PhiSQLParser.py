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
        4,1,100,495,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,
        7,6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,
        13,2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,
        20,7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,
        26,2,27,7,27,2,28,7,28,2,29,7,29,2,30,7,30,2,31,7,31,2,32,7,32,2,
        33,7,33,2,34,7,34,2,35,7,35,2,36,7,36,2,37,7,37,2,38,7,38,2,39,7,
        39,2,40,7,40,2,41,7,41,1,0,1,0,1,0,5,0,88,8,0,10,0,12,0,91,9,0,1,
        0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,1,106,8,1,1,
        2,1,2,1,2,1,2,3,2,112,8,2,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,
        3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,
        3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,3,3,147,8,3,1,3,1,3,1,3,1,3,3,3,153,
        8,3,1,4,1,4,1,4,5,4,158,8,4,10,4,12,4,161,9,4,1,5,1,5,1,5,1,5,1,
        6,1,6,1,7,1,7,1,7,3,7,172,8,7,1,8,1,8,1,8,1,8,1,9,1,9,1,9,1,9,5,
        9,182,8,9,10,9,12,9,185,9,9,3,9,187,8,9,1,9,1,9,1,10,1,10,1,10,1,
        10,1,10,1,11,1,11,1,11,1,11,3,11,200,8,11,1,11,1,11,3,11,204,8,11,
        1,11,3,11,207,8,11,1,12,1,12,1,12,1,12,5,12,213,8,12,10,12,12,12,
        216,9,12,1,13,1,13,1,13,1,13,3,13,222,8,13,1,14,1,14,1,14,1,14,1,
        14,3,14,229,8,14,1,14,1,14,3,14,233,8,14,1,14,3,14,236,8,14,1,15,
        1,15,1,15,1,15,1,15,1,15,1,15,3,15,245,8,15,1,15,1,15,3,15,249,8,
        15,1,15,1,15,1,15,1,15,3,15,255,8,15,1,15,3,15,258,8,15,1,16,1,16,
        1,16,1,16,1,16,1,16,1,16,1,16,3,16,268,8,16,3,16,270,8,16,1,16,3,
        16,273,8,16,1,16,1,16,1,16,3,16,278,8,16,1,17,1,17,1,17,1,17,1,17,
        1,17,1,17,1,17,1,17,3,17,289,8,17,1,18,1,18,1,18,1,18,1,18,1,18,
        1,18,1,19,1,19,1,19,1,19,3,19,302,8,19,1,19,1,19,3,19,306,8,19,1,
        19,1,19,3,19,310,8,19,1,19,1,19,1,19,1,19,3,19,316,8,19,1,19,3,19,
        319,8,19,1,20,1,20,1,20,1,20,3,20,325,8,20,1,20,1,20,1,20,1,20,3,
        20,331,8,20,1,20,1,20,1,20,3,20,336,8,20,1,20,1,20,1,20,1,20,1,20,
        3,20,343,8,20,1,20,3,20,346,8,20,1,20,3,20,349,8,20,3,20,351,8,20,
        1,21,1,21,1,21,1,22,1,22,1,22,1,23,1,23,1,23,1,23,1,23,1,23,1,23,
        1,23,1,23,1,23,1,23,1,23,1,23,3,23,372,8,23,1,23,1,23,1,23,5,23,
        377,8,23,10,23,12,23,380,9,23,1,24,1,24,1,24,5,24,385,8,24,10,24,
        12,24,388,9,24,1,25,1,25,1,25,3,25,393,8,25,1,26,1,26,1,26,1,26,
        1,26,1,27,1,27,3,27,402,8,27,1,28,1,28,1,29,1,29,3,29,408,8,29,1,
        29,1,29,1,30,1,30,1,30,1,30,1,30,5,30,417,8,30,10,30,12,30,420,9,
        30,1,31,1,31,1,31,1,32,1,32,1,32,5,32,428,8,32,10,32,12,32,431,9,
        32,1,33,1,33,1,33,1,33,1,33,3,33,438,8,33,1,34,1,34,1,34,1,34,1,
        34,3,34,445,8,34,1,35,1,35,1,36,1,36,1,36,5,36,452,8,36,10,36,12,
        36,455,9,36,1,37,1,37,1,37,1,37,1,38,1,38,1,38,1,38,1,38,1,38,1,
        38,1,38,1,38,3,38,470,8,38,1,38,1,38,1,38,5,38,475,8,38,10,38,12,
        38,478,9,38,1,39,1,39,1,40,1,40,1,40,1,40,5,40,486,8,40,10,40,12,
        40,489,9,40,1,40,1,40,1,41,1,41,1,41,0,2,46,76,42,0,2,4,6,8,10,12,
        14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,
        58,60,62,64,66,68,70,72,74,76,78,80,82,0,11,1,0,24,27,1,0,95,96,
        1,0,46,47,2,0,94,94,96,97,1,0,39,40,1,0,72,76,2,0,41,41,95,95,2,
        0,30,30,78,93,3,0,20,20,55,56,95,95,2,0,5,5,10,13,2,0,30,30,94,97,
        522,0,89,1,0,0,0,2,105,1,0,0,0,4,107,1,0,0,0,6,113,1,0,0,0,8,154,
        1,0,0,0,10,162,1,0,0,0,12,166,1,0,0,0,14,171,1,0,0,0,16,173,1,0,
        0,0,18,177,1,0,0,0,20,190,1,0,0,0,22,195,1,0,0,0,24,208,1,0,0,0,
        26,217,1,0,0,0,28,223,1,0,0,0,30,237,1,0,0,0,32,259,1,0,0,0,34,279,
        1,0,0,0,36,290,1,0,0,0,38,297,1,0,0,0,40,350,1,0,0,0,42,352,1,0,
        0,0,44,355,1,0,0,0,46,371,1,0,0,0,48,381,1,0,0,0,50,392,1,0,0,0,
        52,394,1,0,0,0,54,401,1,0,0,0,56,403,1,0,0,0,58,407,1,0,0,0,60,411,
        1,0,0,0,62,421,1,0,0,0,64,424,1,0,0,0,66,437,1,0,0,0,68,439,1,0,
        0,0,70,446,1,0,0,0,72,448,1,0,0,0,74,456,1,0,0,0,76,469,1,0,0,0,
        78,479,1,0,0,0,80,481,1,0,0,0,82,492,1,0,0,0,84,85,3,2,1,0,85,86,
        5,1,0,0,86,88,1,0,0,0,87,84,1,0,0,0,88,91,1,0,0,0,89,87,1,0,0,0,
        89,90,1,0,0,0,90,92,1,0,0,0,91,89,1,0,0,0,92,93,5,0,0,1,93,1,1,0,
        0,0,94,106,3,4,2,0,95,106,3,6,3,0,96,106,3,22,11,0,97,106,3,24,12,
        0,98,106,3,28,14,0,99,106,3,30,15,0,100,106,3,32,16,0,101,106,3,
        34,17,0,102,106,3,36,18,0,103,106,3,38,19,0,104,106,3,40,20,0,105,
        94,1,0,0,0,105,95,1,0,0,0,105,96,1,0,0,0,105,97,1,0,0,0,105,98,1,
        0,0,0,105,99,1,0,0,0,105,100,1,0,0,0,105,101,1,0,0,0,105,102,1,0,
        0,0,105,103,1,0,0,0,105,104,1,0,0,0,106,3,1,0,0,0,107,108,5,14,0,
        0,108,111,5,95,0,0,109,110,5,15,0,0,110,112,5,96,0,0,111,109,1,0,
        0,0,111,112,1,0,0,0,112,5,1,0,0,0,113,152,5,16,0,0,114,115,5,17,
        0,0,115,116,5,20,0,0,116,117,5,22,0,0,117,118,5,23,0,0,118,153,5,
        96,0,0,119,120,5,18,0,0,120,121,5,20,0,0,121,122,5,22,0,0,122,123,
        5,23,0,0,123,124,5,96,0,0,124,125,5,21,0,0,125,126,5,22,0,0,126,
        127,5,23,0,0,127,153,5,96,0,0,128,129,5,19,0,0,129,130,5,20,0,0,
        130,131,5,22,0,0,131,132,5,23,0,0,132,153,5,96,0,0,133,134,7,0,0,
        0,134,135,5,2,0,0,135,136,3,8,4,0,136,137,5,3,0,0,137,153,1,0,0,
        0,138,139,5,28,0,0,139,140,5,29,0,0,140,141,5,2,0,0,141,142,3,8,
        4,0,142,143,5,3,0,0,143,153,1,0,0,0,144,146,5,95,0,0,145,147,5,95,
        0,0,146,145,1,0,0,0,146,147,1,0,0,0,147,148,1,0,0,0,148,149,5,2,
        0,0,149,150,3,8,4,0,150,151,5,3,0,0,151,153,1,0,0,0,152,114,1,0,
        0,0,152,119,1,0,0,0,152,128,1,0,0,0,152,133,1,0,0,0,152,138,1,0,
        0,0,152,144,1,0,0,0,153,7,1,0,0,0,154,159,3,10,5,0,155,156,5,4,0,
        0,156,158,3,10,5,0,157,155,1,0,0,0,158,161,1,0,0,0,159,157,1,0,0,
        0,159,160,1,0,0,0,160,9,1,0,0,0,161,159,1,0,0,0,162,163,3,12,6,0,
        163,164,5,5,0,0,164,165,3,14,7,0,165,11,1,0,0,0,166,167,7,1,0,0,
        167,13,1,0,0,0,168,172,3,82,41,0,169,172,3,16,8,0,170,172,3,18,9,
        0,171,168,1,0,0,0,171,169,1,0,0,0,171,170,1,0,0,0,172,15,1,0,0,0,
        173,174,5,2,0,0,174,175,3,8,4,0,175,176,5,3,0,0,176,17,1,0,0,0,177,
        186,5,6,0,0,178,183,3,14,7,0,179,180,5,4,0,0,180,182,3,14,7,0,181,
        179,1,0,0,0,182,185,1,0,0,0,183,181,1,0,0,0,183,184,1,0,0,0,184,
        187,1,0,0,0,185,183,1,0,0,0,186,178,1,0,0,0,186,187,1,0,0,0,187,
        188,1,0,0,0,188,189,5,7,0,0,189,19,1,0,0,0,190,191,5,57,0,0,191,
        192,5,2,0,0,192,193,3,8,4,0,193,194,5,3,0,0,194,21,1,0,0,0,195,196,
        5,30,0,0,196,199,3,64,32,0,197,198,5,36,0,0,198,200,3,68,34,0,199,
        197,1,0,0,0,199,200,1,0,0,0,200,203,1,0,0,0,201,202,5,37,0,0,202,
        204,3,76,38,0,203,201,1,0,0,0,203,204,1,0,0,0,204,206,1,0,0,0,205,
        207,3,20,10,0,206,205,1,0,0,0,206,207,1,0,0,0,207,23,1,0,0,0,208,
        209,5,31,0,0,209,214,3,26,13,0,210,211,5,4,0,0,211,213,3,26,13,0,
        212,210,1,0,0,0,213,216,1,0,0,0,214,212,1,0,0,0,214,215,1,0,0,0,
        215,25,1,0,0,0,216,214,1,0,0,0,217,218,3,66,33,0,218,219,5,38,0,
        0,219,221,3,68,34,0,220,222,3,20,10,0,221,220,1,0,0,0,221,222,1,
        0,0,0,222,27,1,0,0,0,223,228,5,32,0,0,224,225,5,33,0,0,225,229,3,
        80,40,0,226,227,5,34,0,0,227,229,5,96,0,0,228,224,1,0,0,0,228,226,
        1,0,0,0,229,232,1,0,0,0,230,231,5,35,0,0,231,233,3,64,32,0,232,230,
        1,0,0,0,232,233,1,0,0,0,233,235,1,0,0,0,234,236,3,20,10,0,235,234,
        1,0,0,0,235,236,1,0,0,0,236,29,1,0,0,0,237,238,5,42,0,0,238,239,
        5,77,0,0,239,240,5,96,0,0,240,241,5,43,0,0,241,244,5,96,0,0,242,
        243,5,44,0,0,243,245,5,97,0,0,244,242,1,0,0,0,244,245,1,0,0,0,245,
        248,1,0,0,0,246,247,5,45,0,0,247,249,7,2,0,0,248,246,1,0,0,0,248,
        249,1,0,0,0,249,250,1,0,0,0,250,251,5,36,0,0,251,254,3,68,34,0,252,
        253,5,37,0,0,253,255,3,76,38,0,254,252,1,0,0,0,254,255,1,0,0,0,255,
        257,1,0,0,0,256,258,3,20,10,0,257,256,1,0,0,0,257,258,1,0,0,0,258,
        31,1,0,0,0,259,260,5,42,0,0,260,261,5,48,0,0,261,262,5,96,0,0,262,
        263,5,33,0,0,263,269,3,80,40,0,264,267,5,52,0,0,265,266,5,53,0,0,
        266,268,5,95,0,0,267,265,1,0,0,0,267,268,1,0,0,0,268,270,1,0,0,0,
        269,264,1,0,0,0,269,270,1,0,0,0,270,272,1,0,0,0,271,273,5,54,0,0,
        272,271,1,0,0,0,272,273,1,0,0,0,273,274,1,0,0,0,274,275,5,36,0,0,
        275,277,3,68,34,0,276,278,3,20,10,0,277,276,1,0,0,0,277,278,1,0,
        0,0,278,33,1,0,0,0,279,280,5,42,0,0,280,281,5,49,0,0,281,282,5,50,
        0,0,282,283,5,96,0,0,283,284,5,51,0,0,284,285,5,96,0,0,285,286,5,
        36,0,0,286,288,3,68,34,0,287,289,3,20,10,0,288,287,1,0,0,0,288,289,
        1,0,0,0,289,35,1,0,0,0,290,291,5,42,0,0,291,292,5,55,0,0,292,293,
        5,96,0,0,293,294,5,56,0,0,294,295,5,96,0,0,295,296,3,20,10,0,296,
        37,1,0,0,0,297,298,5,58,0,0,298,301,5,59,0,0,299,300,5,60,0,0,300,
        302,3,80,40,0,301,299,1,0,0,0,301,302,1,0,0,0,302,305,1,0,0,0,303,
        304,5,61,0,0,304,306,5,96,0,0,305,303,1,0,0,0,305,306,1,0,0,0,306,
        309,1,0,0,0,307,308,5,62,0,0,308,310,5,96,0,0,309,307,1,0,0,0,309,
        310,1,0,0,0,310,311,1,0,0,0,311,312,5,36,0,0,312,315,3,68,34,0,313,
        314,5,37,0,0,314,316,3,76,38,0,315,313,1,0,0,0,315,316,1,0,0,0,316,
        318,1,0,0,0,317,319,3,20,10,0,318,317,1,0,0,0,318,319,1,0,0,0,319,
        39,1,0,0,0,320,321,5,63,0,0,321,322,5,64,0,0,322,324,3,42,21,0,323,
        325,3,44,22,0,324,323,1,0,0,0,324,325,1,0,0,0,325,351,1,0,0,0,326,
        327,5,65,0,0,327,328,5,66,0,0,328,330,3,42,21,0,329,331,3,44,22,
        0,330,329,1,0,0,0,330,331,1,0,0,0,331,351,1,0,0,0,332,333,5,67,0,
        0,333,335,3,42,21,0,334,336,3,44,22,0,335,334,1,0,0,0,335,336,1,
        0,0,0,336,351,1,0,0,0,337,338,5,69,0,0,338,339,3,48,24,0,339,340,
        5,22,0,0,340,342,3,58,29,0,341,343,3,44,22,0,342,341,1,0,0,0,342,
        343,1,0,0,0,343,345,1,0,0,0,344,346,3,60,30,0,345,344,1,0,0,0,345,
        346,1,0,0,0,346,348,1,0,0,0,347,349,3,62,31,0,348,347,1,0,0,0,348,
        349,1,0,0,0,349,351,1,0,0,0,350,320,1,0,0,0,350,326,1,0,0,0,350,
        332,1,0,0,0,350,337,1,0,0,0,351,41,1,0,0,0,352,353,5,68,0,0,353,
        354,5,96,0,0,354,43,1,0,0,0,355,356,5,37,0,0,356,357,3,46,23,0,357,
        45,1,0,0,0,358,359,6,23,-1,0,359,360,3,56,28,0,360,361,5,68,0,0,
        361,362,3,80,40,0,362,372,1,0,0,0,363,364,3,56,28,0,364,365,3,78,
        39,0,365,366,7,3,0,0,366,372,1,0,0,0,367,368,5,2,0,0,368,369,3,46,
        23,0,369,370,5,3,0,0,370,372,1,0,0,0,371,358,1,0,0,0,371,363,1,0,
        0,0,371,367,1,0,0,0,372,378,1,0,0,0,373,374,10,1,0,0,374,375,7,4,
        0,0,375,377,3,46,23,2,376,373,1,0,0,0,377,380,1,0,0,0,378,376,1,
        0,0,0,378,379,1,0,0,0,379,47,1,0,0,0,380,378,1,0,0,0,381,386,3,50,
        25,0,382,383,5,4,0,0,383,385,3,50,25,0,384,382,1,0,0,0,385,388,1,
        0,0,0,386,384,1,0,0,0,386,387,1,0,0,0,387,49,1,0,0,0,388,386,1,0,
        0,0,389,393,5,8,0,0,390,393,3,52,26,0,391,393,3,56,28,0,392,389,
        1,0,0,0,392,390,1,0,0,0,392,391,1,0,0,0,393,51,1,0,0,0,394,395,7,
        5,0,0,395,396,5,2,0,0,396,397,3,54,27,0,397,398,5,3,0,0,398,53,1,
        0,0,0,399,402,5,8,0,0,400,402,3,56,28,0,401,399,1,0,0,0,401,400,
        1,0,0,0,402,55,1,0,0,0,403,404,7,6,0,0,404,57,1,0,0,0,405,406,5,
        95,0,0,406,408,5,9,0,0,407,405,1,0,0,0,407,408,1,0,0,0,408,409,1,
        0,0,0,409,410,5,95,0,0,410,59,1,0,0,0,411,412,5,44,0,0,412,413,5,
        70,0,0,413,418,3,56,28,0,414,415,5,4,0,0,415,417,3,56,28,0,416,414,
        1,0,0,0,417,420,1,0,0,0,418,416,1,0,0,0,418,419,1,0,0,0,419,61,1,
        0,0,0,420,418,1,0,0,0,421,422,5,71,0,0,422,423,5,97,0,0,423,63,1,
        0,0,0,424,429,3,66,33,0,425,426,5,4,0,0,426,428,3,66,33,0,427,425,
        1,0,0,0,428,431,1,0,0,0,429,427,1,0,0,0,429,430,1,0,0,0,430,65,1,
        0,0,0,431,429,1,0,0,0,432,438,5,95,0,0,433,434,5,77,0,0,434,435,
        5,2,0,0,435,436,5,96,0,0,436,438,5,3,0,0,437,432,1,0,0,0,437,433,
        1,0,0,0,438,67,1,0,0,0,439,444,3,70,35,0,440,441,5,2,0,0,441,442,
        3,72,36,0,442,443,5,3,0,0,443,445,1,0,0,0,444,440,1,0,0,0,444,445,
        1,0,0,0,445,69,1,0,0,0,446,447,7,7,0,0,447,71,1,0,0,0,448,453,3,
        74,37,0,449,450,5,4,0,0,450,452,3,74,37,0,451,449,1,0,0,0,452,455,
        1,0,0,0,453,451,1,0,0,0,453,454,1,0,0,0,454,73,1,0,0,0,455,453,1,
        0,0,0,456,457,7,8,0,0,457,458,5,5,0,0,458,459,3,14,7,0,459,75,1,
        0,0,0,460,461,6,38,-1,0,461,462,5,41,0,0,462,463,3,78,39,0,463,464,
        5,97,0,0,464,470,1,0,0,0,465,466,5,2,0,0,466,467,3,76,38,0,467,468,
        5,3,0,0,468,470,1,0,0,0,469,460,1,0,0,0,469,465,1,0,0,0,470,476,
        1,0,0,0,471,472,10,1,0,0,472,473,7,4,0,0,473,475,3,76,38,2,474,471,
        1,0,0,0,475,478,1,0,0,0,476,474,1,0,0,0,476,477,1,0,0,0,477,77,1,
        0,0,0,478,476,1,0,0,0,479,480,7,9,0,0,480,79,1,0,0,0,481,482,5,2,
        0,0,482,487,5,96,0,0,483,484,5,4,0,0,484,486,5,96,0,0,485,483,1,
        0,0,0,486,489,1,0,0,0,487,485,1,0,0,0,487,488,1,0,0,0,488,490,1,
        0,0,0,489,487,1,0,0,0,490,491,5,3,0,0,491,81,1,0,0,0,492,493,7,10,
        0,0,493,83,1,0,0,0,52,89,105,111,146,152,159,171,183,186,199,203,
        206,214,221,228,232,235,244,248,254,257,267,269,272,277,288,301,
        305,309,315,318,324,330,335,342,345,348,350,371,378,386,392,401,
        407,418,429,437,444,453,469,476,487
    ]

class PhiSQLParser ( Parser ):

    grammarFileName = "PhiSQL.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "';'", "'('", "')'", "','", "'='", "'['", 
                     "']'", "'*'", "'.'", "'>'", "'>='", "'<'", "'<='", 
                     "'POLICY'", "'DESCRIPTION'", "'CONFIGURE'", "'CRYPTO'", 
                     "'FPE'", "'HMAC'", "'KEY'", "'TWEAK'", "'FROM'", "'ENV'", 
                     "'SPLITTING'", "'PDF'", "'POSTFILTERS'", "'ANALYSIS'", 
                     "'GRAPHICAL'", "'BOX'", "'REDACT'", "'DEIDENTIFY'", 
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
                      "<INVALID>", "<INVALID>", "POLICY", "DESCRIPTION", 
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
    RULE_compareOp = 39
    RULE_stringList = 40
    RULE_literal = 41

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
                   "compareOp", "stringList", "literal" ]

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
    POLICY=14
    DESCRIPTION=15
    CONFIGURE=16
    CRYPTO=17
    FPE=18
    HMAC=19
    KEY=20
    TWEAK=21
    FROM=22
    ENV=23
    SPLITTING=24
    PDF=25
    POSTFILTERS=26
    ANALYSIS=27
    GRAPHICAL=28
    BOX=29
    REDACT=30
    DEIDENTIFY=31
    IGNORE=32
    TERMS=33
    PATTERN=34
    FOR=35
    WITH=36
    WHERE=37
    AS=38
    AND=39
    OR=40
    CONFIDENCE=41
    DEFINE=42
    MATCHING=43
    GROUP=44
    CASE=45
    SENSITIVE=46
    INSENSITIVE=47
    DICTIONARY=48
    SECTION=49
    START=50
    END=51
    FUZZY=52
    SENSITIVITY=53
    CAPITALIZED=54
    GENERATOR=55
    TYPE=56
    OPTIONS=57
    DETECT=58
    PHEYE=59
    LABELS=60
    ENDPOINT=61
    MODEL=62
    FIND=63
    PII=64
    DISCOVER=65
    ENTITIES=66
    SCAN=67
    IN=68
    SELECT=69
    BY=70
    LIMIT=71
    COUNT=72
    AVG=73
    SUM=74
    MIN=75
    MAX=76
    IDENTIFIER_KW=77
    MASK=78
    ENCRYPT=79
    FPE_ENCRYPT=80
    HASH_SHA256=81
    HMAC_SHA256=82
    RANDOM_REPLACE=83
    STATIC_REPLACE=84
    LAST_4=85
    TRUNCATE_TO_YEAR=86
    TRUNCATE=87
    SHIFT=88
    RELATIVE=89
    ABBREVIATE=90
    MAP_REPLACE=91
    ZERO_LEADING=92
    SAFE_HARBOR=93
    BOOLEAN_LITERAL=94
    ID=95
    STRING_LITERAL=96
    NUMERIC_LITERAL=97
    LINE_COMMENT=98
    BLOCK_COMMENT=99
    WS=100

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
            self.state = 89
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while ((((_la - 14)) & ~0x3f) == 0 and ((1 << (_la - 14)) & 47868338495750149) != 0):
                self.state = 84
                self.statement()
                self.state = 85
                self.match(PhiSQLParser.T__0)
                self.state = 91
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 92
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
            self.state = 105
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 94
                self.policyDecl()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 95
                self.configureStmt()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 96
                self.redactStmt()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 97
                self.deidentifyStmt()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 98
                self.ignoreStmt()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 99
                self.defineIdentifierStmt()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 100
                self.defineDictionaryStmt()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 101
                self.defineSectionStmt()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 102
                self.defineGeneratorStmt()
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 103
                self.detectStmt()
                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 104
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
            self.state = 107
            self.match(PhiSQLParser.POLICY)
            self.state = 108
            localctx.policyName = self.match(PhiSQLParser.ID)
            self.state = 111
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==15:
                self.state = 109
                self.match(PhiSQLParser.DESCRIPTION)
                self.state = 110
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
            self.state = 113
            self.match(PhiSQLParser.CONFIGURE)
            self.state = 152
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [17]:
                self.state = 114
                self.match(PhiSQLParser.CRYPTO)
                self.state = 115
                self.match(PhiSQLParser.KEY)
                self.state = 116
                self.match(PhiSQLParser.FROM)
                self.state = 117
                self.match(PhiSQLParser.ENV)
                self.state = 118
                localctx.cryptoKeyEnv = self.match(PhiSQLParser.STRING_LITERAL)
                pass
            elif token in [18]:
                self.state = 119
                self.match(PhiSQLParser.FPE)
                self.state = 120
                self.match(PhiSQLParser.KEY)
                self.state = 121
                self.match(PhiSQLParser.FROM)
                self.state = 122
                self.match(PhiSQLParser.ENV)
                self.state = 123
                localctx.fpeKeyEnv = self.match(PhiSQLParser.STRING_LITERAL)
                self.state = 124
                self.match(PhiSQLParser.TWEAK)
                self.state = 125
                self.match(PhiSQLParser.FROM)
                self.state = 126
                self.match(PhiSQLParser.ENV)
                self.state = 127
                localctx.fpeTweakEnv = self.match(PhiSQLParser.STRING_LITERAL)
                pass
            elif token in [19]:
                self.state = 128
                self.match(PhiSQLParser.HMAC)
                self.state = 129
                self.match(PhiSQLParser.KEY)
                self.state = 130
                self.match(PhiSQLParser.FROM)
                self.state = 131
                self.match(PhiSQLParser.ENV)
                self.state = 132
                localctx.hmacKeyEnv = self.match(PhiSQLParser.STRING_LITERAL)
                pass
            elif token in [24, 25, 26, 27]:
                self.state = 133
                localctx.configBlock = self._input.LT(1)
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 251658240) != 0)):
                    localctx.configBlock = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 134
                self.match(PhiSQLParser.T__1)
                self.state = 135
                self.settingList()
                self.state = 136
                self.match(PhiSQLParser.T__2)
                pass
            elif token in [28]:
                self.state = 138
                self.match(PhiSQLParser.GRAPHICAL)
                self.state = 139
                self.match(PhiSQLParser.BOX)
                self.state = 140
                self.match(PhiSQLParser.T__1)
                self.state = 141
                self.settingList()
                self.state = 142
                self.match(PhiSQLParser.T__2)
                pass
            elif token in [95]:
                self.state = 144
                localctx.blockName = self.match(PhiSQLParser.ID)
                self.state = 146
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==95:
                    self.state = 145
                    localctx.subName = self.match(PhiSQLParser.ID)


                self.state = 148
                self.match(PhiSQLParser.T__1)
                self.state = 149
                self.settingList()
                self.state = 150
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
            self.state = 154
            self.setting()
            self.state = 159
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 155
                self.match(PhiSQLParser.T__3)
                self.state = 156
                self.setting()
                self.state = 161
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
            self.state = 162
            self.settingKey()
            self.state = 163
            self.match(PhiSQLParser.T__4)
            self.state = 164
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
            self.state = 166
            _la = self._input.LA(1)
            if not(_la==95 or _la==96):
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
            self.state = 171
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [30, 94, 95, 96, 97]:
                self.enterOuterAlt(localctx, 1)
                self.state = 168
                self.literal()
                pass
            elif token in [2]:
                self.enterOuterAlt(localctx, 2)
                self.state = 169
                self.objectValue()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 3)
                self.state = 170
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
            self.state = 173
            self.match(PhiSQLParser.T__1)
            self.state = 174
            self.settingList()
            self.state = 175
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
            self.state = 177
            self.match(PhiSQLParser.T__5)
            self.state = 186
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1073741892) != 0) or ((((_la - 94)) & ~0x3f) == 0 and ((1 << (_la - 94)) & 15) != 0):
                self.state = 178
                self.settingValue()
                self.state = 183
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==4:
                    self.state = 179
                    self.match(PhiSQLParser.T__3)
                    self.state = 180
                    self.settingValue()
                    self.state = 185
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 188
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
            self.state = 190
            self.match(PhiSQLParser.OPTIONS)
            self.state = 191
            self.match(PhiSQLParser.T__1)
            self.state = 192
            self.settingList()
            self.state = 193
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
            self.state = 195
            self.match(PhiSQLParser.REDACT)
            self.state = 196
            self.entityList()
            self.state = 199
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==36:
                self.state = 197
                self.match(PhiSQLParser.WITH)
                self.state = 198
                self.strategyExpr()


            self.state = 203
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==37:
                self.state = 201
                self.match(PhiSQLParser.WHERE)
                self.state = 202
                self.predicate(0)


            self.state = 206
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==57:
                self.state = 205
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
            self.state = 208
            self.match(PhiSQLParser.DEIDENTIFY)
            self.state = 209
            self.entityAssignment()
            self.state = 214
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 210
                self.match(PhiSQLParser.T__3)
                self.state = 211
                self.entityAssignment()
                self.state = 216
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
            self.state = 217
            self.entityType()
            self.state = 218
            self.match(PhiSQLParser.AS)
            self.state = 219
            self.strategyExpr()
            self.state = 221
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==57:
                self.state = 220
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
            self.state = 223
            self.match(PhiSQLParser.IGNORE)
            self.state = 228
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [33]:
                self.state = 224
                self.match(PhiSQLParser.TERMS)
                self.state = 225
                self.stringList()
                pass
            elif token in [34]:
                self.state = 226
                self.match(PhiSQLParser.PATTERN)
                self.state = 227
                self.match(PhiSQLParser.STRING_LITERAL)
                pass
            else:
                raise NoViableAltException(self)

            self.state = 232
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==35:
                self.state = 230
                self.match(PhiSQLParser.FOR)
                self.state = 231
                self.entityList()


            self.state = 235
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==57:
                self.state = 234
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
            self.state = 237
            self.match(PhiSQLParser.DEFINE)
            self.state = 238
            self.match(PhiSQLParser.IDENTIFIER_KW)
            self.state = 239
            localctx.classification = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 240
            self.match(PhiSQLParser.MATCHING)
            self.state = 241
            localctx.pattern = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 244
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==44:
                self.state = 242
                self.match(PhiSQLParser.GROUP)
                self.state = 243
                localctx.groupNumber = self.match(PhiSQLParser.NUMERIC_LITERAL)


            self.state = 248
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==45:
                self.state = 246
                self.match(PhiSQLParser.CASE)
                self.state = 247
                localctx.sensitivity = self._input.LT(1)
                _la = self._input.LA(1)
                if not(_la==46 or _la==47):
                    localctx.sensitivity = self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


            self.state = 250
            self.match(PhiSQLParser.WITH)
            self.state = 251
            self.strategyExpr()
            self.state = 254
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==37:
                self.state = 252
                self.match(PhiSQLParser.WHERE)
                self.state = 253
                self.predicate(0)


            self.state = 257
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==57:
                self.state = 256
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
            self.state = 259
            self.match(PhiSQLParser.DEFINE)
            self.state = 260
            self.match(PhiSQLParser.DICTIONARY)
            self.state = 261
            localctx.classification = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 262
            self.match(PhiSQLParser.TERMS)
            self.state = 263
            self.stringList()
            self.state = 269
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==52:
                self.state = 264
                self.match(PhiSQLParser.FUZZY)
                self.state = 267
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==53:
                    self.state = 265
                    self.match(PhiSQLParser.SENSITIVITY)
                    self.state = 266
                    localctx.sensitivity = self.match(PhiSQLParser.ID)




            self.state = 272
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==54:
                self.state = 271
                localctx.capitalized = self.match(PhiSQLParser.CAPITALIZED)


            self.state = 274
            self.match(PhiSQLParser.WITH)
            self.state = 275
            self.strategyExpr()
            self.state = 277
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==57:
                self.state = 276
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
            self.state = 279
            self.match(PhiSQLParser.DEFINE)
            self.state = 280
            self.match(PhiSQLParser.SECTION)
            self.state = 281
            self.match(PhiSQLParser.START)
            self.state = 282
            localctx.startPattern = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 283
            self.match(PhiSQLParser.END)
            self.state = 284
            localctx.endPattern = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 285
            self.match(PhiSQLParser.WITH)
            self.state = 286
            self.strategyExpr()
            self.state = 288
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==57:
                self.state = 287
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
            self.state = 290
            self.match(PhiSQLParser.DEFINE)
            self.state = 291
            self.match(PhiSQLParser.GENERATOR)
            self.state = 292
            localctx.generatorName = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 293
            self.match(PhiSQLParser.TYPE)
            self.state = 294
            localctx.generatorType = self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 295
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
            self.state = 297
            self.match(PhiSQLParser.DETECT)
            self.state = 298
            self.match(PhiSQLParser.PHEYE)
            self.state = 301
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==60:
                self.state = 299
                self.match(PhiSQLParser.LABELS)
                self.state = 300
                self.stringList()


            self.state = 305
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==61:
                self.state = 303
                self.match(PhiSQLParser.ENDPOINT)
                self.state = 304
                localctx.endpoint = self.match(PhiSQLParser.STRING_LITERAL)


            self.state = 309
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==62:
                self.state = 307
                self.match(PhiSQLParser.MODEL)
                self.state = 308
                localctx.model = self.match(PhiSQLParser.STRING_LITERAL)


            self.state = 311
            self.match(PhiSQLParser.WITH)
            self.state = 312
            self.strategyExpr()
            self.state = 315
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==37:
                self.state = 313
                self.match(PhiSQLParser.WHERE)
                self.state = 314
                self.predicate(0)


            self.state = 318
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==57:
                self.state = 317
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
            self.state = 350
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [63]:
                localctx = PhiSQLParser.FindPiiStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 320
                self.match(PhiSQLParser.FIND)
                self.state = 321
                self.match(PhiSQLParser.PII)
                self.state = 322
                self.inClause()
                self.state = 324
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==37:
                    self.state = 323
                    self.whereDiscovery()


                pass
            elif token in [65]:
                localctx = PhiSQLParser.DiscoverEntitiesStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 326
                self.match(PhiSQLParser.DISCOVER)
                self.state = 327
                self.match(PhiSQLParser.ENTITIES)
                self.state = 328
                self.inClause()
                self.state = 330
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==37:
                    self.state = 329
                    self.whereDiscovery()


                pass
            elif token in [67]:
                localctx = PhiSQLParser.ScanStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 332
                self.match(PhiSQLParser.SCAN)
                self.state = 333
                self.inClause()
                self.state = 335
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==37:
                    self.state = 334
                    self.whereDiscovery()


                pass
            elif token in [69]:
                localctx = PhiSQLParser.SelectFindingsStmtContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 337
                self.match(PhiSQLParser.SELECT)
                self.state = 338
                self.projectionList()
                self.state = 339
                self.match(PhiSQLParser.FROM)
                self.state = 340
                self.findingsRef()
                self.state = 342
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==37:
                    self.state = 341
                    self.whereDiscovery()


                self.state = 345
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==44:
                    self.state = 344
                    self.groupByClause()


                self.state = 348
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==71:
                    self.state = 347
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
            self.state = 352
            self.match(PhiSQLParser.IN)
            self.state = 353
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
            self.state = 355
            self.match(PhiSQLParser.WHERE)
            self.state = 356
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
            self.state = 371
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,38,self._ctx)
            if la_ == 1:
                localctx = PhiSQLParser.InDiscoveryPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 359
                self.columnRef()
                self.state = 360
                self.match(PhiSQLParser.IN)
                self.state = 361
                self.stringList()
                pass

            elif la_ == 2:
                localctx = PhiSQLParser.CompareDiscoveryPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 363
                self.columnRef()
                self.state = 364
                self.compareOp()
                self.state = 365
                _la = self._input.LA(1)
                if not(((((_la - 94)) & ~0x3f) == 0 and ((1 << (_la - 94)) & 13) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass

            elif la_ == 3:
                localctx = PhiSQLParser.ParenDiscoveryPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 367
                self.match(PhiSQLParser.T__1)
                self.state = 368
                self.discoveryPredicate(0)
                self.state = 369
                self.match(PhiSQLParser.T__2)
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 378
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,39,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = PhiSQLParser.LogicalDiscoveryPredicateContext(self, PhiSQLParser.DiscoveryPredicateContext(self, _parentctx, _parentState))
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_discoveryPredicate)
                    self.state = 373
                    if not self.precpred(self._ctx, 1):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                    self.state = 374
                    _la = self._input.LA(1)
                    if not(_la==39 or _la==40):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 375
                    self.discoveryPredicate(2) 
                self.state = 380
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
            self.state = 381
            self.projection()
            self.state = 386
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 382
                self.match(PhiSQLParser.T__3)
                self.state = 383
                self.projection()
                self.state = 388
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
            self.state = 392
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [8]:
                localctx = PhiSQLParser.StarProjectionContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 389
                self.match(PhiSQLParser.T__7)
                pass
            elif token in [72, 73, 74, 75, 76]:
                localctx = PhiSQLParser.AggregateProjectionContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 390
                self.aggregate()
                pass
            elif token in [41, 95]:
                localctx = PhiSQLParser.ColumnProjectionContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 391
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
            self.state = 394
            localctx.aggFn = self._input.LT(1)
            _la = self._input.LA(1)
            if not(((((_la - 72)) & ~0x3f) == 0 and ((1 << (_la - 72)) & 31) != 0)):
                localctx.aggFn = self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 395
            self.match(PhiSQLParser.T__1)
            self.state = 396
            self.aggArg()
            self.state = 397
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
            self.state = 401
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [8]:
                localctx = PhiSQLParser.StarAggArgContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 399
                self.match(PhiSQLParser.T__7)
                pass
            elif token in [41, 95]:
                localctx = PhiSQLParser.ColumnAggArgContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 400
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
            self.state = 403
            _la = self._input.LA(1)
            if not(_la==41 or _la==95):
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
            self.state = 407
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,43,self._ctx)
            if la_ == 1:
                self.state = 405
                localctx.namespace = self.match(PhiSQLParser.ID)
                self.state = 406
                self.match(PhiSQLParser.T__8)


            self.state = 409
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
            self.state = 411
            self.match(PhiSQLParser.GROUP)
            self.state = 412
            self.match(PhiSQLParser.BY)
            self.state = 413
            self.columnRef()
            self.state = 418
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 414
                self.match(PhiSQLParser.T__3)
                self.state = 415
                self.columnRef()
                self.state = 420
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
            self.state = 421
            self.match(PhiSQLParser.LIMIT)
            self.state = 422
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
            self.state = 424
            self.entityType()
            self.state = 429
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 425
                self.match(PhiSQLParser.T__3)
                self.state = 426
                self.entityType()
                self.state = 431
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
            self.state = 437
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [95]:
                localctx = PhiSQLParser.SimpleEntityTypeContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 432
                self.match(PhiSQLParser.ID)
                pass
            elif token in [77]:
                localctx = PhiSQLParser.CustomIdentifierContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 433
                self.match(PhiSQLParser.IDENTIFIER_KW)
                self.state = 434
                self.match(PhiSQLParser.T__1)
                self.state = 435
                self.match(PhiSQLParser.STRING_LITERAL)
                self.state = 436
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
            self.state = 439
            self.strategyName()
            self.state = 444
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==2:
                self.state = 440
                self.match(PhiSQLParser.T__1)
                self.state = 441
                self.strategyArgs()
                self.state = 442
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
            self.state = 446
            _la = self._input.LA(1)
            if not(((((_la - 30)) & ~0x3f) == 0 and ((1 << (_la - 30)) & -281474976710655) != 0)):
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
            self.state = 448
            self.namedArg()
            self.state = 453
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 449
                self.match(PhiSQLParser.T__3)
                self.state = 450
                self.namedArg()
                self.state = 455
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
            self.state = 456
            localctx.argName = self._input.LT(1)
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 108086391057940480) != 0) or _la==95):
                localctx.argName = self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 457
            self.match(PhiSQLParser.T__4)
            self.state = 458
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
            self.state = 469
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [41]:
                localctx = PhiSQLParser.ConfidencePredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 461
                self.match(PhiSQLParser.CONFIDENCE)
                self.state = 462
                self.compareOp()
                self.state = 463
                self.match(PhiSQLParser.NUMERIC_LITERAL)
                pass
            elif token in [2]:
                localctx = PhiSQLParser.ParenPredicateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 465
                self.match(PhiSQLParser.T__1)
                self.state = 466
                self.predicate(0)
                self.state = 467
                self.match(PhiSQLParser.T__2)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 476
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,50,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = PhiSQLParser.LogicalPredicateContext(self, PhiSQLParser.PredicateContext(self, _parentctx, _parentState))
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_predicate)
                    self.state = 471
                    if not self.precpred(self._ctx, 1):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 1)")
                    self.state = 472
                    _la = self._input.LA(1)
                    if not(_la==39 or _la==40):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 473
                    self.predicate(2) 
                self.state = 478
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,50,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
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
        self.enterRule(localctx, 78, self.RULE_compareOp)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 479
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 15392) != 0)):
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
        self.enterRule(localctx, 80, self.RULE_stringList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 481
            self.match(PhiSQLParser.T__1)
            self.state = 482
            self.match(PhiSQLParser.STRING_LITERAL)
            self.state = 487
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==4:
                self.state = 483
                self.match(PhiSQLParser.T__3)
                self.state = 484
                self.match(PhiSQLParser.STRING_LITERAL)
                self.state = 489
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 490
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
        self.enterRule(localctx, 82, self.RULE_literal)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 492
            _la = self._input.LA(1)
            if not(_la==30 or ((((_la - 94)) & ~0x3f) == 0 and ((1 << (_la - 94)) & 15) != 0)):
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
         




