"""Arithmetic reference for the listed lab vectors only. Run with python3 check.py."""

import math
import struct


def decode(h):
    return struct.unpack('>f', bytes.fromhex(h))[0]


def reference(a, b):
    value = decode(a) * decode(b)
    if math.isnan(value):
        return '7FC00000', '001'
    if 0 < abs(value) < 2**-126:
        return '00000000', '010'
    try:
        return struct.pack('>f', value).hex().upper(), '000'
    except OverflowError:
        return '7F800000', '100'


for a, b, expected, flags in [
    ('C0400000', '40E00000', 'C1A80000', '000'),
    ('3DCCCCCD', '3E4CCCCD', '3CA3D70B', '000'),
    ('3FFFFFFF', '3FFFFFFF', '407FFFFE', '000'),
    ('42F6E979', 'BC800000', 'BFF6E979', '000'),
    ('3F800001', '3FC00000', '3FC00002', '000'),
    ('7F000000', '40800000', '7F800000', '100'),
    ('00800000', '3E800000', '00000000', '010'),
    ('7F800000', '00000000', '7FC00000', '001'),
]:
    actual = reference(a, b)
    print(a, b, *actual)
    assert actual == (expected, flags)
