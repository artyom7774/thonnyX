import random


class Task:
    RTEST = 100
    CTEST = 3

    @staticmethod
    def ctest():
        return ["-3 5", "0 4", "-10 10"]

    @staticmethod
    def rtest():
        return [f"{random.randint(-20, 20)} {random.randint(-20, 20)}" for _ in range(Task.RTEST)]


Task.INFORMATION = """
Определите, что делает алгоритм, и реализуйте его на Python.
4. C++: int F(int x) { return x*x + 16*x + 15; } int main() { int a, b; cin >> a >> b; int M = 0; for (int t = a; t <= b; t++) if (F(t) > 0) M = M + 1; cout << M; return 0; }. При a = –3, b = 5 программа выводит 6.
"""

Task.FUNCTION = """
a, b = map(int, input().split())
M = 0
for t in range(a, b + 1):
    if t * t + 16 * t + 15 > 0:
        M += 1
print(M)
"""
