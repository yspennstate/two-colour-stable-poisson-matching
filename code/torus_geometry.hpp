#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <random>
#include <stdexcept>
#include <vector>

using Point = std::array<double, 3>;
struct Edge {
    double squared;
    int red, blue;
    bool operator<(const Edge& other) const { return squared < other.squared; }
};

int cell_index(const std::array<int, 3>& cell, int n, int d) {
    return cell[0] + n * (cell[1] + (d == 3 ? n * cell[2] : 0));
}

std::array<int, 3> cell_of(const Point& pt, double scale) {
    return {int(pt[0] * scale), int(pt[1] * scale), int(pt[2] * scale)};
}

std::vector<Point> sample_points(int count, int d, double side, std::mt19937_64& rng) {
    std::uniform_real_distribution<double> uniform(0, side);
    std::vector<Point> pts(count);
    for (auto& pt : pts)
        for (int k = 0; k < d; ++k) pt[k] = uniform(rng);
    return pts;
}

double torus_distance_sq(const Point& a, const Point& b, int d, double side) {
    double total = 0;
    for (int k = 0; k < d; ++k) {
        double gap = std::abs(a[k] - b[k]);
        gap = std::min(gap, side - gap);
        total += gap * gap;
    }
    return total;
}

std::vector<Edge> eligible_edges(const std::vector<Point>& red, const std::vector<Point>& blue,
                                 int d, double side, double radius) {
    const int n = int(std::floor(side / radius));
    if (n < 3) throw std::runtime_error("cutoff reaches duplicate neighbor cells");
    const int cells = d == 2 ? n*n : n*n*n;
    std::vector<int> heads(cells, -1), next_blue(blue.size());
    const double scale = n / side;
    for (size_t i = 0; i < blue.size(); ++i) {
        int h = cell_index(cell_of(blue[i], scale), n, d);
        next_blue[i] = heads[h];
        heads[h] = int(i);
    }
    std::vector<Edge> edges;
    for (size_t i = 0; i < red.size(); ++i) {
        auto a = cell_of(red[i], scale);
        const int zrange = d == 2 ? 0 : 1;
        for (int dz = -zrange; dz <= zrange; ++dz)
            for (int dy = -1; dy <= 1; ++dy)
                for (int dx = -1; dx <= 1; ++dx) {
                    std::array<int,3> b{(a[0]+dx+n)%n,(a[1]+dy+n)%n,(a[2]+dz+n)%n};
                    int h = cell_index(b, n, d);
                    for (int j = heads[h]; j != -1; j = next_blue[j]) {
                        double s = torus_distance_sq(red[i], blue[j], d, side);
                        if (s <= radius*radius) edges.push_back({s, int(i), j});
                    }
                }
    }
    std::sort(edges.begin(), edges.end());
    return edges;
}
