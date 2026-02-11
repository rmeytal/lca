from typing import Iterator

def lca(M: int, a: int, b: int, N: int, L: int) -> Iterator[int]:
    '''
    yields random values based on lca generator
    '''
    while True:
        M = (M * a + b) % N
        yield M % L

def main() -> None:
    current_lca = lca(M=4567, a=5, b=3, N=123456789, L=345678)
    print(next(current_lca))
    print(next(current_lca))
    print(next(current_lca))

if __name__ == "__main__":
    main()