// Unit-intensity red and blue Poisson samples on a square or cubic flat torus.
// At each cutoff only points still free at the previous cutoff can be paired.
#include "torus_geometry.hpp"

void filter_free(std::vector<Point>& points, const std::vector<char>& matched) {
    size_t to = 0;
    for (size_t i = 0; i < points.size(); ++i)
        if (!matched[i]) points[to++] = points[i];
    points.resize(to);
}

void sweep(std::vector<Point>& red, std::vector<Point>& blue, int d, double side,
           double radius) {
    auto edges = eligible_edges(red, blue, d, side, radius);
    std::vector<char> red_used(red.size()), blue_used(blue.size());
    for (const auto& e : edges)
        if (!red_used[e.red] && !blue_used[e.blue]) {
            red_used[e.red] = 1;
            blue_used[e.blue] = 1;
        }
    filter_free(red, red_used);
    filter_free(blue, blue_used);
}

int main(int argc, char** argv) {
    if (argc != 6) return 2;
    int d=std::atoi(argv[1]), side=std::atoi(argv[2]), reps=std::atoi(argv[3]);
    uint64_t seed=std::strtoull(argv[4],nullptr,10);
    int max_radius=std::atoi(argv[5]);
    if ((d != 2 && d != 3) || max_radius > side/4 || side < 4 || reps < 1) return 2;
    const int volume = d == 2 ? side*side : side*side*side;
    std::mt19937_64 rng(seed);
    std::poisson_distribution<int> count(volume);
    std::cout << "d\tside\treplicate\tradius\tinitial_red\tinitial_blue\tfree_red\tfree_blue\n";
    for (int j = 0; j < reps; ++j) {
        auto red = sample_points(count(rng),d,side,rng);
        auto blue = sample_points(count(rng),d,side,rng);
        auto nr=red.size(), nb=blue.size();
        for (int r=1; r<=max_radius; r*=2) {
            sweep(red,blue,d,side,r);
            if (nr-red.size()!=nb-blue.size()) throw std::logic_error("charge changed");
            std::cout << d << '\t' << side << '\t' << j << '\t' << r << '\t'
                      << nr << '\t' << nb << '\t' << red.size() << '\t' << blue.size() << '\n';
        }
        std::cout.flush();
    }
}
