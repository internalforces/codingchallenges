#include <algorithm>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

struct Best {
    int one = 0;
    int two = 0;

    // 서로 겹치지 않는 두 영역을 합친다.
    void merge(const Best& other) {
        two = max({two, other.two, one + other.one});
        one = max(one, other.one);
    }

    void add_common(int rooms) {
        one += rooms;
        two += rooms;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;

    vector<int> next_room(n), indegree(n, 0);
    for (int& v : next_room) {
        cin >> v;
        --v;
        ++indegree[v];
    }

    queue<int> leaves;
    for (int u = 0; u < n; ++u) {
        if (indegree[u] == 0) leaves.push(u);
    }

    // 진입차수가 0이 된 방은 들어오는 모든 가지의 계산이 끝났다.
    vector<Best> branches(n);
    while (!leaves.empty()) {
        int u = leaves.front();
        leaves.pop();

        branches[u].add_common(1);
        int v = next_room[u];
        branches[v].merge(branches[u]);

        if (--indegree[v] == 0) leaves.push(v);
    }

    // 남은 방은 모두 사이클 위에 있다.
    Best answer;
    for (int u = 0; u < n; ++u) {
        if (indegree[u] == 0) continue;

        Best component;
        int cycle_size = 0;
        int v = u;
        do {
            component.merge(branches[v]);
            ++cycle_size;
            indegree[v] = 0;  // 처리한 사이클 표시
            v = next_room[v];
        } while (v != u);

        component.add_common(cycle_size);
        answer.merge(component);
    }

    cout << answer.two << '\n';
}