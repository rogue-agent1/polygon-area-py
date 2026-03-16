#!/usr/bin/env python3
"""Polygon operations — area (shoelace), centroid, perimeter."""
import math

def area(poly):
    n = len(poly); s = 0
    for i in range(n):
        x1,y1 = poly[i]; x2,y2 = poly[(i+1)%n]
        s += x1*y2 - x2*y1
    return abs(s) / 2

def centroid(poly):
    n = len(poly); cx = cy = 0; a = 0
    for i in range(n):
        x1,y1 = poly[i]; x2,y2 = poly[(i+1)%n]
        f = x1*y2 - x2*y1; a += f
        cx += (x1+x2)*f; cy += (y1+y2)*f
    a /= 2
    if abs(a) < 1e-10: return (0, 0)
    return (cx/(6*a), cy/(6*a))

def perimeter(poly):
    n = len(poly); s = 0
    for i in range(n):
        dx = poly[(i+1)%n][0]-poly[i][0]; dy = poly[(i+1)%n][1]-poly[i][1]
        s += math.sqrt(dx*dx+dy*dy)
    return s

def main():
    sq = [(0,0),(4,0),(4,3),(0,3)]
    print(f"Area: {area(sq)}, Centroid: {centroid(sq)}, Perimeter: {perimeter(sq)}")

if __name__ == "__main__": main()
