// Cosets for presentations on involutions with three-letter relators.
// Input: number of generators and triples; zero-based triples; number of
// subgroup generators and their indices. No target multiplication is used.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>

using Row = std::vector<int>;
struct Edge { int from, letter, to; };

class Enumeration {
    int width, limit;
    std::vector<Row> table;
    Row parent;
    std::vector<std::vector<std::array<int,2>>> through;
    std::vector<Edge> pending;

    int root(int i) {
        while (parent[i] != i) { parent[i] = parent[parent[i]]; i = parent[i]; }
        return i;
    }
    int fresh() {
        int id = static_cast<int>(parent.size());
        if (id >= limit) throw std::runtime_error("row limit; no order conclusion");
        parent.push_back(id);
        table.emplace_back(width, -1);
        return id;
    }
    void merge(int a, int b) {
        if (a > b) std::swap(a,b);
        parent[b] = a;
        for (int g = 0; g < width; ++g)
            if (table[b][g] >= 0) pending.push_back({a,g,table[b][g]});
        Row().swap(table[b]);
    }
    // A known edge u--g--v and an edge u--h--w force v--k--w.
    void triangles(int u,int g,int v) {
        for (auto pair : through[g]) {
            int h = pair[0], k = pair[1];
            if (table[u][h] >= 0) pending.push_back({v,k,table[u][h]});
            if (table[u][k] >= 0) pending.push_back({v,h,table[u][k]});
        }
    }
    void drain() {
        while (!pending.empty()) {
            auto [u,g,v] = pending.back();
            pending.pop_back();
            while (true) {
                u = root(u); v = root(v);
                int x = table[u][g], y = table[v][g];
                if (x >= 0 && root(x) != v) { merge(root(x),v); continue; }
                if (y >= 0 && root(y) != u) { merge(root(y),u); continue; }
                if (x < 0 || y < 0) {
                    table[u][g] = v; table[v][g] = u;
                    triangles(u,g,v); triangles(v,g,u);
                }
                break;
            }
        }
    }
public:
    Enumeration(int n,int cap):width(n),limit(cap),through(n) { fresh(); }
    void add_triple(int a,int b,int c) {
        if (a==b || b==c || c==a) throw std::runtime_error("repeated letter");
        through.at(a).push_back({b,c}); through.at(b).push_back({a,c});
        through.at(c).push_back({a,b});
    }
    void subgroup_generator(int g) { pending.push_back({0,g,0}); drain(); }
    int run() {
        for (int u=0; u < static_cast<int>(parent.size()); ++u) {
            for (int g=0; g<width && root(u)==u; ++g) {
                if (table[u][g]>=0) continue;
                int v=fresh(); pending.push_back({u,g,v}); drain();
            }
        }
        int count=0;
        for (int u=0; u < static_cast<int>(parent.size()); ++u) {
            if (root(u)!=u) continue;
            ++count;
            for (int g=0; g<width; ++g) {
                if (table[u][g]<0) throw std::logic_error("incomplete");
                int v=root(table[u][g]);
                if (table[v][g]<0 || root(table[v][g])!=u)
                    throw std::logic_error("inverse check failed");
                for (auto [h,k] : through[g]) {
                    if (table[v][h]<0 || table[u][k]<0 ||
                        root(table[v][h])!=root(table[u][k]))
                        throw std::logic_error("relator check failed");
                }
            }
        }
        std::cout << "Historical labels " << parent.size() << "\n";
        return count;
    }
};
int main(int argc,char** argv) {
    try {
        int n,m; std::cin >> n >> m;
        Enumeration e(n,argc>1 ? std::stoi(argv[1]) : 100000);
        for (int i=0;i<m;++i) {int a,b,c; std::cin>>a>>b>>c; e.add_triple(a,b,c);}
        int s; std::cin>>s;
        for (int i=0;i<s;++i) {int g; std::cin>>g; e.subgroup_generator(g);}
        if (!std::cin) throw std::runtime_error("incomplete input");
        int count=e.run();
        std::cout << "Completed coset upper bound " << count << "\n";
    } catch (const std::exception& e) {std::cerr<<e.what()<<"\n";return 1;}
}

